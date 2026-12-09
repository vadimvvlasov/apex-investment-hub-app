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


def build_report(d: dict, status: dict, last_year: int) -> dict:
    av_del = set(d["av_delisted"]["symbol"]) if d["av_delisted"] is not None else set()
    m5_del = set(d["m5_events"].loc[d["m5_events"]["event_type"] == "delisting", "old_symbol"].map(S.yahoo_symbol))
    series = {
        "SP500_M3": (pd.Timestamp("1996-01-02"), lambda t: S.members_at_m3(d["m3"], t)),
        "SP500_M5": (pd.Timestamp("1996-01-02"), lambda t: S.members_at_m5(d["m5"], t)),
        "SP400_M2": (d["m2_changes"]["date"].min(), lambda t: S.members_at_m2(d["m2_current"], d["m2_changes"], t)),
    }
    rep: dict = {}
    for name, (start, fn) in series.items():
        rows = []
        for t in grid_dates(start, last_year):
            if t < start:
                continue
            c = coverage_at(fn(t), status, t)
            miss = c.pop("missing")
            c["date"] = t.strftime("%Y-%m-%d")
            c["missing_by_evidence"] = {}
            for s in miss:
                k = classify_missing(s, av_del, m5_del)
                c["missing_by_evidence"][k] = c["missing_by_evidence"].get(k, 0) + 1
            rows.append(c)
        rep[name] = rows
    return rep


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
    (OUT / "coverage.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
