from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # research/
DATA = ROOT / "data"  # gitignored
BUILDS = DATA / "builds"
SNAPSHOTS = DATA / "snapshots"
RUNS = ROOT / "runs"  # gitignored
