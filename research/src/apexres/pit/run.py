"""A0.6l Phase 1 driver. Stages: `sources` (fetch+hash membership/listing data), `yahoo` (probe prices),
`report` (coverage tables + manifest). Raw downloads and the per-symbol log go to research/probe/a06l/work/ (gitignored);
only the compact manifest is meant to be committed.

    cd research && uv run python -m apexres.pit.run sources|yahoo|report
"""
from __future__ import annotations

import argparse
import json

import pandas as pd

from apexres.paths import ROOT

from . import sources as S
from .probe import classify_missing, coverage_at, run_probe

OUT = ROOT / "probe" / "a06l"
WORK = OUT / "work"  # raw downloads + per-symbol log: gitignored
ENV = ROOT.parent / ".env"


def fetch_sources() -> dict:
    WORK.mkdir(parents=True, exist_ok=True)
    prov: dict[str, dict] = {}

    def keep(name: str, url: str, body: bytes, **extra):
        (WORK / name).write_bytes(body)
        prov[name] = S.provenance(url, body, **extra)

    for name, repo, sha, path in [
        ("m3_history.csv", S.GH_M3, S.GH_M3_SHA, S.M3_FILE),
        ("m5_history_sp500.csv", S.GH_M5, S.GH_M5_SHA, "history/sp500.csv"),
        ("m5_events_us.csv", S.GH_M5, S.GH_M5_SHA, "event/us.csv"),
    ]:
        url = S._raw_url(repo, sha, path)
        keep(name, url, S.http_get(url), commit=sha)
    url = S.M2_URL.format(revid=S.M2_REVID)
    keep("m2_sp400.html", url, S.http_get(url), revid=S.M2_REVID)
    key = S.load_api_key(ENV)
    if key:
        for state in ("active", "delisted"):
            body = S.fetch_av_listing(state, key)
            S.parse_av_listing(body)  # fail closed on rate-limit / error replies before keeping anything
            keep(f"av_listing_{state}.csv", f"{S.AV_URL}?function=LISTING_STATUS&state={state}&apikey=<redacted>", body)
    else:
        prov["av_listing"] = {"status": "not run: ALPHAVANTAGE_API_KEY not set"}
    (WORK / "sources_provenance.json").write_text(json.dumps(prov, indent=1, sort_keys=True))
    return prov


def load_sources() -> dict:
    rd = lambda n: (WORK / n).read_text()  # noqa: E731
    d: dict = {"m3": S.parse_m3_history(rd("m3_history.csv")), "m5": S.parse_m5_history(rd("m5_history_sp500.csv")),
               "m5_events": S.parse_m5_events(rd("m5_events_us.csv"))}
    d["m2_current"], d["m2_changes"] = S.parse_m2_changes(rd("m2_sp400.html"))
    for st in ("active", "delisted"):
        p = WORK / f"av_listing_{st}.csv"
        d[f"av_{st}"] = S.parse_av_listing(p.read_bytes()) if p.exists() else None
    return d


def universe_symbols(d: dict) -> list[str]:
    syms = set(d["m3"]["ticker"]) | set(d["m5"]["symbol"]) | set(d["m2_current"]) \
        | {s for s in d["m2_changes"]["added"].dropna()} | {s for s in d["m2_changes"]["removed"].dropna()}
    return sorted(syms)


def grid_dates(first: pd.Timestamp, last_year: int) -> list[pd.Timestamp]:
    """Reporting grid only (not a threshold): the source start date, then every 31 December."""
    return [first] + [pd.Timestamp(year=y, month=12, day=31) for y in range(first.year, last_year + 1)]


def recycled_suspects(d: dict, status: dict) -> set[str]:
    """Symbols Yahoo prices although Alpha Vantage lists the symbol as delisted and Yahoo's last bar is later than
    the AV delisting date: the series is probably a different company that reuses the ticker. Diagnostic only."""
    av = d["av_delisted"]
    if av is None:
        return set()
    stk = av[av["assetType"] == "Stock"].drop_duplicates("symbol", keep="last").set_index("symbol")
    out = set()
    for x, dd in stk["delistingDate"].items():
        r = status.get(x)
        if r and r["status"] == "ok" and pd.notna(dd) and pd.Timestamp(r["last"]) > dd:
            out.add(x)
    return out


def build_report(d: dict, status: dict, last_year: int) -> dict:
    av_del = set(d["av_delisted"]["symbol"]) if d["av_delisted"] is not None else set()
    m5_del = set(d["m5_events"].loc[d["m5_events"]["event_type"] == "delisting", "old_symbol"].map(S.yahoo_symbol))
    suspect = recycled_suspects(d, status) | {x for x in m5_del if status.get(x, {}).get("status") == "ok"}
    series = {
        "SP500_M3": (pd.Timestamp("1996-01-02"), lambda t: S.members_at_m3(d["m3"], t)),
        "SP500_M5": (pd.Timestamp("1996-01-02"), lambda t: S.members_at_m5(d["m5"], t)),
        "SP400_M2": (d["m2_changes"]["date"].min(), lambda t: S.members_at_m2(d["m2_current"], d["m2_changes"], t)),
    }
    m2_start = d["m2_changes"]["date"].min()
    m2_at = lambda t: S.members_at_m2(d["m2_current"], d["m2_changes"], t)  # noqa: E731
    series["C1_M3+M2"] = (m2_start, lambda t: S.members_at_m3(d["m3"], t) | m2_at(t))
    series["C1_M5+M2"] = (m2_start, lambda t: S.members_at_m5(d["m5"], t) | m2_at(t))
    m3 = d["m3"]
    current = {"SP500_M3": set(m3[m3["date"] == m3["date"].max()]["ticker"]),
               "SP500_M5": set(d["m5"].loc[d["m5"]["opt-out"].isna(), "symbol"]), "SP400_M2": set(d["m2_current"])}
    current["C1_M3+M2"] = current["SP500_M3"] | current["SP400_M2"]
    current["C1_M5+M2"] = current["SP500_M5"] | current["SP400_M2"]
    rep: dict = {}
    for name, (start, fn) in series.items():
        rows = []
        for t in grid_dates(start, last_year):
            if t < start:
                continue
            mem = fn(t)
            c = coverage_at(mem, status, t)
            gone = mem - current[name]  # members at t that are not constituents today (left the index later)
            gc = coverage_at(gone, status, t)
            c["later_removed_members"], c["later_removed_priced"] = gc["members"], gc["priced"]
            miss = c.pop("missing")
            c["priced_suspect_recycled"] = len(set(c.pop("priced_symbols")) & suspect)
            c["date"] = t.strftime("%Y-%m-%d")
            c["missing_by_evidence"] = {}
            for s in miss:
                k = classify_missing(s, av_del, m5_del)
                c["missing_by_evidence"][k] = c["missing_by_evidence"].get(k, 0) + 1
            rows.append(c)
        rep[name] = rows
    return rep


def _share(syms: set[str], status: dict) -> dict:
    c = {"symbols": len(syms), "ok": 0, "no_data": 0, "error": 0, "unprobed": 0}
    for x in syms:
        c[status[x]["status"] if x in status else "unprobed"] += 1
    c["share_ok"] = round(c["ok"] / c["symbols"], 4) if c["symbols"] else None
    return c


def subset_stats(d: dict, status: dict) -> dict:
    """Does Yahoo serve delisted / removed names? `ok` may be a recycled ticker (a different company)."""
    m3 = d["m3"]
    m3_now = set(m3[m3["date"] == m3["date"].max()]["ticker"])
    m5_del = set(d["m5_events"].loc[d["m5_events"]["event_type"] == "delisting", "old_symbol"].map(S.yahoo_symbol))
    out = {"m3_ever_members": _share(set(m3["ticker"]), status), "m3_current_members": _share(m3_now, status),
           "m3_removed_ever_members": _share(set(m3["ticker"]) - m3_now, status),
           "m5_delisting_event_symbols": _share(m5_del, status)}
    av = d["av_delisted"]
    if av is not None:
        stk = av[av["assetType"] == "Stock"].drop_duplicates("symbol", keep="last").set_index("symbol")
        allm = set(m3["ticker"]) | set(d["m5"]["symbol"]) | set(d["m2_changes"]["removed"].dropna())
        av_members = set(stk.index) & allm
        out["av_delisted_stock_members"] = _share(av_members, status)
        cont = tot = 0
        for x in av_members:
            r, dd = status.get(x), stk.loc[x, "delistingDate"]
            if r and r["status"] == "ok" and pd.notna(dd):
                tot += 1
                cont += int(pd.Timestamp(r["last"]) > dd)
        out["av_delisted_members_ok_with_date"] = {"checked": tot, "yahoo_last_bar_after_av_delisting_date": cont,
                                                  "yahoo_last_bar_on_or_before": tot - cont}
        out["av_delisting_date_range"] = [str(stk["delistingDate"].min().date()), str(stk["delistingDate"].max().date())]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["sources", "yahoo", "report"])
    ap.add_argument("--pause", type=float, default=0.3)
    a = ap.parse_args(argv)
    if a.stage == "sources":
        print(json.dumps({k: {x: v for x, v in p.items() if x != "url"} for k, p in fetch_sources().items()}, indent=1))
        return
    d = load_sources()
    log = WORK / "yahoo_status.jsonl"
    if a.stage == "yahoo":
        syms = universe_symbols(d)
        print(f"probing {len(syms)} symbols")
        st = run_probe(syms, log, pause=a.pause)
        print(pd.Series([r["status"] for r in st.values()]).value_counts().to_dict())
        return
    from .probe import load_status
    status = load_status(log)
    OUT.mkdir(parents=True, exist_ok=True)
    rep = build_report(d, status, pd.Timestamp.now().year - 1)
    import yfinance
    prov = json.loads((WORK / "sources_provenance.json").read_text())
    manifest = {"task": "A0.6l Phase 1 coverage probe", "label": "survivorship-reduced, not survivorship-free",
                "sources": prov, "yfinance_version": yfinance.__version__,
                "yahoo_status_counts": pd.Series([r["status"] for r in status.values()]).value_counts().to_dict(),
                "symbols_probed": len(status), "subsets": subset_stats(d, status), "coverage": rep,
                "edgar_m6": "not run: SEC fair-access needs a declared contact User-Agent; generic agent got HTTP 403"}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    (OUT / "yahoo_status.json").write_text(json.dumps(
        {k: {x: v for x, v in r.items() if x != "ts"} for k, r in sorted(status.items())}, sort_keys=True))


if __name__ == "__main__":
    main()
