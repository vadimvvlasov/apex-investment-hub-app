"""Source adapters for the A0.6l coverage probe (membership + listing status).

Every fetch returns raw bytes plus a provenance record (url, access time, sha256, optional pinned revision).
Parsers are pure functions over text so they can be tested without network access.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import os
import re
from pathlib import Path

import pandas as pd
import requests

UA = {"User-Agent": "apexres-research-sandbox/0.0 (personal research; non-commercial)"}

GH_M3 = "fja05680/sp500"
GH_M3_SHA = "a2430f2af0c79ddf0748e91de11bdeb1616ab5a7"  # pushed 2026-09-07, pinned
M3_FILE = "S&P 500 Historical Components & Changes (Updated).csv"
GH_M5 = "unliftedq/index-constitution"
GH_M5_SHA = "b724386d375f281fa693032772221f0d2e2a144f"  # pushed 2026-10-23, pinned
M2_URL = "https://en.wikipedia.org/w/index.php?title=List_of_S%26P_400_companies&oldid={revid}"
M2_REVID = 1386547802  # same revision as U0 (universe_id.sources)
AV_URL = "https://www.alphavantage.co/query"


class SourceError(RuntimeError):
    """A source could not be read or returned something that is not the expected format (fail closed)."""


def _raw_url(repo: str, sha: str, path: str) -> str:
    return f"https://raw.githubusercontent.com/{repo}/{sha}/{requests.utils.quote(path)}"


def _read_csv(text: str, what: str) -> pd.DataFrame:
    try:
        return pd.read_csv(io.StringIO(text), keep_default_na=False)  # tickers like "NA" must not become NaN
    except pd.errors.ParserError as e:
        raise SourceError(f"{what}: unreadable CSV") from e
    except pd.errors.EmptyDataError as e:
        raise SourceError(f"{what}: empty file") from e


def provenance(url: str, body: bytes, **extra) -> dict:
    rec = {"url": url, "accessed_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "sha256": hashlib.sha256(body).hexdigest(), "bytes": len(body)}
    rec.update(extra)
    return rec


def http_get(url: str, *, params: dict | None = None, timeout: int = 60, getter=requests.get) -> bytes:
    try:
        r = getter(url, headers=UA, params=params, timeout=timeout)
    except requests.RequestException as e:  # message may contain the URL (and an API key): report type only
        raise SourceError(f"request failed: {type(e).__name__}") from None
    if r.status_code != 200:
        raise SourceError(f"HTTP {r.status_code} from {url.split('?')[0]}")
    return r.content


def load_api_key(env_path: Path | None = None, environ=None) -> str | None:
    """ALPHAVANTAGE_API_KEY from the process env, else the repo-root .env. Never logged or returned in errors."""
    environ = os.environ if environ is None else environ
    if environ.get("ALPHAVANTAGE_API_KEY"):
        return environ["ALPHAVANTAGE_API_KEY"]
    if env_path and env_path.exists():
        for line in env_path.read_text().splitlines():
            k, _, v = line.partition("=")
            if k.strip() == "ALPHAVANTAGE_API_KEY" and v.strip():
                return v.strip().strip("'\"")
    return None


def yahoo_symbol(sym: str) -> str:
    return sym.strip().replace(".", "-")


# ---- parsers -------------------------------------------------------------------------------------------

def parse_m3_history(text: str) -> pd.DataFrame:
    """fja05680/sp500 'Historical Components & Changes': rows (date, tickers) -> long frame (date, ticker).

    A row is the full membership from that date until the next row (change dates, not daily)."""
    df = _read_csv(text, "M3")
    if list(df.columns) != ["date", "tickers"] or df.empty:
        raise SourceError("M3: unexpected columns or empty file")
    df["date"] = pd.to_datetime(df["date"])
    if not df["date"].is_monotonic_increasing:
        raise SourceError("M3: dates not increasing")
    rows = [(d, yahoo_symbol(t)) for d, ts in zip(df["date"], df["tickers"]) for t in str(ts).split(",") if t.strip()]
    return pd.DataFrame(rows, columns=["date", "ticker"])


def members_at_m3(m3: pd.DataFrame, date: pd.Timestamp) -> set[str]:
    """Membership at `date` = the latest row with row date <= date. Empty set before the first row."""
    sub = m3[m3["date"] <= date]
    if sub.empty:
        return set()
    return set(sub[sub["date"] == sub["date"].max()]["ticker"])


def parse_m5_history(text: str) -> pd.DataFrame:
    """unliftedq history/sp500.csv: (symbol, name, opt-in, opt-out). Canonical (current) tickers."""
    df = _read_csv(text.lstrip("\ufeff"), "M5")
    need = {"symbol", "name", "opt-in", "opt-out"}
    if not need <= set(df.columns) or df.empty:
        raise SourceError("M5: unexpected columns or empty file")
    df["opt-in"] = pd.to_datetime(df["opt-in"])
    df["opt-out"] = pd.to_datetime(df["opt-out"].replace("", pd.NA))
    df["symbol"] = df["symbol"].map(yahoo_symbol)
    return df


def members_at_m5(m5: pd.DataFrame, date: pd.Timestamp) -> set[str]:
    m = (m5["opt-in"] <= date) & (m5["opt-out"].isna() | (m5["opt-out"] > date))
    return set(m5.loc[m, "symbol"])


def parse_m5_events(text: str) -> pd.DataFrame:
    df = _read_csv(text.lstrip("\ufeff"), "M5 events")
    if not {"event_date", "event_type", "old_symbol"} <= set(df.columns):
        raise SourceError("M5 events: unexpected columns")
    return df


_FOOT = re.compile(r"\[\d+\]")


def parse_m2_changes(html: str) -> tuple[list[str], pd.DataFrame]:
    """Wikipedia S&P 400 page -> (current constituents, changes frame date/added/removed, newest first)."""
    tables = pd.read_html(io.StringIO(html))
    cur = chg = None
    for t in tables:
        cols = [c if isinstance(c, str) else "|".join(c) for c in t.columns]
        if cur is None and "Symbol" in cols:
            cur = [yahoo_symbol(str(s)) for s in t["Symbol"].dropna()]
        if chg is None and any(c.startswith("Added") for c in cols) and any(c.startswith("Removed") for c in cols):
            chg = t.copy()
            chg.columns = ["date", "added", "added_name", "removed", "removed_name", "reason"]
    if not cur or chg is None:
        raise SourceError("M2: constituent or change table not found")
    chg["date"] = pd.to_datetime(chg["date"].astype(str).map(lambda s: _FOOT.sub("", s).strip()), errors="coerce")
    if chg["date"].isna().any():
        raise SourceError("M2: unparsable change date")
    for c in ("added", "removed"):
        chg[c] = chg[c].map(lambda s: yahoo_symbol(str(s)) if pd.notna(s) else None)
    return cur, chg.sort_values("date", ascending=False, kind="stable").reset_index(drop=True)


def members_at_m2(current: list[str], changes: pd.DataFrame, date: pd.Timestamp) -> set[str]:
    """Back-roll today's list through the listed changes newer than `date`. Valid only from the first change
    date (2012-01-13): earlier dates raise (S&P 400 membership before 2012 is not available from M2)."""
    if date < changes["date"].min():
        raise SourceError("M2 does not cover dates before its earliest change row")
    members = set(current)
    for _, r in changes[changes["date"] > date].iterrows():  # newest first
        if pd.notna(r["added"]):
            members.discard(r["added"])
        if pd.notna(r["removed"]):
            members.add(r["removed"])
    return members


def parse_av_listing(body: bytes) -> pd.DataFrame:
    """Alpha Vantage LISTING_STATUS CSV. Rate-limit / error replies are JSON, not CSV: fail closed."""
    text = body.decode("utf-8", errors="replace")
    if not text.startswith("symbol,"):
        raise SourceError("AV: reply is not the expected CSV (rate limit, bad key or format change)")
    df = _read_csv(text, "AV")
    if not {"symbol", "assetType", "ipoDate", "delistingDate", "status"} <= set(df.columns):
        raise SourceError("AV: unexpected columns")
    df["ipoDate"] = pd.to_datetime(df["ipoDate"], errors="coerce")
    df["delistingDate"] = pd.to_datetime(df["delistingDate"], errors="coerce")
    df["symbol"] = df["symbol"].map(yahoo_symbol)
    return df


def fetch_av_listing(state: str, api_key: str, getter=requests.get) -> bytes:
    if state not in ("active", "delisted"):
        raise ValueError(state)
    return http_get(AV_URL, params={"function": "LISTING_STATUS", "state": state, "apikey": api_key}, getter=getter)
