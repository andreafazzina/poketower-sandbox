# Stats

> Part of the PokéTower game design. Overview: [../game-rules.md](../game-rules.md).
> Related: [roster.md](roster.md) · [bosses.md](bosses.md) · [economy.md](economy.md) · [type-chart.md](type-chart.md) · [moves.md](moves.md)

Each Pokémon keeps the **proportions** of its real stats, scaled to a **fixed total per tier**.
A Pokémon stronger than its tier is nerfed, a weaker one is buffed, and its profile stays the same:
Raticate stays fast and frail, Golem slow and bulky.

## Stats

HP, Attack, Defense, Sp. Atk, Sp. Def, Speed. Base values come from PokéAPI.

- **Attack / Defense** are used by physical moves, **Sp. Atk / Sp. Def** by special moves.
- A Pokémon's move is physical if its Attack is higher than its Sp. Atk, otherwise special.
- **Speed** sets the attack cadence: the higher the Speed, the shorter the interval between attacks, in ticks.
- **HP** adds to the team's shared HP bar.

## Tier totals **(tune)**

| Tier | Stat total |
| --- | --- |
| T1 | 300 |
| T2 | 400 |
| T3 | 480 |
| T4 | 530 |
| T5 | 580 |

## Normalization

```
stat = round(base_stat / base_total × tier_total × (1 + stat_modifier))
```

- `base_total` = sum of the six base stats from PokéAPI.
- `stat_modifier` = optional per-species percentage in the species JSON (default 0), used for fine balancing.
- The import script applies the formula; the engine reads the final values.

## ★★ forms

A ★★ form keeps the same proportions and is scaled to the total of the **next tier**:
a T3 ★★ uses the T4 total, a T4 ★★ the T5 total.

## Bosses

- **Obtained bosses** are normalized like any species, with the total of their tier ([bosses.md](bosses.md)).
- **Bosses in battle** do not use this table: their stats are set by hand and scaled by floor.

## Effect of the tier total

Original total = sum of base stats in the modern games. Correction = how much the tier total changes it.

| Pokémon | Tier | Original total | Tier total | Correction |
| --- | --- | --- | --- | --- |
| Caterpie | T1 | 195 | 300 | +54% |
| Zubat | T1 | 245 | 300 | +22% |
| Pidgey | T1 | 251 | 300 | +20% |
| Rattata | T1 | 253 | 300 | +19% |
| Geodude | T1 | 300 | 300 | +0% |
| Sandshrew | T1 | 300 | 300 | +0% |
| Machop | T1 | 305 | 300 | -2% |
| Mankey | T1 | 305 | 300 | -2% |
| Charmander | T1 | 309 | 300 | -3% |
| Gastly | T1 | 310 | 300 | -3% |
| Squirtle | T1 | 314 | 300 | -4% |
| Bulbasaur | T1 | 318 | 300 | -6% |
| Metapod | T2 | 205 | 400 | +95% |
| Vulpix | T2 | 299 | 400 | +34% |
| Pikachu | T2 | 320 | 400 | +25% |
| Seel | T2 | 325 | 400 | +23% |
| Magnemite | T2 | 325 | 400 | +23% |
| Exeggcute | T2 | 325 | 400 | +23% |
| Voltorb | T2 | 330 | 400 | +21% |
| Staryu | T2 | 340 | 400 | +18% |
| Pidgeotto | T2 | 349 | 400 | +15% |
| Graveler | T2 | 390 | 400 | +3% |
| Ivysaur | T2 | 405 | 400 | -1% |
| Charmeleon | T2 | 405 | 400 | -1% |
| Wartortle | T2 | 405 | 400 | -1% |
| Haunter | T2 | 405 | 400 | -1% |
| Machoke | T2 | 405 | 400 | -1% |
| Ponyta | T2 | 410 | 400 | -2% |
| Raticate | T2 | 413 | 400 | -3% |
| Tangela | T2 | 435 | 400 | -8% |
| Sandslash | T2 | 450 | 400 | -11% |
| Golbat | T2 | 455 | 400 | -12% |
| Primeape | T2 | 455 | 400 | -12% |
| Butterfree | T3 | 395 | 480 | +22% |
| Jynx | T3 | 455 | 480 | +5% |
| Mr. Mime | T3 | 460 | 480 | +4% |
| Magneton | T3 | 465 | 480 | +3% |
| Dewgong | T3 | 475 | 480 | +1% |
| Pidgeot | T3 | 479 | 480 | +0% |
| Raichu | T3 | 485 | 480 | -1% |
| Electrode | T3 | 490 | 480 | -2% |
| Rapidash | T3 | 500 | 480 | -4% |
| Scyther | T3 | 500 | 480 | -4% |
| Pinsir | T3 | 500 | 480 | -4% |
| Ninetales | T3 | 505 | 480 | -5% |
| Starmie | T3 | 520 | 480 | -8% |
| Exeggutor | T3 | 530 | 480 | -9% |
| Golem | T4 | 495 | 530 | +7% |
| Gengar | T4 | 500 | 530 | +6% |
| Machamp | T4 | 505 | 530 | +5% |
| Aerodactyl | T4 | 515 | 530 | +3% |
| Venusaur | T4 | 525 | 530 | +1% |
| Blastoise | T4 | 530 | 530 | +0% |
| Charizard | T4 | 534 | 530 | -1% |
| Lapras | T4 | 535 | 530 | -1% |

The largest corrections to watch with `stat_modifier` during balancing:

- **Metapod (+95%)** and **Caterpie (+54%)**: the weakest line in the games; a cocoon stays a wall with very low attack.
- **Vulpix (+34%)**: lowering it to T1 would push Ninetales to T2 with −21%, which is worse.

## Per-species table

The table of final stats per species is **generated** from `data/species/*.json`, never written by hand,
so the documentation always matches the data the engine reads.

<!-- BEGIN GENERATED: species stats -->
<!-- END GENERATED -->
