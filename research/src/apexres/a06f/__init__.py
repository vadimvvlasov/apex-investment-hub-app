"""THROWAWAY research sandbox for issue #23 (A0.6f), protocol pr-0.5 (extends pr-0.3 / pr-0.4), D-017.

Never import from domain/ or production code; nothing in production imports this. All results are
RESEARCH ONLY: optimistic, survivorship-biased; not product data. No hold-out access: nothing in this
package opens or passes `open_holdout`; the development period ends 2017-12-31."""
from __future__ import annotations

PROTOCOL_VERSION = "pr-0.5"
PO_APPROVAL_REF = "https://github.com/vadimvvlasov/apex-investment-hub-app/issues/23#issuecomment-7304098951"
REFERENCE_HASH = "7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c"
SNAPSHOT_ID = "snap-20261201-aaa4b532"

# reused #9 runs (pr-0.5 §6): key -> (run_no, label, recorded output hash prefix is checked against run_index.csv)
REUSED = {
    "R-ref": (616, "m1/atr7x4"),
    "R-ref-2x": (754, "ref/cost2.0x"),
    "X-1x-H-F1": (619, "m2/sma2"),
    "X-1x-H-F2": (622, "m3/donch2"),
    "X-1x-H-F3": (633, "m4/atr7x4/sma2"),
    "X-1x-H-F4": (645, "m5/atr7x4/donch2"),
}
EXIT_H = {"H-F1": dict(exit_model=2, sma_closes=2), "H-F2": dict(exit_model=3, donch_breaks=2),
          "H-F3": dict(exit_model=4, sma_closes=2), "H-F4": dict(exit_model=5, donch_breaks=2)}
EXIT_RUN_LABEL = {"H-F1": "m2/sma2", "H-F2": "m3/donch2", "H-F3": "m4/atr7x4/sma2", "H-F4": "m5/atr7x4/donch2"}
ORDER_H = {"H-F5": "stop_pct", "H-F6": "C1", "H-F7": "C5"}
HYPS = list(EXIT_H) + list(ORDER_H)

N_BOOT = 2000
N_DRAWS = 100
Q_FDR = 0.10
SEED_BOOT = 20261201        # bootstrap seed (same as A0.6c; recorded in every manifest)
SEED_ORDER = 20261204       # random-order control seed base (recorded in every manifest)
SAMPLE_SEED = 20261205      # integrity sample seed
MIN_N = 30
CAP_FULL = 125
CAP_REDUCED = 16
N_PRIMARY_TESTS = 14
N_HYPOTHESES = 7
HOLDOUT_START = "2018-01-01"
DAILY_WINDOWS = [("2008-01-01", "2009-12-31"), ("2010-01-01", "2011-12-31"), ("2012-01-01", "2013-12-31"),
                 ("2014-01-01", "2015-12-31"), ("2016-01-01", "2017-12-31")]
