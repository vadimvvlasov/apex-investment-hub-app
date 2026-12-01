"""A0.6c (pr-0.4) sandbox tests. SYNTHETIC data only, labelled; never reported as results."""
import inspect
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from apexres import a06c, config, data
from apexres.a06c import attribution, features, partb, runs, selection, stats
from apexres.a06c.events import PairTable
from apexres.runner import Engine

SYN = "SYNTHETIC test data - not history"
rng = np.random.default_rng(5)


def synth_monthly(n=12, T=120, holes=True):
    r = rng.normal(0.007, 0.06, (n, T))
    C = 20 * np.cumprod(1 + r, axis=1)
    if holes:
        C[2, 40] = np.nan
        C[3, :20] = np.nan
    rm = rng.normal(0.005, 0.04, T)
    rm[0] = np.nan
    return C, rm


def test_features_match_naive_loop_implementation():
    C, rm = synth_monthly()
    f = features.compute(C, rm, block=5)
    checked = 0
    for k in range(C.shape[0]):
        for j in range(0, C.shape[1]):
            ref = features.naive_one(C[k], rm, j)
            if ref is None:
                assert not f["scored"][k, j]
                continue
            assert f["scored"][k, j], (k, j)
            for c in a06c.CHARS:
                assert f[c][k, j] == pytest.approx(ref[c], rel=1e-9, abs=1e-12)
            checked += 1
    assert checked > 100


def test_unknown_month_in_window_means_not_scored_and_never_filled():
    C, rm = synth_monthly()
    f = features.compute(C, rm)
    assert not f["scored"][2, 40:76].any()  # a NaN close poisons every window that contains its returns
    assert np.isnan(f["C1"][2, 40:76]).all()


def test_min_down_months_rule_blocks_scoring():
    C, rm = synth_monthly()
    rm_up = np.abs(rm) + 0.001  # no down months at all
    rm_up[0] = np.nan
    f = features.compute(C, rm_up)
    assert not f["scored"].any()


def test_no_look_ahead_scores_unchanged_when_future_changes():
    """Leakage unit test (pr-0.4 §4): same past, different future -> identical scores up to the cut."""
    C, rm = synth_monthly(holes=False)
    cut = 80
    C2, rm2 = C.copy(), rm.copy()
    C2[:, cut + 1:] = C2[:, cut + 1:] * rng.uniform(0.3, 3.0, C2[:, cut + 1:].shape)
    rm2[cut + 1:] = -0.5
    a = features.compute(C, rm)
    b = features.compute(C2, rm2)
    for c in a06c.CHARS + ("scored",):
        assert np.array_equal(a[c][:, : cut + 1], b[c][:, : cut + 1], equal_nan=True)
    tr = features.compute(C[:, : cut + 1], rm[: cut + 1])
    for c in a06c.CHARS:
        assert np.array_equal(a[c][:, : cut + 1], tr[c], equal_nan=True)


def test_top_fraction_size_tie_break_and_determinism():
    score = np.array([[3.0], [1.0], [3.0], [2.0], [0.5], [9.0], [np.nan]])
    scored = np.array([[1], [1], [1], [1], [1], [1], [0]], dtype=bool)
    sel = selection.top_fraction(score, scored)
    assert selection.n_selected(6) == 2 and sel.sum() == 2
    assert list(np.flatnonzero(sel[:, 0])) == [0, 5]  # 9.0 and the first of the tied 3.0 (lower index)
    assert np.array_equal(sel, selection.top_fraction(score, scored))
    assert not sel[6, 0]  # unscored is never selected
    assert selection.top_fraction(score, np.zeros_like(scored)).sum() == 0


def test_h6_is_intersection_of_c1_and_c2_terciles():
    C, rm = synth_monthly(n=60, T=130, holes=False)
    f = features.compute(C, rm)
    s = selection.hypothesis_sets(f)
    assert not (s["H6"] & ~s["H1"]).any() and not (s["H6"] & ~s["H2"]).any()
    assert set(s) == {"H1", "H2", "H3", "H4", "H5", "H6"}


def test_random_subset_sizes_membership_and_seeding():
    scored = rng.random((50, 10)) > 0.3
    sizes = np.array([selection.n_selected(int(c)) for c in scored.sum(0)])
    a = selection.control_draw(scored, sizes, "T", 3)
    b = selection.control_draw(scored, sizes, "T", 3)
    c = selection.control_draw(scored, sizes, "T", 4)
    assert np.array_equal(a, b) and not np.array_equal(a, c)
    assert np.array_equal(a.sum(0), sizes) and not (a & ~scored).any()


def test_daily_mask_uses_only_completed_month_ends_up_to_t():
    end_pos = np.array([4, 9, 14])
    sel = np.array([[True, False, True]])
    d = selection.to_daily(sel, end_pos, 20)
    assert not d[0, :4].any()                  # before the first completed month-end: nothing selected
    assert d[0, 4:9].all() and not d[0, 9:14].any() and d[0, 14:].all()


def test_weighted_median_equals_median_of_repeated_data():
    v = np.sort(rng.normal(size=41))
    for _ in range(20):
        w = rng.integers(0, 4, 41)
        if w.sum() == 0:
            continue
        assert stats.weighted_median_sorted(v, w) == pytest.approx(np.median(np.repeat(v, w)))


def test_bootstrap_counts_are_resamples():
    c = stats.boot_counts(17, 50, 1)
    assert (c.sum(1) == 17).all() and np.array_equal(c, stats.boot_counts(17, 50, 1))


def test_multiple_testing_known_values():
    p = np.array([0.01, 0.04, 0.03, 0.005])
    assert stats.bh(p) == pytest.approx([0.02, 0.04, 0.04, 0.02])
    assert stats.bonferroni(p) == pytest.approx([0.04, 0.16, 0.12, 0.02])
    assert (stats.by(p) >= stats.bh(p)).all() and (stats.by(p) <= 1).all()


def test_deflated_sharpe_decreases_with_trials_and_is_a_probability():
    r = np.random.default_rng(1).normal(0.0006, 0.01, 4000)
    trials = np.array([0.02, 0.01, 0.03, 0.0, 0.015, 0.025, 0.005])
    d7 = stats.deflated_sharpe(r, trials, 7)
    d50 = stats.deflated_sharpe(r, trials, 50)
    assert 0 <= d50["dsr"] <= d7["dsr"] <= 1 and d50["sr0_per_period"] > d7["sr0_per_period"]


def test_run_budget_is_221_and_keys_unique():
    ks = runs.run_keys()
    assert len(ks) == 221 == 1 + 1 + 1 + 6 + 6 + 6 + 100 + 100
    assert len({k["key"] for k in ks}) == 221


@pytest.fixture(scope="module")
def eng(syn_snapshot):
    return Engine(syn_snapshot)


def test_entry_mask_none_keeps_hash_all_true_keeps_hash_all_false_blocks_entries(eng):
    s = config.block_ref()[0]
    h0 = eng.run(s)["manifest"]["output_hash"]
    ctx = eng.context("split+dividend")
    eng.entry_mask = np.ones(ctx.p.C.shape, dtype=bool)
    assert eng.run(s)["manifest"]["output_hash"] == h0
    eng.entry_mask = np.zeros(ctx.p.C.shape, dtype=bool)
    r = eng.run(s)
    eng.entry_mask = None
    assert r["metrics"]["signals"]["accepted_legs"] == 0


def test_manifest_carries_pr04_fields(eng):
    eng.protocol_version, eng.po_approval_ref = a06c.PROTOCOL_VERSION, a06c.PO_APPROVAL_REF
    eng.extra_manifest = {"a06c": {"hypothesis_id": "H1"}}
    m = eng.run(config.block_ref()[0])["manifest"]
    eng.protocol_version, eng.extra_manifest = "pr-0.3", {}
    assert m["protocol_version"] == "pr-0.4" and "7302757853" in m["po_approval_ref"] and m["a06c"]["hypothesis_id"] == "H1"
    assert m["label"].startswith("RESEARCH")


def test_cost_split_is_an_exact_decomposition_on_synthetic_trades():
    from apexres import portfolio as pf
    n = 40
    sh = rng.integers(10, 100, n).astype(float)
    fill = rng.uniform(10, 50, n)
    xpx = fill * rng.uniform(0.8, 1.3, n)
    rsn = rng.choice([1, 2, 3, 5], n)
    epx = fill * (1 + pf.HALF_SPREAD + pf.ENTRY_SLIP)
    slip = np.where(np.isin(rsn, [1, 2]), pf.STOP_SLIP, 0.0)
    px = xpx * (1 - pf.HALF_SPREAD - slip)
    pnl = sh * px * (1 - pf.COMMISSION) - sh * epx * (1 + pf.COMMISSION)
    tr = pd.DataFrame({"shares": sh, "fill": fill, "xpx": xpx, "xnet": px, "epx": epx, "rsn": rsn, "pnl": pnl})
    c = attribution.cost_split(tr)
    assert c["max_abs_residual"] < 1e-8 and c["gross_pnl"] - c["total_costs"] == pytest.approx(c["net_pnl"])


def test_holdout_stays_closed(syn_snapshot):
    with pytest.raises(PermissionError):
        data.load_panel(syn_snapshot, "split+dividend", end=data.DEV_END + pd.Timedelta(days=1), check_hash=False)
    p = data.load_panel(syn_snapshot, "split+dividend", check_hash=False)
    assert p.dates.max() < pd.Timestamp(a06c.HOLDOUT_START)
    inp = partb.Inputs(Engine(syn_snapshot).context("split+dividend"))
    assert inp.mo.end_dates.max() < pd.Timestamp(a06c.HOLDOUT_START)  # no month bar from 2018 exists in any input
    pkg = Path(inspect.getfile(a06c)).parent
    assert not any("open_holdout=True" in f.read_text() for f in pkg.glob("*.py"))


def test_no_production_import_either_direction():
    root = Path(__file__).resolve().parents[2]
    pkg = Path(inspect.getfile(a06c)).parent
    import re
    for f in pkg.glob("*.py"):
        assert not re.search(r"^\s*(from|import)\s+(domain|backend|frontend)\b", f.read_text(), re.M), f
    prod = [p for p in root.rglob("*.py") if "research" not in p.parts and ".venv" not in p.parts and "node_modules" not in p.parts]
    assert not any("apexres" in p.read_text() for p in prod)


def test_forward_outcome_starts_at_next_bar_and_eventstudy_smoke(syn_snapshot):
    ctx = Engine(syn_snapshot).context("split+dividend")
    inp = partb.Inputs(ctx)
    pt = PairTable(ctx.p, ctx.mo, inp.scored, inp.first_dec, inp.last_dec)
    if len(pt.k):
        i = 0
        k, j = pt.k[i], pt.j[i]
        ep, xp, p0 = ctx.mo.end_pos[j] + 1, ctx.mo.end_pos[j + 12], ctx.mo.end_pos[j]
        tr = ctx.p.bench["SP500_TR"][3]
        manual = (ctx.p.C[k, xp] / ctx.p.O[k, ep] - 1) - (tr[xp] / tr[p0] - 1)
        assert pt.exc[i] == pytest.approx(manual) or np.isnan(manual)
        assert pt.date.max() <= pd.Timestamp("2016-12-31")  # window must end <= 2017-12
    res = partb.run_event_study(inp, n_boot=30, n_draws=5)
    for h, e in res["hypotheses"].items():
        assert e["verdict"]["label"] in ("insufficient sample", "not supported", "weak evidence", "evidence consistent with H")


def test_csv_survivorship_notice_is_idempotent_and_readable(tmp_path):
    from apexres.a06c import report
    f = tmp_path / "t.csv"
    f.write_text("a,b\n1,2\n")
    report.stamp_csvs(tmp_path)
    report.stamp_csvs(tmp_path)
    assert f.read_text().count("survivorship-biased") == 1
    df = report.read_results_csv(f)
    assert list(df.columns) == ["a", "b"] and len(df) == 1
    assert list(pd.read_csv(f, skiprows=1).columns) == ["a", "b"]
