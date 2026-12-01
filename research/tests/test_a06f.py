"""A0.6f (pr-0.5) sandbox tests. SYNTHETIC data only, labelled; never reported as results."""
import inspect
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from test_sim_portfolio import replay, trade

from apexres import a06f, config, data
from apexres import portfolio as pf
from apexres.a06f import candidates, hyp, keys, oracle, runs, tables
from apexres.runner import Engine

SYN = "SYNTHETIC test data - not history"


# ---------------------------------------------------------------- budget
def test_run_budget_125_full_and_16_reduced_and_keys_unique():
    full, red = runs.run_keys(True), runs.run_keys(False)
    assert len(full) == 125 == 6 + 4 + 3 + 3 + 3 + 100 + 3 + 3
    assert len(red) == 16 == 6 + 4 + 3 + 3
    assert len({k["key"] for k in full}) == 125
    assert sum(k["role"] == "reused" for k in full) == 6
    assert {k["run_no_9"] for k in full if k["role"] == "reused"} == {616, 754, 619, 622, 633, 645}


def test_hypothesis_and_test_counts():
    assert a06f.N_HYPOTHESES == 7 == len(a06f.HYPS) and a06f.N_PRIMARY_TESTS == 14 == 2 * a06f.N_HYPOTHESES


def test_exit_alternatives_use_registered_values_only():
    labels = {s["label"] for s in config.block_X()}
    assert set(a06f.EXIT_RUN_LABEL.values()) <= labels
    assert a06f.EXIT_H["H-F1"] == dict(exit_model=2, sma_closes=2) and a06f.EXIT_H["H-F2"] == dict(exit_model=3, donch_breaks=2)
    for h in ("H-F3", "H-F4"):
        s = runs._x_spec(a06f.EXIT_RUN_LABEL[h])["params"]
        assert (s["atr_period"], s["atr_mult"]) == (7, 4)


def test_spec_2x_cost_and_reference_unchanged():
    s = runs.spec_for({"key": "X-2x-H-F2", "role": "exit-2x", "h": "H-F2"})
    assert s["params"]["cost_mult"] == 2.0 and s["params"]["exit_model"] == 3 and s["block"] == "A06F"
    assert runs.spec_for({"key": "O-1x-H-F5", "role": "order", "h": "H-F5"})["params"] == config.block_ref()[0]["params"]


# ---------------------------------------------------------------- replay hooks
def test_replay_status_and_relaxed_cash_upper_bound():
    # two same-bar candidates whose notional (10 % of equity each) cannot both be funded at 8 % cash risk sizing
    tr = [trade(tk=0, fill=100.0, st0=99.0), trade(tk=1, fill=100.0, st0=99.0), trade(tk=2, fill=100.0, st0=99.0)]
    r = replay(tr, leg_risk=0.01, port=5.0, daily=5.0, camp=5.0)
    *_, skip_caps, skip_cash, status = r
    assert list(status) == [1, 1, 2] or (status == 1).sum() + (status == 2).sum() == 3
    assert skip_cash == (status == 2).sum()


def test_nocash_flag_accepts_what_cash_rejects():
    tr = [trade(tk=i, fill=100.0, st0=99.5, xpx=101.0) for i in range(4)]
    kw = dict(leg_risk=0.02, port=50.0, daily=50.0, camp=50.0)
    with_cash = replay(tr, **kw)
    assert with_cash[11] > 0  # some candidate skipped for cash
    # same call with the constraint removed
    C = np.full((4, 40), 100.0)
    paths = np.full((4, 2, 40), np.nan, dtype=np.float32)
    for t in tr:
        paths[t["tk"], 0, t["ep"]: t["xp"] + 1] = t["st0"]
    a = lambda k, dt=float: np.array([t.get(k, 0) for t in tr], dtype=dt)
    nc = pf.replay(a("tk", np.int64), a("leg", np.int64), a("ep", np.int64), a("fill"), a("st0"), a("xp", np.int64), a("xpx"),
                   a("rsn", np.int64), a("camp", np.int64), paths, C, 1, 0.02, 50.0, 50.0, 50.0, 0.01, 0.0, 100, True)
    assert nc[11] == 0 and nc[4].all()


def test_candidate_net_r_equals_replay_arithmetic():
    t = trade(fill=100.0, st0=95.0, xpx=112.0, rsn=2)
    for cm in (0.0, 1.0, 2.0):
        r = replay([t], cm=cm)
        pnl, risk = r[8][0], r[9][0]
        got = candidates.net_r(np.array([100.0]), np.array([95.0]), np.array([112.0]), np.array([2]), cm)[0]
        assert got == pytest.approx(pnl / risk, rel=1e-9)


# ---------------------------------------------------------------- engine hooks keep the reference hash
@pytest.fixture(scope="module")
def eng(syn_snapshot):
    return Engine(syn_snapshot)


def test_default_hooks_keep_hash_and_priority_override_changes_only_order(eng):
    s = config.block_ref()[0]
    h0 = eng.run(s)["manifest"]["output_hash"]
    n0 = len(eng.last_candidates)
    assert eng.run(s)["manifest"]["output_hash"] == h0
    ctx = eng.context("split+dividend")
    eng.priority_override = np.random.default_rng(1).random(ctx.p.n)
    eng.run(s)
    cand_over = eng.last_candidates
    eng.priority_override = None
    assert len(cand_over) == n0 and eng.run(s)["manifest"]["output_hash"] == h0
    assert cand_over["ep"].is_monotonic_increasing  # fill-bar order is never changed by the ordering rule


def test_order_key_function_only_acts_within_a_fill_bar_and_keeps_candidates(eng):
    s = config.block_ref()[0]
    eng.run(s)
    base = eng.last_candidates[["tk", "leg", "ep", "sb"]].sort_values(["tk", "ep"]).reset_index(drop=True)
    eng.order_key_fn = lambda ctx, t: -t["tk"].to_numpy(float)
    eng.run(s)
    c = eng.last_candidates
    eng.order_key_fn = None
    assert c["ep"].is_monotonic_increasing
    assert c[["tk", "leg", "ep", "sb"]].sort_values(["tk", "ep"]).reset_index(drop=True).equals(base)  # same candidate set
    for _, g in c.groupby("ep"):
        assert list(g["tk"]) == sorted(g["tk"], reverse=True)  # accepted-order = key order within the bar


# ---------------------------------------------------------------- ordering keys: signal-bar information only
def test_keys_use_only_tk_and_sb_columns(eng):
    ctx = eng.context("split+dividend")
    sk = keys.SignalKeys(ctx)
    t = pd.DataFrame({"tk": [0, 1, 2], "sb": [3000, 3100, 3200]})  # no future columns exist: any access would raise KeyError
    for name in a06f.ORDER_H.values():
        k = keys.make_order_fn(sk, name)(ctx, t)
        assert len(k) == 3


def test_keys_identical_when_the_future_differs_and_unknown_ranked_last(syn_snapshot, eng):
    ctx = eng.context("split+dividend")
    sk = keys.SignalKeys(ctx)
    sb = 5200
    cut = ctx.p.dates[sb]
    pt = data.load_panel(eng.snapshot_dir, "split+dividend", end=cut, check_hash=False)
    from apexres.runner import Ctx
    skt = keys.SignalKeys(Ctx(pt))
    tk = np.arange(ctx.p.n)
    bars = np.full(len(tk), sb)
    for name in a06f.ORDER_H.values():
        assert np.array_equal(sk.score(name, tk, bars), skt.score(name, tk, bars), equal_nan=True)
    # perturb the future of the full panel (bars > sb) and recompute: keys at sb unchanged
    p2 = data.load_panel(eng.snapshot_dir, "split+dividend", check_hash=False)
    for arr in (p2.O, p2.H, p2.L, p2.C, p2.V):
        arr[:, sb + 1:] = arr[:, sb + 1:] * 3.0
    sk2 = keys.SignalKeys(Ctx(p2))
    for name in a06f.ORDER_H.values():
        assert np.array_equal(sk.score(name, tk, bars), sk2.score(name, tk, bars), equal_nan=True)
    unknown = keys.order_key(sk, "C1", np.array([0]), np.array([10]))  # before any 36-month window exists
    assert np.isposinf(unknown[0])


def test_order_key_ranks_best_first_unknown_last_and_ties_are_counted():
    class SK(keys.SignalKeys):
        def __init__(self):
            pass

        def score(self, name, tk, sb):
            return np.array([2.0, 5.0, np.nan, 5.0])
    k = keys.order_key(SK(), "stop_pct", np.arange(4), np.zeros(4, int))
    assert list(np.argsort(k, kind="stable")) == [1, 3, 0, 2]  # highest score first, equal scores keep input order, unknown last
    c = keys.tie_and_unknown_counts(np.array([7, 7, 7, 7]), k)
    assert c == {"tied_candidates": 2, "unknown_keys": 1}


def test_oracle_is_isolated_and_labelled():
    assert oracle.LABEL == "ORACLE-NOT-A-RULE"
    pkg = Path(inspect.getfile(a06f)).parent
    ksrc = (pkg / "keys.py").read_text()
    code = "\n".join(l for l in ksrc.splitlines() if not l.lstrip().startswith("#"))
    assert "oracle" not in code.split('"""', 2)[2].lower() and not re.search(r"\b(xpx|rsn|mfe_r|mae_r|xp)\b", code.split('"""', 2)[2])
    assert set(a06f.ORDER_H.values()) == {"stop_pct", "C1", "C5"}
    t = pd.DataFrame({"fill": [100, 100.0], "st0": [90, 90.0], "xpx": [120, 80.0]})
    best, worst = oracle.make_oracle_fn(True)(None, t), oracle.make_oracle_fn(False)(None, t)
    assert best[0] < best[1] and worst[0] > worst[1]


# ---------------------------------------------------------------- statistics and verdict
def _trades(n, mean, seed, ninst=40):
    r = np.random.default_rng(seed)
    x = r.normal(mean, 1.0, n)
    return pd.DataFrame({"tk": r.integers(0, ninst, n), "ep": np.sort(r.integers(0, 5000, n)), "r_mult": x, "mfe_r": np.abs(x) + 1.0,
                         "pnl": x * 100.0, "rsn": 2})


def test_bootstrap_pair_is_seeded_and_separates_better_from_equal_arms():
    a, b = _trades(400, 0.4, 1), _trades(400, 0.0, 2)
    r1, r2 = hyp.bootstrap_pair(a, b, 300, 5), hyp.bootstrap_pair(a, b, 300, 5)
    assert r1 == r2 and r1["O1_diff"] > 0 and r1["O1_p"] < 0.05
    same = hyp.bootstrap_pair(b, b, 300, 5)
    assert same["O1_diff"] == 0 and same["O1_p"] > 0.9  # difference 0 is "not in the stated direction"
    assert hyp.bootstrap_pair(b, a, 300, 5)["O1_p"] > 0.9


def test_adjust_excludes_insufficient_tests_and_bonferroni_uses_family_14():
    adj = hyp.adjust({"a": 0.001, "b": 0.02})
    assert adj["excluded"] == 12 and adj["Bonferroni"] == pytest.approx([0.014, 0.28])
    assert adj["BH"] == pytest.approx([0.002, 0.02]) and adj["BH_m14"][0] >= adj["BH"][0]
    assert hyp.adjust({})["keys"] == []


def _evidence(**o):
    d = {"family": "exit", "insufficient_sample": False, "O1_diff": 0.3, "O2_in_direction": True, "windows": {"pass": True},
         "cost_2x": {"same_sign": True}, "sign_checks": {"closed_only": {"insufficient_sample": False, "same_sign": True},
                                                          "without_top1": {"insufficient_sample": False, "same_sign": True},
                                                          "without_top5": {"insufficient_sample": False, "same_sign": True}}}
    d.update(o)
    return d


def test_verdict_labels_follow_the_rule_literally():
    adj = {"keys": ["H-F1-O1", "H-F1-O2"], "BH": [0.05, 0.05], "BY": [0.05, 0.05], "Bonferroni": [0.05, 0.05], "BH_m14": [0.05, 0.05]}
    assert hyp.verdict("H-F1", _evidence(), adj)["label"] == "evidence consistent with H"
    adj_w = {**adj, "BY": [0.5, 0.5]}
    assert hyp.verdict("H-F1", _evidence(), adj_w)["label"] == "weak evidence"
    assert hyp.verdict("H-F1", _evidence(O1_diff=-0.1), adj)["label"] == "not supported"
    for k in ("closed_only", "without_top1", "without_top5"):
        sc = _evidence()["sign_checks"]
        sc[k] = {"insufficient_sample": False, "same_sign": False}
        assert hyp.verdict("H-F1", _evidence(sign_checks=sc), adj)["label"] == "not supported"
    assert hyp.verdict("H-F1", _evidence(windows={"pass": False}), adj)["label"] == "not supported"
    assert hyp.verdict("H-F1", _evidence(cost_2x={"same_sign": False}), adj)["label"] == "not supported"
    assert hyp.verdict("H-F1", {"insufficient_sample": True}, adj)["label"] == "insufficient sample"
    o = _evidence(family="order", control_e=False)
    adj_o = {**adj, "keys": ["H-F5-O1", "H-F5-O2"]}
    assert hyp.verdict("H-F5", o, adj_o)["label"] == "no evidence beyond the universe's own bias"


def test_window_rule_needs_four_evaluable_windows_and_four_same_sign():
    dates = pd.bdate_range("2000-01-01", "2017-12-29")
    pos = lambda s: dates.searchsorted(pd.Timestamp(s))
    def mk(means, n=40):
        rows = []
        for (a, b), m in zip(a06f.DAILY_WINDOWS, means):
            r = np.random.default_rng(3)
            rows.append(pd.DataFrame({"tk": r.integers(0, 30, n), "ep": np.linspace(pos(a) + 1, pos(b) - 1, n).astype(int),
                                      "r_mult": r.normal(m, 0.1, n), "mfe_r": 2.0, "pnl": 1.0, "rsn": 2}))
        return pd.concat(rows)
    alt, ref = mk([1, 1, 1, 1, -1]), mk([0, 0, 0, 0, 0])
    w = hyp.window_signs(alt, ref, dates, 1.0)
    assert w["evaluable"] == 5 and w["same_sign"] == 4 and w["pass"]
    thin = alt[~alt["ep"].between(pos("2008-01-01"), pos("2011-12-31"))]  # two windows lose their trades
    assert hyp.window_signs(thin, ref, dates, 1.0)["pass"] is False


def test_sign_checks_remove_top_instruments_from_both_arms():
    ref = _trades(300, 0.0, 4)
    ref.loc[ref["tk"] == 0, "pnl"] = 1e6
    alt = _trades(300, 0.0, 5)
    assert hyp.top_instruments(ref, 1)[0] == 0
    s = hyp.sign_checks(alt, ref, 1.0)
    assert s["without_top1"]["trades_ref"] == int((ref["tk"] != 0).sum()) and s["without_top1"]["trades_alt"] == int((alt["tk"] != 0).sum())
    assert s["closed_only"]["trades_alt"] == len(alt)  # no end-of-data rows here


# ---------------------------------------------------------------- tables
def test_s4_counts_mixed_bars_and_precondition():
    c = pd.DataFrame({"ep": [1, 1, 1, 2, 2, 3, 4, 4], "status": [1, 2, 2, 1, 1, 2, 1, 2]})
    m = runs.s4(c)
    assert m["contested_bars"] == 3 and m["mixed_bars"] == 2 and m["candidates_in_mixed_bars"] == 5
    assert m["precondition_met"] is False  # 2 < 30


def test_tables_report_insufficient_sample_instead_of_zero():
    tr = pd.DataFrame({"tk": [0, 1], "rsn": [2, 5], "fill": [100.0, 100.0], "st0": [90.0, 90.0], "mfe_r": [1.0, 2.0], "mae_r": [0.5, 0.5],
                       "r_mult": [-1.0, 3.0], "pnl": [-1.0, 3.0], "hold": [5, 50], "fills_below_stop": [False, False],
                       "stop_slip_r": [0.1, np.nan]})
    e = tables.e1(tr)
    assert (e["note"] == "insufficient sample").all() and "mean_mfe_r" not in e.columns or e["mean_mfe_r"].isna().all()
    assert (tables.e3(tr)["note"].dropna() == "insufficient sample").all()
    assert (tables.e4(tr)["note"].dropna() == "insufficient sample").all()


def test_s3_marks_censored_and_never_sums_pnl():
    n = 40
    c = pd.DataFrame({"status": [2] * n, "censored": [True] + [False] * (n - 1), "r_pre_cost": np.linspace(-1, 2, n), "r_net": np.linspace(-1.1, 1.9, n)})
    s = tables.s3(c)
    row = s.iloc[0]
    assert "counterfactual, not realised" in row["group"] and row["censored"] == 1
    assert not any("pnl" in col.lower() for col in s.columns)


def test_s3_counts_daily_cap_status_5_as_risk_cap_skip():
    st = np.array([1] * 586 + [2] * 939 + [5] * 3)
    n = len(st)
    c = pd.DataFrame({"status": st, "censored": [False] * n, "r_pre_cost": np.linspace(-1, 2, n), "r_net": np.linspace(-1.1, 1.9, n)})
    s = tables.s3(c)
    row = s[s["group"].str.startswith("skipped by risk caps")].iloc[0]
    assert row["candidates"] == 3


# ---------------------------------------------------------------- integrity of the package
def test_manifest_carries_pr05_fields(eng):
    eng.protocol_version, eng.po_approval_ref = a06f.PROTOCOL_VERSION, a06f.PO_APPROVAL_REF
    eng.extra_manifest = {"a06f": {"hypothesis_id": "H-F5", "po_approval_ref": a06f.PO_APPROVAL_REF}}
    m = eng.run(config.block_ref()[0])["manifest"]
    eng.protocol_version, eng.extra_manifest = "pr-0.3", {}
    assert m["protocol_version"] == "pr-0.5" and m["po_approval_ref"].endswith("issues/23#issuecomment-7304098951")
    assert m["label"].startswith("RESEARCH")


def test_holdout_stays_closed_and_no_production_import(syn_snapshot):
    with pytest.raises(PermissionError):
        data.load_panel(syn_snapshot, "split+dividend", end=data.DEV_END + pd.Timedelta(days=1), check_hash=False)
    p = data.load_panel(syn_snapshot, "split+dividend", check_hash=False)
    assert p.dates.max() < pd.Timestamp(a06f.HOLDOUT_START)
    pkg = Path(inspect.getfile(a06f)).parent
    for f in pkg.glob("*.py"):
        src = f.read_text()
        assert "open_holdout=True" not in src
        assert not re.search(r"^\s*(from|import)\s+(domain|backend|frontend)\b", src, re.M), f
    root = Path(__file__).resolve().parents[2]
    prod = [q for q in root.rglob("*.py") if "research" not in q.parts and ".venv" not in q.parts and "node_modules" not in q.parts]
    assert not any("apexres" in q.read_text() for q in prod)
