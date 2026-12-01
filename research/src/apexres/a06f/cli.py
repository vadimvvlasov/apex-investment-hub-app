"""CLI: python -m apexres.a06f.cli <run --phase P|analyse|integrity|report> (development period only)."""
from __future__ import annotations

import argparse
import sys


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--phase", required=True, choices=["ref", "reused", "exit", "order", "desc"])
    for n in ("analyse", "integrity", "report"):
        sub.add_parser(n).add_argument("--out", required=True)
    args = p.parse_args(argv)
    if args.cmd == "run":
        from .runs import Driver
        return Driver().run_phase(args.phase)
    mod = __import__(f"apexres.a06f.{args.cmd}", fromlist=["main"])
    return mod.main(args.out)


if __name__ == "__main__":
    sys.exit(main())
