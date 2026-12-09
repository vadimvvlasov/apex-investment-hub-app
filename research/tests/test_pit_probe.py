"""A0.6l Phase 1 probe: parsers, membership as-of, Yahoo probe statuses, coverage. SYNTHETIC fixtures only."""
from __future__ import annotations

import pandas as pd
import pytest
import requests

from apexres.pit import sources as S
from apexres.pit.probe import classify_missing, coverage_at, load_status, probe_symbol, run_probe

TS = pd.Timestamp

M3_CSV = 'date,tickers\n1996-01-02,"AAA,BF.B,DEAD"\n1996-03-01,"AAA,BF.B,NEW"\n'
M2_HTML = """<table><tr><th>Symbol</th><th>Security</th></tr><tr><td>AAA</td><td>a</td></tr><tr><td>NEW</td><td>n</td></tr></table>
<table><tr><th rowspan=2>Date</th><th colspan=2>Added</th><th colspan=2>Removed</th><th rowspan=2>Reason</th></tr>
<tr><th>Ticker</th><th>Security</th><th>Ticker</th><th>Security</th></tr>
<tr><td>June 1, 2020[5]</td><td>NEW</td><td>n</td><td>OLD</td><td>o</td><td>x</td></tr>
<tr><td>March 3, 2015</td><td></td><td></td><td>SOLO</td><td>s</td><td>only a removal row</td></tr>
<tr><td>January 13, 2012</td><td>AAA</td><td>a</td><td>GONE</td><td>g</td><td>y</td></tr></table>"""


def test_m3_members_normal_boundary_and_before_start():
    m3 = S.parse_m3_history(M3_CSV)
    assert S.members_at_m3(m3, TS("1996-01-02")) == {"AAA", "BF-B", "DEAD"}  # boundary: row date inclusive
    assert S.members_at_m3(m3, TS("1996-02-15")) == {"AAA", "BF-B", "DEAD"}  # between rows: previous row holds
    assert S.members_at_m3(m3, TS("2030-01-01")) == {"AAA", "BF-B", "NEW"}
    assert S.members_at_m3(m3, TS("1995-12-31")) == set()  # date before source start: nothing invented


@pytest.mark.parametrize("bad", ["", "date,tickers\n", "a,b\n1,2\n", 'date,tickers\n1997-01-01,"A"\n1996-01-01,"B"\n'])
def test_m3_invalid_fails_closed(bad):
    with pytest.raises(S.SourceError):
        S.parse_m3_history(bad)


def test_m5_membership_optout_is_exclusive_and_na_ticker_kept():
    csv = "symbol,name,opt-in,opt-out\nNA,Na Inc,2000-01-01,2010-01-01\nZZZ,Z,2005-01-01,\n"
    m5 = S.parse_m5_history(csv)
    assert S.members_at_m5(m5, TS("2009-12-31")) == {"NA", "ZZZ"}
    assert S.members_at_m5(m5, TS("2010-01-01")) == {"ZZZ"}
    assert S.members_at_m5(m5, TS("1999-12-31")) == set()  # before first opt-in
    with pytest.raises(S.SourceError):
        S.parse_m5_history("x,y\n1,2\n")


def test_m2_parse_backroll_and_before_2012():
    cur, chg = S.parse_m2_changes(M2_HTML)
    assert cur == ["AAA", "NEW"]
    assert chg["date"].tolist() == [TS("2020-06-01"), TS("2015-03-03"), TS("2012-01-13")]  # footnote stripped, newest first
    assert S.members_at_m2(cur, chg, TS("2021-01-01")) == {"AAA", "NEW"}
    assert S.members_at_m2(cur, chg, TS("2019-01-01")) == {"AAA", "OLD"}  # NEW added later, OLD removed later; blank cell ignored
    assert S.members_at_m2(cur, chg, TS("2014-01-01")) == {"AAA", "OLD", "SOLO"}  # SOLO removed in 2015
    assert S.members_at_m2(cur, chg, TS("2012-01-13")) == {"AAA", "OLD", "SOLO"}  # change on the date is already applied
    with pytest.raises(S.SourceError):  # S&P 400 before 2012 is not covered: no guess
        S.members_at_m2(cur, chg, TS("2011-12-31"))


def test_m2_missing_tables_or_bad_date_fail_closed():
    with pytest.raises(S.SourceError):
        S.parse_m2_changes("<table><tr><th>Symbol</th></tr><tr><td>A</td></tr></table>")
    with pytest.raises(S.SourceError):
        S.parse_m2_changes(M2_HTML.replace("June 1, 2020[5]", "someday"))


def test_av_listing_parse_and_json_reply_fails_closed():
    csv = b"symbol,name,exchange,assetType,ipoDate,delistingDate,status\nNA,N,NYSE,Stock,2000-01-01,2010-02-02,Delisted\n"
    df = S.parse_av_listing(csv)
    assert df["symbol"].tolist() == ["NA"] and df["delistingDate"].iloc[0] == TS("2010-02-02")
    with pytest.raises(S.SourceError):
        S.parse_av_listing(b'{"Information": "rate limit"}')


def test_api_key_from_env_file_and_never_in_errors(tmp_path):
    assert S.load_api_key(None, environ={}) is None
    env = tmp_path / ".env"
    env.write_text("OTHER=1\nALPHAVANTAGE_API_KEY=sekret123\n")
    assert S.load_api_key(env, environ={}) == "sekret123"
    assert S.load_api_key(env, environ={"ALPHAVANTAGE_API_KEY": "fromenv"}) == "fromenv"
    env.write_text("ALPHAVANTAGE_API_KEY=\n")
    assert S.load_api_key(env, environ={}) is None  # empty value = no key

    def boom(url, **kw):
        raise requests.ConnectionError(f"failed {url} apikey=sekret123")

    with pytest.raises(S.SourceError) as e:
        S.fetch_av_listing("delisted", "sekret123", getter=boom)
    assert "sekret123" not in str(e.value) and "sekret123" not in repr(e.value.__cause__)


def test_http_error_status_fails_closed():
    class R:
        status_code = 429
        content = b""

    with pytest.raises(S.SourceError):
        S.http_get("https://x.test/a?apikey=k", getter=lambda *a, **k: R())
    with pytest.raises(ValueError):
        S.fetch_av_listing("bogus", "k")


def _hist(rows):
    def fn(sym):
        r = rows[sym]
        if isinstance(r, Exception):
            raise r
        return r
    return fn


def _frame(first, last):
    from apexres.fetch import RAW_COLS
    idx = pd.bdate_range(first, last)
    return pd.DataFrame(1.0, index=idx, columns=RAW_COLS)  # SYNTHETIC: only shape matters


def test_probe_symbol_statuses():
    h = _hist({"OK": _frame("2000-01-03", "2001-01-03"), "GONE": Exception("No data found, symbol may be delisted"),
               "EMPTY": pd.DataFrame(), "THROTTLE": Exception("Too Many Requests. Rate limited")})
    ok = probe_symbol("OK", h)
    assert (ok["status"], ok["first"], ok["last"]) == ("ok", "2000-01-03", "2001-01-03")
    assert probe_symbol("GONE", h)["status"] == "no_data"
    assert probe_symbol("EMPTY", h)["status"] == "no_data"
    assert probe_symbol("THROTTLE", h)["status"] == "error"  # never counted as "no data"


def test_run_probe_is_resumable_and_retries_errors(tmp_path):
    log = tmp_path / "s.jsonl"
    calls = []
    rows = {"A": _frame("2000-01-03", "2000-02-03"), "B": Exception("Too Many Requests")}

    def fn(s):
        calls.append(s)
        r = rows[s]
        if isinstance(r, Exception):
            raise r
        return r

    run_probe(["A", "B"], log, history_fn=fn, pause=0, sleep=lambda _: None)
    rows["B"] = Exception("No data found")
    st = run_probe(["A", "B"], log, history_fn=fn, pause=0, sleep=lambda _: None)
    assert calls == ["A", "B", "B"]  # A not refetched, errored B retried
    assert st["B"]["status"] == "no_data" and load_status(log)["B"]["status"] == "no_data"


def test_coverage_at_all_categories_and_empty():
    status = {"P": {"status": "ok", "first": "2000-01-03", "last": "2010-01-04"},
              "LATE": {"status": "ok", "first": "2005-01-03", "last": "2010-01-04"},
              "ENDED": {"status": "ok", "first": "1990-01-02", "last": "2001-01-02"},
              "ND": {"status": "no_data"}, "ERR": {"status": "error"}}
    c = coverage_at({"P", "LATE", "ENDED", "ND", "ERR", "UNK"}, status, TS("2002-06-03"))
    assert (c["members"], c["priced"], c["starts_after"], c["ends_before"], c["no_data"], c["error"],
            c["unprobed"]) == (6, 1, 1, 1, 1, 1, 1)
    assert c["share_priced"] == round(1 / 6, 4) and c["missing"] == ["ENDED", "ERR", "LATE", "ND", "UNK"]
    assert coverage_at({"P"}, status, TS("2000-01-03"))["priced"] == 1  # first bar day is inclusive
    assert coverage_at(set(), status, TS("2002-06-03"))["share_priced"] is None


def test_classify_missing():
    assert classify_missing("A", {"A"}, {"A"}) == "av+m5"
    assert classify_missing("A", {"A"}, set()) == "av_delisted"
    assert classify_missing("A", set(), {"A"}) == "m5_delisting_event"
    assert classify_missing("A", set(), set()) == "no_listing_evidence"


def test_recycled_suspects_flags_series_continuing_past_av_delisting_date():
    from apexres.pit.run import recycled_suspects
    av = pd.DataFrame({"symbol": ["A", "B", "C", "D"], "assetType": ["Stock"] * 4,
                       "delistingDate": [TS("2010-01-01"), TS("2010-01-01"), TS("2010-01-01"), pd.NaT]})
    status = {"A": {"status": "ok", "first": "2015-01-01", "last": "2026-01-01"},  # new holder of the ticker
              "B": {"status": "ok", "first": "2000-01-03", "last": "2009-12-31"},  # ends before delisting: plausible
              "C": {"status": "no_data"}, "D": {"status": "ok", "first": "2000-01-03", "last": "2026-01-01"}}
    assert recycled_suspects({"av_delisted": av}, status) == {"A"}
    assert recycled_suspects({"av_delisted": None}, status) == set()
