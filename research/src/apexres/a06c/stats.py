"""Statistics for Part B (pr-0.4 §3.3-3.4): instrument-clustered bootstrap, BH / BY / Bonferroni,
deflated Sharpe (Bailey & Lopez de Prado), weighted median."""
from __future__ import annotations

import math

import numpy as np


def weighted_median_sorted(v: np.ndarray, w: np.ndarray) -> float:
    """Median of `v` (ascending) with integer multiplicities `w` (same as np.median of the repeated data)."""
    cw = np.cumsum(w)
    tot = cw[-1] if len(cw) else 0
    if tot <= 0:
        return float("nan")
    lo = v[min(np.searchsorted(cw, tot / 2.0, side="left"), len(v) - 1)]
    hi = v[min(np.searchsorted(cw, tot / 2.0, side="right"), len(v) - 1)]
    return float(0.5 * (lo + hi))


def boot_counts(n_inst: int, n_boot: int, seed: int) -> np.ndarray:
    """(n_boot, n_inst) multiplicities of a with-replacement resample of instruments."""
    rng = np.random.default_rng(np.random.SeedSequence([seed, 7]))
    pick = rng.integers(0, n_inst, size=(n_boot, n_inst))
    out = np.zeros((n_boot, n_inst), dtype=np.int32)
    for b in range(n_boot):
        out[b] = np.bincount(pick[b], minlength=n_inst)
    return out


def bh(p: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    m = len(p)
    o = np.argsort(p)
    adj = np.empty(m)
    run = 1.0
    for rank in range(m, 0, -1):
        i = o[rank - 1]
        run = min(run, p[i] * m / rank)
        adj[i] = run
    return adj


def by(p: np.ndarray) -> np.ndarray:
    """Benjamini-Yekutieli adjusted p-values (arbitrary dependence)."""
    m = len(p)
    c = sum(1.0 / i for i in range(1, m + 1))
    return np.minimum(1.0, bh(p) * c)


def bonferroni(p: np.ndarray) -> np.ndarray:
    return np.minimum(1.0, np.asarray(p, float) * len(p))


def _phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def _phi_inv(p):
    from statistics import NormalDist
    return NormalDist().inv_cdf(p)


def deflated_sharpe(returns: np.ndarray, trial_sharpes: np.ndarray, n_trials: int) -> dict:
    """Deflated Sharpe ratio (Bailey, Lopez de Prado 2014). `returns` are per-period (daily) returns of the
    selected strategy; `trial_sharpes` the per-period Sharpe ratios of the N trials (dispersion estimate).
    Returns SR (per period), SR0 (expected max of N trials under H0), DSR (probability)."""
    r = np.asarray(returns, float)
    r = r[np.isfinite(r)]
    T = len(r)
    sr = float(r.mean() / r.std(ddof=1))
    z = (r - r.mean()) / r.std(ddof=1)
    skew = float((z ** 3).mean())
    kurt = float((z ** 4).mean())
    g = 0.5772156649015329
    sd = float(np.std(trial_sharpes, ddof=1))
    sr0 = sd * ((1 - g) * _phi_inv(1 - 1.0 / n_trials) + g * _phi_inv(1 - 1.0 / (n_trials * math.e)))
    den = math.sqrt(max(1e-12, 1 - skew * sr + (kurt - 1) / 4.0 * sr ** 2))
    dsr = _phi((sr - sr0) * math.sqrt(T - 1) / den)
    return {"sr_per_period": sr, "sr_annualised": sr * math.sqrt(252), "sr0_per_period": sr0, "sr0_annualised": sr0 * math.sqrt(252),
            "dsr": dsr, "n_obs": T, "skew": skew, "kurtosis": kurt, "n_trials": n_trials,
            "trial_sharpe_sd_per_period": sd}
