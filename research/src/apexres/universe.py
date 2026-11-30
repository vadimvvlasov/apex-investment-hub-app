"""Universe U0 (protocol §4.1): current S&P 500 + S&P MidCap 400 constituents.

Source: Wikipedia constituent tables (free, research only). Survivorship-biased by construction.
"""
from __future__ import annotations

import datetime as dt
import io
import json

import pandas as pd
import requests

UA = {"User-Agent": "apexres-research-sandbox/0.0 (personal research; non-commercial)"}
PAGES = {
    "SP500": "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies",
    "SP400": "https://en.wikipedia.org/wiki/List_of_S%26P_400_companies",
}
REV_API = "https://en.wikipedia.org/w/api.php"
TITLES = {"SP500": "List_of_S&P_500_companies", "SP400": "List_of_S&P_400_companies"}
BENCHMARKS = {"SP500_PRICE": "^GSPC", "SP500_TR": "^SP500TR"}


class UniverseError(RuntimeError):
    pass


def yahoo_symbol(sym: str) -> str:
    return sym.strip().replace(".", "-")


def parse_constituents(html: str) -> list[str]:
    """First table with a 'Symbol' or 'Ticker symbol' column. Fail closed if none / empty."""
    tables = pd.read_html(io.StringIO(html))
    for t in tables:
        cols = [str(c) for c in t.columns]
        for c in cols:
            if c.lower() in ("symbol", "ticker symbol", "ticker"):
                syms = [yahoo_symbol(str(s)) for s in t[c].dropna() if str(s).strip()]
                if syms:
                    return syms
    raise UniverseError("no constituent table found")


def fetch_universe() -> dict:
    out: dict = {"members": {}, "sources": {}}
    for key, url in PAGES.items():
        r = requests.get(url, headers=UA, timeout=30)
        if r.status_code != 200:
            raise UniverseError(f"{key}: HTTP {r.status_code}")
        syms = parse_constituents(r.text)
        rev = requests.get(
            REV_API, headers=UA, timeout=30,
            params={"action": "query", "prop": "revisions", "rvprop": "ids|timestamp", "format": "json",
                    "titles": TITLES[key]}).json()
        page = next(iter(rev["query"]["pages"].values()))["revisions"][0]
        out["members"][key] = syms
        out["sources"][key] = {
            "url": url,
            "revid": page["revid"],
            "revision_timestamp": page["timestamp"],
            "fetched_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "count": len(syms),
        }
    both = sorted(set(out["members"]["SP500"]) | set(out["members"]["SP400"]))
    out["tickers"] = both
    out["definition"] = (
        "U0 = US common stocks that are current constituents of S&P 500 and S&P MidCap 400 "
        "(protocol pr-0.3 §4.1); survivorship-biased"
    )
    return out


def save_universe(u: dict, path) -> None:
    path.write_text(json.dumps(u, indent=1, sort_keys=True))
