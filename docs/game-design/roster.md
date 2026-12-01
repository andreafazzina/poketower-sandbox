# Roster

> Part of the PokéTower game design. Overview: [../game-rules.md](../game-rules.md).
> Related: [bosses.md](bosses.md) · [economy.md](economy.md) · [type-chart.md](type-chart.md) · [stats.md](stats.md) · [moves.md](moves.md)

The exam version uses **96 of the 151 Generation I Pokémon**: 55 forms in the store and 41 bosses.
All 151 may be added after the exam; that needs new data files only.

## Rules

- Every species keeps its **real types**, single or dual ([type-chart.md](type-chart.md)).
- Steel and Fairy do not exist in the game: Magnemite and Magneton are Electric, Mr. Mime is Psychic.
- Every evolution moves up **at least one tier**. A Pokémon never evolves into the same tier.
- 2-stage lines: the base is exactly one tier below the final form.
- 3-stage lines: T1 → T2 → T3 or T4, depending on the final form's strength.
- Single-stage Pokémon: the tier whose stat total is closest to their own ([stats.md](stats.md)).
- No official sprites or assets in the repository; species names are in English.

## Tiers at a glance

| Tier | Forms | Store |
| --- | --- | --- |
| T1 | 12 | Bulbasaur, Charmander, Squirtle, Caterpie, Pidgey, Geodude, Gastly, Machop, Rattata, Zubat, Sandshrew, Mankey |
| T2 | 21 | Ivysaur, Charmeleon, Wartortle, Metapod, Pidgeotto, Graveler, Haunter, Machoke, Raticate, Golbat, Sandslash, Primeape, Pikachu, Vulpix, Ponyta, Seel, Voltorb, Magnemite, Exeggcute, Staryu, Tangela |
| T3 | 14 | Raichu, Ninetales, Rapidash, Dewgong, Electrode, Magneton, Exeggutor, Starmie, Butterfree, Pidgeot, Mr. Mime, Jynx, Scyther, Pinsir |
| T4 | 8 | Venusaur, Charizard, Blastoise, Golem, Gengar, Machamp, Aerodactyl, Lapras |
| T5 | — | ★★ forms only (and floor-40 bosses, see [bosses.md](bosses.md)) |

## Evolution lines

### 3-stage lines (8)

| Line | Types | Tiers |
| --- | --- | --- |
| Bulbasaur → Ivysaur → Venusaur | Grass/Poison | T1 → T2 → T4 |
| Charmander → Charmeleon → Charizard | Fire (Charizard Fire/Flying) | T1 → T2 → T4 |
| Squirtle → Wartortle → Blastoise | Water | T1 → T2 → T4 |
| Caterpie → Metapod → Butterfree | Bug (Butterfree Bug/Flying) | T1 → T2 → T3 |
| Pidgey → Pidgeotto → Pidgeot | Normal/Flying | T1 → T2 → T3 |
| Geodude → Graveler → Golem | Rock/Ground | T1 → T2 → T4 |
| Gastly → Haunter → Gengar | Ghost/Poison | T1 → T2 → T4 |
| Machop → Machoke → Machamp | Fighting | T1 → T2 → T4 |

### 2-stage lines (12)

| Line | Types | Tiers |
| --- | --- | --- |
| Rattata → Raticate | Normal | T1 → T2 |
| Zubat → Golbat | Poison/Flying | T1 → T2 |
| Sandshrew → Sandslash | Ground | T1 → T2 |
| Mankey → Primeape | Fighting | T1 → T2 |
| Pikachu → Raichu | Electric | T2 → T3 |
| Vulpix → Ninetales | Fire | T2 → T3 |
| Ponyta → Rapidash | Fire | T2 → T3 |
| Seel → Dewgong | Water (Dewgong Water/Ice) | T2 → T3 |
| Voltorb → Electrode | Electric | T2 → T3 |
| Magnemite → Magneton | Electric | T2 → T3 |
| Exeggcute → Exeggutor | Grass/Psychic | T2 → T3 |
| Staryu → Starmie | Water (Starmie Water/Psychic) | T2 → T3 |

### Single-stage Pokémon (7)

| Pokémon | Types | Tier |
| --- | --- | --- |
| Tangela | Grass | T2 |
| Mr. Mime | Psychic | T3 |
| Jynx | Ice/Psychic | T3 |
| Scyther | Bug/Flying | T3 |
| Pinsir | Bug | T3 |
| Aerodactyl | Rock/Flying | T4 |
| Lapras | Water/Ice | T4 |

## Type balance in the store

Counted per form, dual types count for both types (55 forms, 79 type slots).

| Type | Forms | Type | Forms |
| --- | --- | --- | --- |
| Flying | 9 | Normal | 5 |
| Water | 8 | Ground | 5 |
| Poison | 8 | Fighting | 5 |
| Fire | 7 | Psychic | 5 |
| Grass | 6 | Rock | 4 |
| Electric | 6 | Ghost | 3 |
| Bug | 5 | Ice | 3 |

Dragon is boss-only (Dragonite). Ghost and Ice are low because Generation I has few lines of those types.

## Not in the game (55)

**Pre-evolutions of bosses (34):** Weedle, Kakuna, Paras, Psyduck, Koffing, Grimer, Cubone, Diglett, Meowth, Spearow, Krabby, Growlithe, Poliwag, Poliwhirl, Slowpoke, Tentacool, Shellder, Eevee, Omanyte, Kabuto, Abra, Kadabra, Bellsprout, Weepinbell, Oddish, Gloom, Nidoran♀, Nidorina, Nidoran♂, Nidorino, Rhyhorn, Magikarp, Dratini, Dragonair.

**Absent lines and singles (21):** Ekans, Arbok, Clefairy, Clefable, Jigglypuff, Wigglytuff, Venonat, Venomoth, Drowzee, Hypno, Farfetch'd, Doduo, Dodrio, Lickitung, Horsea, Seadra, Goldeen, Seaking, Chansey, Ditto, Porygon.
