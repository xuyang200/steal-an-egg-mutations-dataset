# Steal an Egg Mutations & Multipliers Open Dataset (`CC-BY-4.0`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25685715.svg)](https://doi.org/10.5281/zenodo.25685715)

An open, structured, zero-fluff reference dataset of all **22 tracked Steal an Egg mutation multipliers**, fragment/event unlock costs, multiplicative income formulas, and HTML5 browser edition metadata (verified December 27, 2026).

- **Interactive Web Calculator:** [Play Steal an Egg Income & Mutation Calculator](https://playstealanegg.com/calculator)
- **Full Mutation & 141-Pet Reference Guide:** [Pets & 22 Mutations Index](https://playstealanegg.com/pets)
- **Free 3D Browser Hub (No Roblox Install):** [Play Steal an Egg Online](https://playstealanegg.com/)

---

## Repository Contents

| File | Format | Description |
| --- | --- | --- |
| `data/mutations.csv` | CSV | Flat table of all 22 verified mutations, multipliers, min/max range, sources, currency costs, and natural hatch odds |
| `data/mutations.json` | JSON | Machine-readable schema with multiplicative income formula and metadata |
| `data/browser-editions.json` | JSON | Technical comparison of 6 HTML5 WebGL browser editions and verified promo-code status (`0` active codes as of Dec 27, 2026) |
| `scripts/calc_income.py` | Python 3 | Zero-dependency reference CLI implementing `Base × Mutation × Size × Boosters` and upgrade ETA |

---

## Multiplicative Income Formula

```text
effective_cash_per_sec =
    base_cash_per_sec
  * mutation_multiplier
  * weight_size_multiplier
  * (2 if cash_pass_2x else 1)
  * (2 if active_boost_2x else 1)
  * (1 + extra_bonus_pct / 100)
```

---

## All 22 Verified Mutations (Summary)

| Mutation | Multiplier | Category | Source / Unlock Requirement |
| --- | ---: | --- | --- |
| **Rainbow** | `3.5x` | Core Roll | Natural hatch (~1% chance) or Fuse Machine |
| **Aurora** | `3.2x` | Dragon Forge | 300 Aurora Fragments |
| **Frostbite** | `3.0x` | Dragon Forge | 400 Frostbite Fragments |
| **Parasite** | `3.0x` | Event | Parasite Eggs / Hungry Monster event |
| **Candycane** | `3.0x` | Seasonal | Christmas World seasonal event |
| **Wanted** | `2.9x` | Workbench | Gunner's Workbench (200 Scrap) |
| **Maple** | `2.9x` | Seasonal | Turkey Shop (200 Feathers) |
| **Enchanted** | `2.8x` (`2.75x–2.85x`) | Shrine | Mutation Shrine |
| **Arctic** | `2.8x` | Dragon Forge | 650 Arctic Fragments |
| **Thunderous** | `2.75x` | Cave Shop | Stormheart Cave (150 Sparks) |
| **Spectral** | `2.75x` | Event Shop | Halloween / Ghost Shop (500 Souls) |
| **Nitro** | `2.75x` | Event Shop | Race Shop (475 Trophies) |
| **Scrambled** | `2.75x` | Lab Shop | Dr. Scramble Lab (475 Samples) |
| **Fractured** | `2.75x` | Boss Shop | Rift Boss Shop |
| **Golden** | `2.5x` | Core Roll | Natural hatch (~4% chance) or Fuse Machine |
| **Spirit Bloom** | `2.5x` | Incubator | Sakura Incubator (rare bloom) |
| **Dark Matter** | `2.5x` | Space Shop | 1,750 Void Pearls |
| **Abducted** | `2.5x` | Event Shop | UFO Event (500 UFO Debris) |
| **Blacklisted** | `2.5x` | Vendor | Slick Rick special vendor |
| **Musical** | `2.5x` | Event | Concert limited event |
| **Bloom** | `1.25x` | Incubator | Sakura Incubator (common bloom) |
| **Silver** | `1.2x` | Core Roll | Natural hatch (~6% chance) or Fuse Machine |

---

## Quick CLI Usage

```bash
python3 scripts/calc_income.py --base 180 --mutation aurora --size 1.5 --pass-2x --target-cost 500000
```

## License & Citation

Released under **CC-BY-4.0**. If you use this dataset in a spreadsheet, Discord bot, wiki, or video guide, please link back to this repository or [playstealanegg.com/calculator](https://playstealanegg.com/calculator).

> Independent community dataset. Not affiliated with Roblox Corporation or third-party game studios.
