
import numpy as np
import pandas as pd
import pytest

from apexres import config, daily, integrity
from apexres.data import MixedModeError, panel_from_frames
from apexres.runner import Engine


@pytest.fixture(scope="module")
def eng(syn_snapshot):
    return Engine(syn_snapshot)


def spec(block="REF", **over):
    s = config.BLOCKS[block]()[0]
    s["params"].update(over)
    return s


def test_reference_run_manifest_has_every_protocol_62_field(eng):
    r = eng.run(spec())
    need = {"run_id", "protocol_version", "po_approval_ref", "strategy_profile_version", "block", "parameter_set",
            "data_snapshot_id", "data_snapshot_hash", "data_provider", "provider_version", "adjustment_mode", "as_of",
            "universe_id", "benchmarks", "periods", "cost_model_id", "code_version", "environment", "seed",
            "data_quality", "label", "output_hash"}
    assert need <= set(r["manifest"])
    assert r["manifest"]["label"].startswith("RESEARCH") and r["manifest"]["periods"]["holdout"].startswith("NOT OPENED")


def test_event_blocks_run_and_report_insufficient_sample_not_zero(eng):
    for b in ("P", "B", "F"):
        m = eng.run(spec(b))["metrics"]
        for cell in m["cells"].values():
            if cell["events"] < 30:
                assert cell.get("status") == "insufficient sample" and "primary_median" not in cell


def test_reproducibility_two_runs_same_hash(eng):
    r = integrity.reproducibility(eng, spec("H"))
    assert r["ok"]


def test_no_future_bar_access_truncation_rerun(eng):
    out = integrity.truncation_check(eng, spec(), ["2008-06-30", "2012-03-15", "2015-10-02"])
    assert out["ok"], out


def test_no_same_close_fill(eng):
    r = integrity.same_close_check(eng, spec())
    assert r["ok"] and r["trades"] > 0


def test_sma_null_before_n_valid_bars_on_snapshot(eng):
    p = eng.context("split+dividend").p
    assert integrity.sma_null_check(p, 200)["ok"] and integrity.sma_null_check(p, 20)["ok"]


def test_mixed_mode_run_fails(eng):
    ctx = eng.context("split")
    s = spec(mode="split+dividend")
    ctx.p.assert_mode("split")
    with pytest.raises(MixedModeError):
        ctx.p.assert_mode(s["params"]["mode"])


def test_both_adjustment_modes_run(eng):
    a = eng.run(spec("REF"))
    b = eng.run(spec("D"))
    assert a["manifest"]["adjustment_mode"] == "split+dividend" and b["manifest"]["adjustment_mode"] == "split"


def test_unknown_bar_produces_no_signal():
    d = pd.bdate_range("2018-01-01", periods=300)
    n = len(d)
    c = 10 + np.arange(n) * 0.2
    df = pd.DataFrame({"open": c, "high": c + 0.1, "low": c - 0.1, "close": c, "volume": 2e6, "status": "valid"}, index=d)
    p = panel_from_frames({"A": ("split", df)}, d)
    assert daily.breakout_signal(p)[0, 260] and daily.eligibility(p, 0.5)[0, 260]
    df2 = df.copy()
    df2.iloc[255, df2.columns.get_loc("status")] = "invalid"
    p2 = panel_from_frames({"A": ("split", df2)}, d)
    assert not daily.breakout_signal(p2)[0, 255:276].any()  # bar and the 20-day window after it are unknown
    assert not daily.eligibility(p2, 0.5)[0, 255:300].any()  # SMA200 / ADV windows contain the unknown bar
    assert daily.breakout_signal(p2)[0, 277]


def test_cost_sensitivity_net_not_better_than_gross(eng):
    m = eng.run(spec("K", cost_mult=2.0))["metrics"]["windows"]["dev"]
    if "cagr" in m["net"] and m["gross_cagr_total"]:
        assert m["net"]["cagr"] <= m["gross_cagr_total"]["cagr"] + 1e-12


def test_holdout_not_in_memory(eng):
    p = eng.context("split+dividend").p
    assert p.dates.max() <= pd.Timestamp("2017-12-31")


def test_event_block_output_hash_independent_of_run_order(syn_snapshot):
    """Same config -> same output_hash for P, B, F regardless of order / prior runs in the process."""
    specs = {b: config.BLOCKS[b]() for b in ("P", "B", "F")}
    iso = {b: Engine(syn_snapshot).run(specs[b][1])["manifest"]["output_hash"] for b in specs}
    warm = Engine(syn_snapshot)
    for b in ("F", "P", "B"):          # different order, extra prior runs of the same block
        warm.run(specs[b][0])
    for b in ("B", "F", "P"):
        r = warm.run(specs[b][1])
        assert r["manifest"]["output_hash"] == iso[b]
        assert r["manifest"]["configs_evaluated_in_block_so_far"] == 2  # disclosed, not hashed
    assert "configs_evaluated_in_block" not in warm.run(specs["P"][0])["metrics"]
