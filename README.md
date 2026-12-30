# Steal an Egg Mutations & Multipliers Open Dataset (`CC-BY-4.0`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25685715.svg)](https://doi.org/10.5281/zenodo.25685715)

An open, structured, patch-dated reference dataset (`v1.2.0`, verified **December 30, 2026**) covering all **24 tracked Roblox *Steal An Egg* mutation multipliers** (including Christmas **`Jolly 4.0x`**, free Ad-Watch **`Copper 2.5x`**, permanent Alien Biome **`Dark Matter 2.5x`**, and dual-reported **`Enchanted 2.75x–2.85x`**), Frozen Mammoth Snowflake historical exchange rates (`1:1`, `2:1`, `4:1` — Tundra/Dragon Forge ended Dec 26–27, 2026), multi-mutation stacking & piecewise `125×` soft-cap `kg` weight formulas, and technical metadata for 6 standalone HTML5 browser editions.

- **Interactive Calculator Suite:** [Income & 24-Mutation Calculator](https://playstealanegg.com/calculator) · [Speed & Treadmill](https://playstealanegg.com/calculator/speed) · [Dragon Forge Archive ROI](https://playstealanegg.com/calculator/dragon-forge) · [Fuse Machine Break-Even](https://playstealanegg.com/calculator/fuse)
- **Full Mutation Index & Patch Changelog:** [Pets & 24 Mutations Guide](https://playstealanegg.com/pets) · [Patch Changelog & Claim-Level Sources](https://playstealanegg.com/changelog)
- **Free 3D Browser Hub (No Roblox Install):** [Play Steal an Egg Online](https://playstealanegg.com/)

---

## What Changed in `v1.2.0` (2026-12-30)

- Expanded from 23 → **24 tracked mutations** by adding free daily Ad-Watch **`Copper (2.5x)`** (purple Gift icon at top-center, ~30% application chance) and updating **`Dark Matter (2.5x)`** with permanent **Alien Biome** details (`1,750 Void Pearls` or rare direct fishing drop).
- Added explicit **`availability_status`** column marking **Aurora (`3.2x`)**, **Frostbite (`3.0x`)**, and **Arctic (`2.8x`)** as **`Event Ended (Dec 26-27, 2026)`** following the Tundra & Dragon Forge closure.
- Replaced the single midpoint on **Enchanted** with transparent disputed range disclosure (`2.75x – 2.85x`; CLI supports both `enchanted` `2.75x` and `enchanted-high` `2.85x`).
- Upgraded `scripts/calc_income.py` `calc_weight_mult()` to the exact **piecewise `125×` soft-cap weight curve** (`ratio <= 125 -> ratio**(37/60)`; `ratio > 125 -> ratio**(2/5) * 125**(13/60)` → `125× = 19.64×`, `1,000× = 45.12×`).

---

## Formulas Implemented (`scripts/calc_income.py`)

```text
stacked_mutation_additive = 1 + sum(m - 1 for m in unique_mutations)  # e.g. Golden 2.5x + Rainbow 3.5x = 5.0x

ratio = actual_weight_kg / base_weight_kg
weight_size_factor =
    ratio ** (37 / 60)                        if ratio <= 125   # e.g. 2x -> 1.53x, 125x -> 19.64x
    (ratio ** (2 / 5)) * (125 ** (13 / 60))   if ratio > 125    # e.g. 1,000x -> 45.12x (soft-cap)

effective_cash_per_sec =
    base_cash_per_sec
  * stacked_mutation_factor
  * weight_size_factor
  * (2 if cash_pass_2x else 1)
  * (2 if active_boost_2x else 1)
  * (1 + extra_bonus_pct / 100)
```

---

## All 24 Tracked Mutations (Summary)

| Mutation | Multiplier | Category | Source / Unlock Cost | Status & Evidence |
| --- | ---: | --- | --- | --- |
| **Jolly** | `4.0x` | Christmas Seasonal | Dec 24–26 Christmas Admin Abuse drops & holiday bundles | Limited Seasonal · Community-Reported |
| **Rainbow** | `3.5x` | Core Roll | Natural hatch (~1% est.) or Fuse Machine | Active · Confirmed |
| **Aurora** | `3.2x` | Dragon Forge | Historical: 300 Aurora Fragments (**1,200 ❄️** at 4:1 Mammoth exchange) | **Event Ended (Dec 26–27)** · Community-Reported |
| **Frostbite** | `3.0x` | Dragon Forge | Historical: 400 Frostbite Fragments (**800 ❄️** at 2:1 Mammoth exchange) | **Event Ended (Dec 26–27)** · Community-Reported |
| **Parasite** | `3.0x` | Event | Parasite Eggs / Hungry Frog event | Past / Rotating · Community-Reported |
| **Candycane** | `3.0x` | Seasonal | Christmas World seasonal event | Seasonal · Community-Reported |
| **Wanted** | `2.9x` | Workbench | Gunner's Workbench (200 Scrap) | Event / Rotating · Community-Reported |
| **Maple** | `2.9x` | Seasonal | Turkey Shop (200 Feathers) | Seasonal / Expired · Community-Reported |
| **Arctic** | `2.8x` | Dragon Forge | Historical: 650 Arctic Fragments (**650 ❄️** at 1:1 Mammoth exchange) | **Event Ended (Dec 26–27)** · Community-Reported |
| **Enchanted** | `2.75x–2.85x` | Shrine | Mutation Shrine (sources report 2.75x or 2.85x) | Active · Disputed Community Range |
| **Thunderous** | `2.75x` | Cave Shop | Stormheart Cave (150 Sparks) | Event / Shop · Community-Reported |
| **Spectral** | `2.75x` | Event Shop | Halloween / Ghost Shop (500 Souls) | Seasonal / Expired · Community-Reported |
| **Nitro** | `2.75x` | Event Shop | Race Shop (475 Trophies) | Event / Shop · Community-Reported |
| **Scrambled** | `2.75x` | Lab Shop | Dr. Scramble Lab (475 Samples) | Event / Shop · Community-Reported |
| **Fractured** | `2.75x` | Boss Shop | Rift Boss Shop | Event / Shop · Community-Reported |
| **Copper** | `2.5x` | Ad Watch (Free) | Purple Gift icon daily Ad Watch milestones (~30% apply chance) | **Active (Free)** · Community-Reported |
| **Dark Matter** | `2.5x` | Alien Biome | Permanent Alien Biome (1,750 Void Pearls or fishing drop) | **Active (Permanent)** · Community-Reported |
| **Golden** | `2.5x` | Core Roll | Natural hatch (~4% est.) or Fuse Machine | Active · Confirmed |
| **Spirit Bloom** | `2.5x` | Incubator | Sakura Incubator (rare bloom) | Event / Rotating · Community-Reported |
| **Abducted** | `2.5x` | Event Shop | UFO Event (500 UFO Debris) | Seasonal / Rotating · Community-Reported |
| **Blacklisted** | `2.5x` | Vendor | Slick Rick special vendor | Limited Vendor · Community-Reported |
| **Musical** | `2.5x` | Event | Concert limited event | Limited · Community-Reported (Disputed) |
| **Bloom** | `1.25x` | Incubator | Sakura Incubator (common bloom) | Event / Rotating · Community-Reported |
| **Silver** | `1.2x` | Core Roll | Natural hatch (~6% est.) or Fuse Machine | Active · Confirmed |

---

## Quick CLI Usage

```bash
# Multi-mutation stacking (Copper 2.5x + Rainbow 3.5x additive = 5.0x) + 1,000x ultra-heavy soft-cap weight (45.12x)
python3 scripts/calc_income.py --base 50000000000 --mutation rainbow --mutation copper --actual-kg 8500000 --base-kg 8500
```

## License & Citation

Released under **CC-BY-4.0**. If you use this dataset in a spreadsheet, Discord bot, wiki, or video guide, please link back to this repository or [playstealanegg.com/calculator](https://playstealanegg.com/calculator).

> Independent community dataset. Not affiliated with Roblox Corporation or third-party game studios.
