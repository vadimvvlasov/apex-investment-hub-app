"""CLI: python -m apexres.a06c.cli <run|analyse|integrity|report> (research sandbox, development period only)."""
from __future__ import annotations

import argparse
import sys


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--limit", type=int)
    a = sub.add_parser("analyse")
    a.add_argument("--out", required=True)
    i = sub.add_parser("integrity")
    i.add_argument("--out", required=True)
    rp = sub.add_parser("report")
    rp.add_argument("--out", required=True)
    args = p.parse_args(argv)
    if args.cmd == "run":
        from .runs import Driver
        return Driver().run_all(args.limit)
    if args.cmd == "analyse":
        from .analyse import main as m
        return m(args.out)
    if args.cmd == "integrity":
        from .integrity import main as m
        return m(args.out)
    from .report import main as m
    return m(args.out)


if __name__ == "__main__":
    sys.exit(main())
