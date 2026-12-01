"""Candidate-level frame (pr-0.5 §2 S1-S4) from the portfolio replay: every entry candidate with its status
(accepted / skipped for cash / skipped by caps), signal-bar keys, and the counterfactual outcome of the candidate
trade (stop and exit rules unchanged). Counterfactual columns are NOT realised results."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .. import portfolio as pf
from .keys import SignalKeys

STATUS = {1: "accepted", 2: "skipped_cash", 3: "skipped_caps", 4: "skipped_other", 5: "skipped_daily_cap"}


def net_r(fill, st0, xpx, rsn, cm: float) -> np.ndarray:
    """Net R of the candidate trade at cost multiplier cm, per share: exactly the replay's cost arithmetic."""
    epc = fill * (1.0 + cm * (pf.HALF_SPREAD + pf.ENTRY_SLIP))
    slip = np.where(np.isin(rsn, [1, 2]), pf.STOP_SLIP, 0.0)
    px = xpx * (1.0 - cm * (pf.HALF_SPREAD + slip))
    with np.errstate(invalid="ignore", divide="ignore"):
        return (px * (1.0 - cm * pf.COMMISSION) - epc * (1.0 + cm * pf.COMMISSION)) / (epc - st0)


def build(ctx, cand: pd.DataFrame, replay_net: tuple, sk: SignalKeys, cm: float = 1.0) -> pd.DataFrame:
    df = cand.copy()
    df["status_name"] = df["status"].map(STATUS)
    df["fill_date"] = ctx.p.dates[df["ep"].to_numpy()]
    df["year"] = df["fill_date"].dt.year
    df["stop_pct_trigger"] = sk.stop_pct(df["tk"], df["sb"])
    df["C1"] = sk.char("C1", df["tk"], df["sb"])
    df["C5"] = sk.char("C5", df["tk"], df["sb"])
    with np.errstate(invalid="ignore", divide="ignore"):
        df["r_pre_cost"] = (df["xpx"] - df["fill"]) / (df["fill"] - df["st0"])
    df["r_net"] = net_r(df["fill"].to_numpy(), df["st0"].to_numpy(), df["xpx"].to_numpy(), df["rsn"].to_numpy(), cm)
    df["censored"] = df["rsn"] == 5
    inv, nopen = replay_net[2], replay_net[3]
    prev = np.maximum(df["ep"].to_numpy() - 1, 0)
    df["open_positions_prev_close"] = nopen[prev]
    df["capital_invested_prev_close"] = inv[prev]
    return df
