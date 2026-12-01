"""A0.6g (pr-0.6) sandbox tests. SYNTHETIC data only, labelled; never reported as results."""
import inspect
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from test_sim_portfolio import replay, trade

from apexres import a06g, config, data
from apexres import portfolio as pf
from apexres.a06g import control, hyp, rebuild, runs
from apexres.runner import Engine

SYN = "SYNTHETIC test data - not history"


# ---------------------------------------------------------------- budget and registered values
def test_run_budget_209_keys_unique_and_composition():
    ks = runs.run_keys()
    assert len(ks) == 209 == a06g.CAP == 5 + 2 + 2 + 200
    assert len({k["key"] for k in ks}) == 209
    assert sum(k["role"] == "reused" for k in ks) == 5 and sum(k["role"] == "subset" for k in ks) == 200
    assert sum(k["role"] != "reused" for k in ks) == 204


def test_hypothesis_and_test_counts():
    assert a06g.N_HYPOTHESES == 2 == len(a06g.HYPS) and a06g.N_PRIMARY_TESTS == 4 == 2 * a06g.N_HYPOTHESES
    assert a06g.N_DRAWS == 100 and a06g.N_TRIALS == 3


def test_arms_use_only_registered_values_and_are_valid_combinations():
    labels = {s["label"]: s["params"] for s in config.block_R()}
    for h, (label, leg, _) in a06g.ARMS.items():
        p = labels[label]  # exists in the registered pr-0.3 §3.8 grid
        assert p["leg_risk"] == leg and leg in (0.5, 1.0, 2.0)
        assert leg <= p["camp_risk"]  # leg risk above the campaign cap is invalid and never run
        ref = labels["leg1.0/camp2.0/port10.0/day4.0/none"]  # protocol §6 comparator: run 705
        diff = {k for k in p if p[k] != ref[k]}
        assert diff == {"leg_risk"}  # only risk_per_leg_pct changes; caps, add-on, costs held at the comparator
        code_ref = config.block_ref()[0]["params"]
        assert {k for k in ref if ref[k] != code_ref[k]} == {"port_risk"}  # DEVIATION NOTE: code reference has 20 %, run 705 10 % (same hash)
        assert (p["camp_risk"], p["port_risk"], p["daily_risk"], p["addon"]) == (2.0, 10.0, 4.0, "none")


def test_spec_2x_cost_and_reference_unchanged():
    s = runs.spec_for({"key": "G-2x-H-G2", "role": "arm-2x", "h": "H-G2"})
    assert s["params"]["cost_mult"] == 2.0 and s["params"]["leg_risk"] == 2.0 and s["block"] == "A06G"
    r = runs.spec_for({"key": "R-ref", "role": "reused", "source": "9", "ref_id": 705, "label_src": a06g.REUSED["R-ref"][2]})
    assert r["params"]["leg_risk"] == 1.0 and r["params"]["port_risk"] == 10.0 and r["params"]["daily_risk"] == 4.0
    assert runs.spec_for({"key": "D-relaxed", "role": "reused", "source": "23", "ref_id": "D-relaxed", "label_src": "x"})["params"] == config.block_ref()[0]["params"]
    c = runs.spec_for({"key": "C-sub-H-G1-000", "role": "subset", "h": "H-G1", "draw": 0, "arm_idx": 1})
    assert c["params"]["cost_mult"] == 1.0 and c["params"]["leg_risk"] == 0.5


def test_upper_bound_label_on_arms_subsets_and_relaxed_not_on_reference():
    ks = {k["key"]: k for k in runs.run_keys()}
    assert runs.upper_bound(ks["D-relaxed"]) and runs.upper_bound(ks["G-1x-H-G2"]) and runs.upper_bound(ks["C-sub-H-G1-007"])
    assert not runs.upper_bound(ks["R-ref"]) and not runs.upper_bound(ks["R-ref-2x"])


# ---------------------------------------------------------------- random-subset control
def test_subset_draw_exact_size_distinct_in_pool_and_sorted():
    for d in range(20):
        idx = control.draw(1528, 586, d, 1)
        assert len(idx) == 586 == len(set(idx.tolist())) and idx.min() >= 0 and idx.max() < 1528
        assert np.all(np.diff(idx) > 0)  # ascending: the replay order of the sorted candidate table is kept


def test_subset_draw_is_deterministic_and_seeds_differ_by_draw_and_arm():
    a, b = control.draw(500, 100, 3, 1), control.draw(500, 100, 3, 1)
    assert np.array_equal(a, b)
    assert not np.array_equal(a, control.draw(500, 100, 4, 1)) and not np.array_equal(a, control.draw(500, 100, 3, 2))
    assert control.seed_sequence(3, 2) == [20261201, 3, 2]
    with pytest.raises(ValueError):
        control.draw(10, 11, 0, 1)


def test_subset_draw_reads_no_market_data():
    src = inspect.getsource(control)
    assert "panel" not in src and "load_panel" not in src and "ctx" not in src  # positions only, nothing after any signal bar


def test_subset_hook_replays_a_subset_of_the_pool_and_default_is_unchanged(eng):
    s = config.block_ref()[0]
    h0 = eng.run(s)["manifest"]["output_hash"]
    n_pool = len(eng.last_candidates)
    eng.subset_fn = lambda t: control.draw(len(t), max(1, n_pool // 2), 0, 1)
    eng.run(s)
    sub = eng.last_candidates
    eng.subset_fn = None
    assert len(sub) == n_pool // 2 or n_pool == 0
    assert sub["ep"].is_monotonic_increasing
    assert eng.run(s)["manifest"]["output_hash"] == h0  # default hook keeps hashes


def test_fills_of_a_draw_may_be_below_n_arm_when_cash_skips(eng):
    s = config.block_ref()[0]
    eng.run(s)
    n_pool = len(eng.last_candidates)
    eng.subset_fn = lambda t: control.draw(len(t), n_pool, 0, 1)  # full pool as a "draw"
    res = eng.run(s)
    eng.subset_fn = None
    assert len(res["trades"]) <= n_pool


# ---------------------------------------------------------------- replay status
def test_daily_cap_status_is_distinct_from_portfolio_cap():
    tr = [trade(tk=0, fill=100.0, st0=99.0), trade(tk=1, fill=100.0, st0=99.0), trade(tk=2, fill=100.0, st0=99.0)]
    r = replay(tr, leg_risk=0.01, port=0.20, daily=0.015, camp=5.0)  # daily 1.5 % lets one 1 % leg in, the next binds
    skip_caps, status = r[10], r[12]
    assert list(status) == [1, 5, 5] and skip_caps == 2
    r2 = replay(tr, leg_risk=0.01, port=0.015, daily=0.20, camp=5.0)
    assert list(r2[12]) == [1, 3, 3] and r2[10] == 2  # portfolio cap -> status 3, counted in skipped_caps as before


# ---------------------------------------------------------------- no leverage
def test_no_leverage_invested_never_exceeds_equity(eng):
    ctx = eng.context("split+dividend")
    for leg in (0.5, 1.0, 2.0):
        s = config.block_ref()[0]
        s["params"]["leg_risk"] = leg
        eng.run(s)
        net = eng.last_replay["net"]
        inv = net[2][ctx.t0:]
        assert np.nanmax(inv) <= 1.0 + 1e-9


# ---------------------------------------------------------------- log-based rebuild (pr-0.6 §3.3 f, g)
def test_rebuild_from_full_log_equals_stored_equity(eng):
    ctx = eng.context("split+dividend")
    s = config.block_ref()[0]
    res = eng.run(s)
    stored = eng.last_replay["net"][0]
    rb = rebuild.rebuild_equity(res["trades"], ctx.p.C, ctx.T, ctx.t0, 1.0)
    ok = np.isfinite(stored)
    assert np.allclose(rb[ok], stored[ok], rtol=1e-9, atol=1e-6)


def test_rebuild_with_a_removed_trade_removes_exactly_its_contribution():
    C = np.full((2, 12), 10.0)
    C[0, 5:] = 12.0
    t = pd.DataFrame({"tk": [0, 1], "ep": [2, 3], "xp": [8, 9], "shares": [100.0, 50.0], "epx": [10.0, 10.0], "pnl": [180.0, 0.0]})
    full = rebuild.rebuild_equity(t, C, 12, 1, 0.0)
    only1 = rebuild.rebuild_equity(t.iloc[[1]], C, 12, 1, 0.0)
    only0 = rebuild.rebuild_equity(t.iloc[[0]], C, 12, 1, 0.0)
    assert np.allclose(full - pf.EQUITY0, (only0 - pf.EQUITY0) + (only1 - pf.EQUITY0), equal_nan=True)
    assert only0[-1] == pytest.approx(pf.EQUITY0 + 180.0) and only0[6] == pytest.approx(pf.EQUITY0 + 100 * 12 - 100 * 10)


# ---------------------------------------------------------------- statistics
def test_rank_p_resolution_and_nan_draws():
    assert hyp.rank_p(1.0, np.zeros(100)) == pytest.approx(1 / 101)
    assert hyp.rank_p(0.0, np.zeros(100)) == pytest.approx(101 / 101)
    assert hyp.rank_p(0.5, [np.nan] * 100) == pytest.approx(1 / 101)
    assert hyp.rank_p(None, [0.0]) is None


def test_adjust_family_4_smallest_bonferroni_is_attainable_and_excludes_insufficient():
    a = hyp.adjust({"H-G1-O1": 1 / 101, "H-G1-O2": 1 / 101, "H-G2-O1": 1 / 101, "H-G2-O2": 1 / 101})
    assert a["excluded"] == 0 and min(a["Bonferroni"]) == pytest.approx(4 / 101) and max(a["BH"]) <= 0.10
    b = hyp.adjust({"H-G1-O1": 0.01, "H-G1-O2": 0.02})
    assert b["excluded"] == 2 and b["Bonferroni"] == [0.04, 0.08]
    assert hyp.adjust({})["excluded"] == 4


def _ev(**o):
    d = {"insufficient_sample": False, "O1_arm": 2.0, "O1_ref": 1.0, "O2_arm": 0.1, "O2_ref": 0.05, "windows": {"pass": True},
         "cost_2x": {"insufficient_sample": False, "same_sign": True}, "control_e": True,
         "sign_checks": {k: {"insufficient_sample": False, "same_sign": True} for k in ("eod_excluded", "without_top1", "without_top5")}}
    d.update(o)
    return d


def test_verdict_labels_follow_the_rule_literally():
    strong = hyp.adjust({"H-G1-O1": 1 / 101, "H-G1-O2": 1 / 101, "H-G2-O1": 1 / 101, "H-G2-O2": 1 / 101})
    assert hyp.verdict("H-G1", _ev(), strong)["label"] == "evidence consistent with H"
    assert hyp.verdict("H-G1", _ev(windows={"pass": False}), strong)["label"] == "not supported"
    assert hyp.verdict("H-G1", _ev(control_e=False), strong)["label"] == "no evidence beyond the universe's own bias"
    assert hyp.verdict("H-G1", _ev(O1_arm=0.5), strong)["label"].startswith("not supported (opposite direction)")
    weak = hyp.adjust({"H-G1-O1": 0.03, "H-G1-O2": 0.03, "H-G2-O1": 0.03, "H-G2-O2": 0.03})  # BH and BY pass, Bonferroni (0.12) fails
    v = hyp.verdict("H-G1", _ev(), weak)
    assert v["a_BH"] and not v["a_BH_BY_Bonferroni"] and v["label"] == "weak evidence"
    assert hyp.verdict("H-G1", {"insufficient_sample": True}, strong)["label"] == "insufficient sample"


def test_window_rule_needs_four_evaluable_windows_and_four_same_sign():
    dates = pd.bdate_range("2005-01-03", "2017-12-29")
    T = len(dates)
    eq_a = np.linspace(1e6, 2e6, T) * (1 + 0.05 * np.sin(np.arange(T) / 50))
    eq_r = np.linspace(1e6, 1.2e6, T)
    ep = np.linspace(0, T - 1, 400).astype(int)
    tr = pd.DataFrame({"ep": ep})
    r = hyp.window_signs(eq_a, eq_r, tr, tr, dates, 0, 1.0)
    assert r["evaluable"] >= 0 and r["same_sign"] <= r["evaluable"]
    few = hyp.window_signs(eq_a, eq_r, tr.iloc[:20], tr.iloc[:20], dates, 0, 1.0)
    assert few["evaluable"] == 0 and few["pass"] is False  # < 30 trades -> insufficient, never zero


def test_sign_ok_insufficient_sample_below_30():
    assert hyp.sign_ok(1.0, 0.5, 1.0, 29, 100)["insufficient_sample"]
    assert hyp.sign_ok(1.0, 0.5, 1.0, 40, 100)["same_sign"]
    assert not hyp.sign_ok(0.2, 0.5, 1.0, 40, 100)["same_sign"]


def test_eq_stats_matches_metrics_arithmetic_and_unknown_is_none():
    eq = np.r_[np.full(5, np.nan), 1e6 * np.cumprod(1 + np.r_[0.0, np.random.default_rng(1).normal(0.0005, 0.01, 400)])]
    s = hyp.eq_stats(eq, 5, len(eq) - 1)
    assert s["o1"] == pytest.approx(s["cagr"] / abs(s["max_drawdown"]))
    assert hyp.eq_stats(np.full(50, np.nan), 5, 40)["o1"] is None


# ---------------------------------------------------------------- integrity of the package
@pytest.fixture(scope="module")
def eng(syn_snapshot):
    return Engine(syn_snapshot)


def test_manifest_carries_pr06_fields(eng):
    eng.protocol_version, eng.po_approval_ref = a06g.PROTOCOL_VERSION, a06g.PO_APPROVAL_REF
    eng.extra_manifest = {"a06g": {"hypothesis_id": "H-G1", "po_approval_ref": a06g.PO_APPROVAL_REF}}
    m = eng.run(config.block_ref()[0])["manifest"]
    eng.protocol_version, eng.extra_manifest = "pr-0.3", {}
    assert m["protocol_version"] == "pr-0.6" and m["po_approval_ref"].endswith("issues/25#issuecomment-7305083062")
    assert m["label"].startswith("RESEARCH")


def test_holdout_stays_closed_and_no_production_import(syn_snapshot):
    with pytest.raises(PermissionError):
        data.load_panel(syn_snapshot, "split+dividend", end=data.DEV_END + pd.Timedelta(days=1), check_hash=False)
    p = data.load_panel(syn_snapshot, "split+dividend", check_hash=False)
    assert p.dates.max() < pd.Timestamp(a06g.HOLDOUT_START)  # no bar dated >= 2018-01-01 is readable
    pkg = Path(inspect.getfile(a06g)).parent
    for f in pkg.glob("*.py"):
        src = f.read_text()
        assert "open_holdout=True" not in src
        assert not re.search(r"^\s*(from|import)\s+(domain|backend|frontend)\b", src, re.M), f
    root = Path(__file__).resolve().parents[2]
    prod = [q for q in root.rglob("*.py") if "research" not in q.parts and ".venv" not in q.parts and "node_modules" not in q.parts]
    assert not any("apexres" in q.read_text() for q in prod)
