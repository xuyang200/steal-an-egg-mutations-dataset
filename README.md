# Steal an Egg Mutations & Multipliers Open Dataset (`CC-BY-4.0`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25685715.svg)](https://doi.org/10.5281/zenodo.25685715)

An open, structured, patch-dated reference dataset (`v1.1.0`, verified **December 30, 2026**) covering all **23 tracked Roblox *Steal An Egg* mutation multipliers** (including the Dec 25 Christmas **`Jolly 4.0x`** drop), Frozen Mammoth Snowflake exchange rates (`1:1`, `2:1`, `4:1`), multi-mutation stacking & `kg` weight power-curve formulas, and technical metadata for 6 standalone HTML5 browser editions.

- **Interactive Calculator Suite:** [Income & 23-Mutation Calculator](https://playstealanegg.com/calculator) · [Speed & Treadmill](https://playstealanegg.com/calculator/speed) · [Dragon Forge Snowflake ROI](https://playstealanegg.com/calculator/dragon-forge) · [Fuse Machine Break-Even](https://playstealanegg.com/calculator/fuse)
- **Full Mutation Index & Patch Changelog:** [Pets & 23 Mutations Guide](https://playstealanegg.com/pets) · [Patch Changelog & Sources](https://playstealanegg.com/changelog)
- **Free 3D Browser Hub (No Roblox Install):** [Play Steal an Egg Online](https://playstealanegg.com/)

---

## What Changed in `v1.1.0` (2026-12-30)

- Expanded from 22 → **23 tracked mutations** by adding seasonal **`Jolly (4.0x)`** (Dec 24–26 Christmas Admin Abuse drops & holiday bundles).
- Added **`snowflake_equivalent`** column (`Arctic 650 ❄️`, `Frostbite 800 ❄️`, `Aurora 1,200 ❄️` at Frozen Mammoth `1:1 / 2:1 / 4:1` exchange rates) and **`evidence_status`** (`Community-Reported` / `Estimated Midpoint`) labels.
- Corrected `Parasite` event source wording to `Hungry Frog`, updated `browser-editions.json` with the Dec 5 Shop bottom `CODES` box status (`0` active free public codes + `$29.99` Gingerbread Dragon Plush DLC rule), and upgraded `scripts/calc_income.py` with **multi-mutation stacking** (`Additive` / `Multiplicative`) and **actual weight `kg` scaling** `(Actual / Base)^(37/60)`.

---

## Formulas Implemented (`scripts/calc_income.py`)

```text
stacked_mutation_additive = 1 + sum(m - 1 for m in unique_mutations)  # e.g. Golden 2.5x + Rainbow 3.5x = 5.0x
weight_size_factor        = (actual_weight_kg / base_weight_kg) ** (37 / 60)

effective_cash_per_sec =
    base_cash_per_sec
  * stacked_mutation_factor
  * weight_size_factor
  * (2 if cash_pass_2x else 1)
  * (2 if active_boost_2x else 1)
  * (1 + extra_bonus_pct / 100)
```

---

## All 23 Tracked Mutations (Summary)

| Mutation | Multiplier | Category | Source / Unlock Cost | Evidence |
| --- | ---: | --- | --- | --- |
| **Jolly** | `4.0x` | Christmas Seasonal | Dec 24–26 Christmas Admin Abuse drops & holiday bundles | Community-Reported |
| **Rainbow** | `3.5x` | Core Roll | Natural hatch (~1% est.) or Fuse Machine | Community-Reported |
| **Aurora** | `3.2x` | Dragon Forge | 300 Aurora Fragments (**1,200 ❄️** at 4:1 Mammoth exchange) | Community-Reported |
| **Frostbite** | `3.0x` | Dragon Forge | 400 Frostbite Fragments (**800 ❄️** at 2:1 Mammoth exchange) | Community-Reported |
| **Parasite** | `3.0x` | Event | Parasite Eggs / Hungry Frog event | Community-Reported |
| **Candycane** | `3.0x` | Seasonal | Christmas World seasonal event | Community-Reported |
| **Wanted** | `2.9x` | Workbench | Gunner's Workbench (200 Scrap) | Community-Reported |
| **Maple** | `2.9x` | Seasonal | Turkey Shop (200 Feathers) | Community-Reported |
| **Enchanted** | `2.8x` (`2.75x–2.85x`) | Shrine | Mutation Shrine | Estimated Midpoint |
| **Arctic** | `2.8x` | Dragon Forge | 650 Arctic Fragments (**650 ❄️** at 1:1 Mammoth exchange) | Community-Reported |
| **Thunderous** | `2.75x` | Cave Shop | Stormheart Cave (150 Sparks) | Community-Reported |
| **Spectral** | `2.75x` | Event Shop | Halloween / Ghost Shop (500 Souls) | Community-Reported |
| **Nitro** | `2.75x` | Event Shop | Race Shop (475 Trophies) | Community-Reported |
| **Scrambled** | `2.75x` | Lab Shop | Dr. Scramble Lab (475 Samples) | Community-Reported |
| **Fractured** | `2.75x` | Boss Shop | Rift Boss Shop | Community-Reported |
| **Golden** | `2.5x` | Core Roll | Natural hatch (~4% est.) or Fuse Machine | Community-Reported |
| **Spirit Bloom** | `2.5x` | Incubator | Sakura Incubator (rare bloom) | Community-Reported |
| **Dark Matter** | `2.5x` | Space Shop | 1,750 Void Pearls | Community-Reported |
| **Abducted** | `2.5x` | Event Shop | UFO Event (500 UFO Debris) | Community-Reported |
| **Blacklisted** | `2.5x` | Vendor | Slick Rick special vendor | Community-Reported |
| **Musical** | `2.5x` | Event | Concert limited event | Community-Reported (Disputed) |
| **Bloom** | `1.25x` | Incubator | Sakura Incubator (common bloom) | Community-Reported |
| **Silver** | `1.2x` | Core Roll | Natural hatch (~6% est.) or Fuse Machine | Community-Reported |

---

## Quick CLI Usage

```bash
# Multi-mutation stacking (Golden + Rainbow additive = 5.0x) + Gingerbread Dragon 17,000 kg vs 8,500 kg base
python3 scripts/calc_income.py --base 50000000000 --mutation rainbow --mutation golden --actual-kg 17000 --base-kg 8500
```

## License & Citation

Released under **CC-BY-4.0**. If you use this dataset in a spreadsheet, Discord bot, wiki, or video guide, please link back to this repository or [playstealanegg.com/calculator](https://playstealanegg.com/calculator).

> Independent community dataset. Not affiliated with Roblox Corporation or third-party game studios.
