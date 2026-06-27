"""Thin command-line front door to the offline tools, so a skill (or a human) can
compute a figure without writing Python. All output is plain text.

Examples:
  python3 -m investing.tools.cli market-cap --price 150 --shares 1e9
  python3 -m investing.tools.cli owner-earnings --ni 100 --da 30 --maint-capex 20 --wc-change 5
  python3 -m investing.tools.cli dcf --cf 1000 --growth 0.08 --discount 0.10 --years 10
  python3 -m investing.tools.cli reverse-dcf --price 12000 --cf 1000 --discount 0.10 --years 10
  python3 -m investing.tools.cli mos --intrinsic 100 --price 70
  python3 -m investing.tools.cli quality --json '{"roic":"0.2","gross_margin":"0.6"}'
  python3 -m investing.tools.cli benford --file figures.txt   # one number per line
"""

from __future__ import annotations

import argparse
import json
import sys

from . import (
    market_cap,
    enterprise_value,
    owner_earnings,
    dcf_value,
    reverse_dcf_growth,
    margin_of_safety,
    graham_number,
    quality_score,
    benford_anomaly_report,
)


def _pct(d) -> str:
    return f"{float(d) * 100:.2f}%"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="investing.tools.cli", description="Offline financial tools")
    sub = p.add_subparsers(dest="cmd", required=True)

    mc = sub.add_parser("market-cap")
    mc.add_argument("--price", required=True)
    mc.add_argument("--shares", required=True)

    ev = sub.add_parser("ev")
    ev.add_argument("--mcap", required=True)
    ev.add_argument("--debt", default="0")
    ev.add_argument("--cash", default="0")

    oe = sub.add_parser("owner-earnings")
    oe.add_argument("--ni", required=True)
    oe.add_argument("--da", required=True)
    oe.add_argument("--maint-capex", required=True)
    oe.add_argument("--wc-change", default="0")

    dcf = sub.add_parser("dcf")
    dcf.add_argument("--cf", required=True)
    dcf.add_argument("--growth", required=True)
    dcf.add_argument("--discount", required=True)
    dcf.add_argument("--years", type=int, required=True)
    dcf.add_argument("--terminal", default="0.025")

    rdcf = sub.add_parser("reverse-dcf")
    rdcf.add_argument("--price", required=True)
    rdcf.add_argument("--cf", required=True)
    rdcf.add_argument("--discount", required=True)
    rdcf.add_argument("--years", type=int, required=True)
    rdcf.add_argument("--terminal", default="0.025")

    mos = sub.add_parser("mos")
    mos.add_argument("--intrinsic", required=True)
    mos.add_argument("--price", required=True)

    gr = sub.add_parser("graham")
    gr.add_argument("--eps", required=True)
    gr.add_argument("--bvps", required=True)

    q = sub.add_parser("quality")
    q.add_argument("--json", required=True, help="JSON object of metrics")

    bf = sub.add_parser("benford")
    bf.add_argument("--file", help="path to a file with one number per line; omit to read stdin")

    args = p.parse_args(argv)

    if args.cmd == "market-cap":
        # allow scientific notation like 1e9
        print(market_cap(args.price, str(int(float(args.shares)))))
    elif args.cmd == "ev":
        print(enterprise_value(args.mcap, args.debt, args.cash))
    elif args.cmd == "owner-earnings":
        print(owner_earnings(args.ni, args.da, args.maint_capex, args.wc_change))
    elif args.cmd == "dcf":
        print(dcf_value(args.cf, args.growth, args.discount, args.years, args.terminal))
    elif args.cmd == "reverse-dcf":
        g = reverse_dcf_growth(args.price, args.cf, args.discount, args.years, args.terminal)
        print(f"implied annual growth: {_pct(g)}")
    elif args.cmd == "mos":
        print(f"margin of safety: {_pct(margin_of_safety(args.intrinsic, args.price))}")
    elif args.cmd == "graham":
        print(graham_number(args.eps, args.bvps))
    elif args.cmd == "quality":
        res = quality_score(json.loads(args.json))
        print(f"score: {res['score']}  grade: {res['grade']}")
        for k, v in res["breakdown"].items():
            print(f"  {k:18s} {v}")
    elif args.cmd == "benford":
        raw = open(args.file).read() if args.file else sys.stdin.read()
        vals = [float(line) for line in raw.split() if line.strip()]
        res = benford_anomaly_report(vals)
        print(f"n={res['n']}  MAD={res['mad']:.5f}  chi2={res['chi_square']:.2f}")
        print(f"assessment: {res['assessment']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
