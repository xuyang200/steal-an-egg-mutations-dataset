#!/usr/bin/env python3
"""Reference CLI calculator for Steal an Egg pet income & upgrade payback ROI.

Data source: data/mutations.json (CC-BY-4.0)
Interactive browser tool: https://playstealanegg.com/calculator
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_mutations() -> dict[str, dict]:
    data_path = Path(__file__).resolve().parent.parent / "data" / "mutations.json"
    payload = json.loads(data_path.read_text(encoding="utf-8"))
    out = {"none": {"name": "None", "multiplier": 1.0, "source": "Standard hatch"}}
    for row in payload["mutations"]:
        out[row["key"]] = row
    return out


def calc_income(
    base: float,
    mutation_mult: float,
    size: float = 1.0,
    pass_2x: bool = False,
    boost_2x: bool = False,
    bonus_pct: float = 0.0,
) -> float:
    boosts = (2.0 if pass_2x else 1.0) * (2.0 if boost_2x else 1.0) * (1.0 + max(0.0, bonus_pct) / 100.0)
    return max(0.0, base) * mutation_mult * max(0.1, size) * boosts


def main() -> None:
    muts = load_mutations()
    p = argparse.ArgumentParser(description="Calculate Steal an Egg pet $/sec and payback ETA.")
    p.add_argument("--base", type=float, required=True, help="Base pet income ($/sec)")
    p.add_argument("--mutation", choices=sorted(muts.keys()), default="rainbow", help="Mutation key")
    p.add_argument("--size", type=float, default=1.0, help="Weight/size multiplier (default: 1.0)")
    p.add_argument("--pass-2x", action="store_true", help="Include permanent 2x Cash Pass")
    p.add_argument("--boost-2x", action="store_true", help="Include active 2x boost")
    p.add_argument("--bonus-pct", type=float, default=0.0, help="Extra rebirth/friend bonus percent")
    p.add_argument("--target-cost", type=float, default=0.0, help="Optional upgrade/egg cost ($)")
    p.add_argument("--cash", type=float, default=0.0, help="Optional current cash ($)")
    args = p.parse_args()

    mut = muts[args.mutation]
    rate = calc_income(args.base, mut["multiplier"], args.size, args.pass_2x, args.boost_2x, args.bonus_pct)
    print(f"Mutation : {mut['name']} ({mut['multiplier']}x) — {mut['source']}")
    print(f"Per Sec  : ${rate:,.2f}/s")
    print(f"Per Hour : ${rate * 3600:,.2f}/hr")
    print(f"8h AFK   : ${rate * 3600 * 8:,.2f}")
    if args.target_cost > 0 and rate > 0:
        needed = max(0.0, args.target_cost - max(0.0, args.cash))
        eta_sec = needed / rate
        print(f"ETA      : {eta_sec:.1f}s ({eta_sec / 60:.2f} min) for remaining ${needed:,.2f}")


if __name__ == "__main__":
    main()
