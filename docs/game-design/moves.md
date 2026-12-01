# Moves

> Part of the PokéTower game design. Overview: [../game-rules.md](../game-rules.md).
> Related: [roster.md](roster.md) · [bosses.md](bosses.md) · [economy.md](economy.md) · [type-chart.md](type-chart.md) · [stats.md](stats.md)

Every Pokémon has **exactly one move**, and **no two Pokémon share a move**: 96 moves for 55 store forms and 41 bosses.
The engine reads them from `data/moves.json`.

## Rules

- A move gives a **name, a type and a category**. Its **power depends on the user's tier**, not on the move.
- **Category** follows the species: **physical** (Attack vs Defense) if Attack is higher than Sp. Atk, otherwise **special** (Sp. Atk vs Sp. Def). Ties are special.
- **Type:** every move has one of the user's types, so every move gets STAB (×1.5).
- **Evolution:** the user moves up a tier, so the move gets stronger automatically. A ★★ form uses the power of the next tier.
- Moves have **no status effects** of their own: status effects come from run modifiers ([bosses.md](bosses.md)).
- Moves that have special mechanics in the original games (Night Shade, Low Kick, Magnitude, Electro Ball, Future Sight…) are names only here.
- **Bosses in battle** use a power set by hand together with their stats.

## Power by tier **(tune)**

| Tier | T1 | T2 | T3 | T4 | T5 |
| --- | --- | --- | --- | --- | --- |
| Power | 40 | 60 | 80 | 100 | 120 |

Same tier, same power: the difference between two Pokémon comes from their stat profile, their Speed and the type matchup
([stats.md](stats.md), [type-chart.md](type-chart.md)).

## Store

### 3-stage lines

| Pokémon | Tier | Move | Type | Category |
| --- | --- | --- | --- | --- |
| Bulbasaur | T1 | Mega Drain | Grass | Special |
| Ivysaur | T2 | Magical Leaf | Grass | Special |
| Venusaur | T4 | Solar Beam | Grass | Special |
| Charmander | T1 | Ember | Fire | Special |
| Charmeleon | T2 | Incinerate | Fire | Special |
| Charizard | T4 | Fire Blast | Fire | Special |
| Squirtle | T1 | Water Gun | Water | Special |
| Wartortle | T2 | Water Pulse | Water | Special |
| Blastoise | T4 | Hydro Pump | Water | Special |
| Caterpie | T1 | Bug Bite | Bug | Physical |
| Metapod | T2 | Struggle Bug | Bug | Special |
| Butterfree | T3 | Bug Buzz | Bug | Special |
| Pidgey | T1 | Peck | Flying | Physical |
| Pidgeotto | T2 | Wing Attack | Flying | Physical |
| Pidgeot | T3 | Brave Bird | Flying | Physical |
| Geodude | T1 | Rock Throw | Rock | Physical |
| Graveler | T2 | Rock Tomb | Rock | Physical |
| Golem | T4 | Earthquake | Ground | Physical |
| Gastly | T1 | Night Shade | Ghost | Special |
| Haunter | T2 | Hex | Ghost | Special |
| Gengar | T4 | Shadow Ball | Ghost | Special |
| Machop | T1 | Karate Chop | Fighting | Physical |
| Machoke | T2 | Submission | Fighting | Physical |
| Machamp | T4 | Cross Chop | Fighting | Physical |

### 2-stage lines

| Pokémon | Tier | Move | Type | Category |
| --- | --- | --- | --- | --- |
| Rattata | T1 | Quick Attack | Normal | Physical |
| Raticate | T2 | Hyper Fang | Normal | Physical |
| Pikachu | T2 | Spark | Electric | Physical |
| Raichu | T3 | Thunderbolt | Electric | Special |
| Vulpix | T2 | Flame Burst | Fire | Special |
| Ninetales | T3 | Flamethrower | Fire | Special |
| Zubat | T1 | Poison Fang | Poison | Physical |
| Golbat | T2 | Cross Poison | Poison | Physical |
| Sandshrew | T1 | Bulldoze | Ground | Physical |
| Sandslash | T2 | Dig | Ground | Physical |
| Mankey | T1 | Low Kick | Fighting | Physical |
| Primeape | T2 | Close Combat | Fighting | Physical |
| Ponyta | T2 | Flame Charge | Fire | Physical |
| Rapidash | T3 | Blaze Kick | Fire | Physical |
| Seel | T2 | Bubble | Water | Special |
| Dewgong | T3 | Aurora Beam | Ice | Special |
| Voltorb | T2 | Thunder Shock | Electric | Special |
| Electrode | T3 | Discharge | Electric | Special |
| Magnemite | T2 | Charge Beam | Electric | Special |
| Magneton | T3 | Zap Cannon | Electric | Special |
| Exeggcute | T2 | Confusion | Psychic | Special |
| Exeggutor | T3 | Leaf Storm | Grass | Special |
| Staryu | T2 | Bubble Beam | Water | Special |
| Starmie | T3 | Psybeam | Psychic | Special |

### Single-stage Pokémon

| Pokémon | Tier | Move | Type | Category |
| --- | --- | --- | --- | --- |
| Mr. Mime | T3 | Extrasensory | Psychic | Special |
| Scyther | T3 | X-Scissor | Bug | Physical |
| Pinsir | T3 | Lunge | Bug | Physical |
| Lapras | T4 | Surf | Water | Special |
| Aerodactyl | T4 | Stone Edge | Rock | Physical |
| Tangela | T2 | Giga Drain | Grass | Special |
| Jynx | T3 | Ice Beam | Ice | Special |

Pikachu and Caterpie have slightly more Attack than Sp. Atk: they start with a physical move and switch category when they evolve.

## Bosses

| Floor | Boss | Move | Type | Category |
| --- | --- | --- | --- | --- |
| 10 | Beedrill | Twineedle | Bug | Physical |
| 10 | Parasect | Seed Bomb | Grass | Physical |
| 10 | Golduck | Muddy Water | Water | Special |
| 10 | Weezing | Gunk Shot | Poison | Physical |
| 10 | Muk | Poison Jab | Poison | Physical |
| 10 | Hitmonlee | High Jump Kick | Fighting | Physical |
| 10 | Hitmonchan | Sky Uppercut | Fighting | Physical |
| 10 | Onix | Rock Slide | Rock | Physical |
| 10 | Marowak | Bonemerang | Ground | Physical |
| 10 | Dugtrio | Magnitude | Ground | Physical |
| 10 | Persian | Slash | Normal | Physical |
| 10 | Fearow | Drill Peck | Flying | Physical |
| 10 | Kingler | Crabhammer | Water | Physical |
| 20 | Arcanine | Fire Fang | Fire | Physical |
| 20 | Poliwrath | Dynamic Punch | Fighting | Physical |
| 20 | Slowbro | Psyshock | Psychic | Special |
| 20 | Tentacruel | Sludge Bomb | Poison | Special |
| 20 | Cloyster | Icicle Crash | Ice | Physical |
| 20 | Electabuzz | Electro Ball | Electric | Special |
| 20 | Magmar | Lava Plume | Fire | Special |
| 20 | Vaporeon | Scald | Water | Special |
| 20 | Jolteon | Volt Switch | Electric | Special |
| 20 | Flareon | Flare Blitz | Fire | Physical |
| 20 | Kangaskhan | Mega Punch | Normal | Physical |
| 20 | Tauros | Thrash | Normal | Physical |
| 20 | Omastar | Ancient Power | Rock | Special |
| 20 | Kabutops | Razor Shell | Water | Physical |
| 30 | Alakazam | Psychic | Psychic | Special |
| 30 | Victreebel | Leaf Blade | Grass | Physical |
| 30 | Vileplume | Petal Dance | Grass | Special |
| 30 | Nidoqueen | Poison Tail | Poison | Physical |
| 30 | Nidoking | High Horsepower | Ground | Physical |
| 30 | Rhydon | Drill Run | Ground | Physical |
| 30 | Gyarados | Waterfall | Water | Physical |
| 30 | Snorlax | Body Slam | Normal | Physical |
| 40 | Articuno | Blizzard | Ice | Special |
| 40 | Zapdos | Thunder | Electric | Special |
| 40 | Moltres | Heat Wave | Fire | Special |
| 40 | Dragonite | Outrage | Dragon | Physical |
| 50 | Mewtwo | Psystrike | Psychic | Special |
| 50 | Mew | Future Sight | Psychic | Special |
