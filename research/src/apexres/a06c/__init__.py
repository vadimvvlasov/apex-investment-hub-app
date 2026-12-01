"""THROWAWAY research sandbox for issue #20 (A0.6c), protocol pr-0.4 (extends pr-0.3), D-017.

Never import from domain/ or production code; nothing in production imports this. All results are
RESEARCH ONLY: optimistic, survivorship-biased; not product data. No hold-out access: nothing in this
package opens or passes `open_holdout`; the development period ends 2017-12-31."""
from __future__ import annotations

PROTOCOL_VERSION = "pr-0.4"
PO_APPROVAL_REF = "https://github.com/vadimvvlasov/apex-investment-hub-app/issues/20#issuecomment-7302757853"
REFERENCE_HASH = "7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c"
SNAPSHOT_ID = "snap-20261201-aaa4b532"

W = 36                 # measurement window, months (pr-0.4 §3.1, APEX-PROPOSAL)
MIN_DOWN = 12          # minimum index-down months in W
FWD = 12               # forward window, months
TERCILE = 1 / 3
N_BOOT = 2000          # bootstrap resamples (pr-0.4 §3.4)
N_DRAWS = 100          # random-subset draws (pr-0.4 §5)
Q_FDR = 0.10           # BH level (PO answer 3)
SEED_BOOT = 20261201   # bootstrap seed (recorded in every manifest)
SEED_CTRL = 20261202   # random-subset control seed base (recorded in every manifest)
CHARS = ("C1", "C2", "C3", "C4", "C5")
HYPOTHESES = {"H1": ("C1",), "H2": ("C2",), "H3": ("C3",), "H4": ("C4",), "H5": ("C5",), "H6": ("C1", "C2")}
HOLDOUT_START = "2018-01-01"
