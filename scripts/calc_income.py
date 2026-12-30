#!/usr/bin/env python3
"""Reference CLI calculator for Steal an Egg pet income, multi-mutation stacking & piecewise kg weight scaling.

Data source: data/mutations.json (CC-BY-4.0, v1.2.0 — 24 tracked mutations incl. Jolly 4.0x & Ad-Watch Copper 2.5x)
Interactive browser suite: https://playstealanegg.com/calculator
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

SOFT_CAP_RATIO = 125.0
SOFT_CAP_CONST = SOFT_CAP_RATIO ** (13.0 / 60.0)


def load_mutations() -> dict[str, dict]:
    data_path = Path(__file__).resolve().parent.parent / "data" / "mutations.json"
    payload = json.loads(data_path.read_text(encoding="utf-8"))
    out = {"none": {"name": "None", "multiplier": 1.0, "source": "Standard hatch"}}
    for row in payload["mutations"]:
        out[row["key"]] = row
    out["enchanted-high"] = {
        "key": "enchanted-high",
        "name": "Enchanted (High Reported)",
        "multiplier": 2.85,
        "source": "Mutation Shrine (upper community-reported value)",
    }
    return out


def calc_stacked_mutations(mults: list[float], mode: str = "additive") -> float:
    clean = [m for m in mults if m > 1.0]
    if not clean:
        return 1.0
    if mode == "multiplicative":
        prod = 1.0
        for m in clean:
            prod *= m
        return prod
    return 1.0 + sum(m - 1.0 for m in clean)


def calc_weight_mult(actual_kg: float, base_kg: float) -> float:
    """Piecewise community weight scaling with 125x soft-cap (matches GrindMath):
    ratio <= 125 -> ratio**(37/60); ratio > 125 -> ratio**(2/5) * 125**(13/60).
    """
    if actual_kg <= 0 or base_kg <= 0:
        return 1.0
    ratio = actual_kg / base_kg
    if ratio > SOFT_CAP_RATIO:
        return (ratio ** (2.0 / 5.0)) * SOFT_CAP_CONST
    return ratio ** (37.0 / 60.0)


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
    p = argparse.ArgumentParser(description="Calculate Steal an Egg pet $/sec, multi-mutation stacking & piecewise weight ROI.")
    p.add_argument("--base", type=float, required=True, help="Base pet income ($/sec)")
    p.add_argument("--mutation", action="append", choices=sorted(muts.keys()), help="Mutation key (repeat for stacking)")
    p.add_argument("--stack-mode", choices=["additive", "multiplicative"], default="additive", help="Multi-mutation stacking formula")
    p.add_argument("--size", type=float, default=1.0, help="Direct weight/size multiplier (default: 1.0)")
    p.add_argument("--actual-kg", type=float, default=0.0, help="Actual pet weight in kg (overrides --size when > 0)")
    p.add_argument("--base-kg", type=float, default=0.0, help="Species base weight in kg")
    p.add_argument("--pass-2x", action="store_true", help="Include permanent 2x Cash Pass")
    p.add_argument("--boost-2x", action="store_true", help="Include active 2x boost")
    p.add_argument("--bonus-pct", type=float, default=0.0, help="Extra rebirth/friend bonus percent")
    p.add_argument("--target-cost", type=float, default=0.0, help="Optional upgrade/egg cost ($)")
    p.add_argument("--cash", type=float, default=0.0, help="Optional current cash ($)")
    args = p.parse_args()

    keys = list(dict.fromkeys(args.mutation or ["rainbow"]))
    selected = [muts[k] for k in keys]
    mut_factor = calc_stacked_mutations([m["multiplier"] for m in selected], args.stack_mode)
    size_factor = calc_weight_mult(args.actual_kg, args.base_kg) if (args.actual_kg > 0 and args.base_kg > 0) else args.size
    rate = calc_income(args.base, mut_factor, size_factor, args.pass_2x, args.boost_2x, args.bonus_pct)

    names = " + ".join(f"{m['name']} ({m['multiplier']}x)" for m in selected)
    print(f"Mutations: {names} -> {mut_factor:.2f}x ({args.stack_mode})")
    print(f"Weight   : {size_factor:.2f}x")
    print(f"Per Sec  : ${rate:,.2f}/s")
    print(f"Per Hour : ${rate * 3600:,.2f}/hr")
    print(f"8h AFK   : ${rate * 3600 * 8:,.2f}")
    if args.target_cost > 0 and rate > 0:
        needed = max(0.0, args.target_cost - max(0.0, args.cash))
        eta_sec = needed / rate
        print(f"ETA      : {eta_sec:.1f}s ({eta_sec / 60:.2f} min) for remaining ${needed:,.2f}")


if __name__ == "__main__":
    main()
