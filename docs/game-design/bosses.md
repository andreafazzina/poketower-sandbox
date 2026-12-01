# Bosses

> Part of the PokéTower game design. Overview: [../game-rules.md](../game-rules.md).
> Related: [roster.md](roster.md) · [economy.md](economy.md) · [type-chart.md](type-chart.md) · [stats.md](stats.md) · [moves.md](moves.md)

A boss waits every 10 floors. Large boss pools make every run different while the store stays small:
41 Pokémon are bosses, 5 of them appear in each run.

## Boss battles

- A boss occupies all 6 enemy slots and has a large HP pool.
- In battle its stats are **set by hand and scaled by floor**, not taken from PokéAPI.
- One boss per floor is drawn from that floor's pool at the start of the run.
- "/" marks alternatives that exclude each other: if Jolteon appears, Vaporeon and Flareon cannot.
- Pools grow in strength from floor 10 to floor 50.

## Pools by floor

### Floor 10 — 1 of 10

| Boss | Types |
| --- | --- |
| Beedrill | Bug/Poison |
| Parasect | Bug/Grass |
| Golduck | Water |
| Weezing / Muk | Poison |
| Hitmonlee / Hitmonchan | Fighting |
| Onix | Rock/Ground |
| Marowak / Dugtrio | Ground |
| Persian | Normal |
| Fearow | Normal/Flying |
| Kingler | Water |

### Floor 20 — 1 of 9

| Boss | Types |
| --- | --- |
| Arcanine | Fire |
| Poliwrath | Water/Fighting |
| Slowbro | Water/Psychic |
| Tentacruel | Water/Poison |
| Cloyster | Water/Ice |
| Electabuzz / Magmar | Electric / Fire |
| Vaporeon / Jolteon / Flareon | Water / Electric / Fire |
| Kangaskhan / Tauros | Normal |
| Omastar / Kabutops | Rock/Water |

### Floor 30 — 1 of 6

| Boss | Types |
| --- | --- |
| Alakazam | Psychic |
| Victreebel / Vileplume | Grass/Poison |
| Nidoqueen / Nidoking | Poison/Ground |
| Rhydon | Ground/Rock |
| Gyarados | Water/Flying |
| Snorlax | Normal |

### Floor 40 — 1 of 4

| Boss | Types |
| --- | --- |
| Articuno | Ice/Flying |
| Zapdos | Electric/Flying |
| Moltres | Fire/Flying |
| Dragonite | Dragon/Flying |

All floor-40 bosses are Flying: the final exam rewards teams built around Electric, Rock or Ice.

### Floor 50

| Boss | Types |
| --- | --- |
| Mewtwo | Psychic |
| Mew (rare alternative, probability **(tune)**) | Psychic |

## Reward

After beating a boss:

1. **The boss always joins the player's bench**, with the stats of its tier (not its battle stats).
   If the bench is full, the player releases one Pokémon to make room.
2. The player also picks **1 of 3**:
   - **+1 life** — not selectable when the player already has 3 lives;
   - **a status effect for one type**, e.g. "Fire Pokémon now have an X% chance to burn";
   - **a generic modifier**, e.g. +1 bench slot, cheaper store.

Modifiers last for the rest of the run. Full list in [../game-rules.md](../game-rules.md) §5.3.

## Tier of an obtained boss

| Floor | Tier when obtained | Why |
| --- | --- | --- |
| 10 | T3 | Phase 2 (floors 11–20) unlocks T3 |
| 20 | T3, becomes T4 after the floor-30 boss | Stronger pool, but phase 3 is still capped at T3 |
| 30 | T4 | Phase 4 (floors 31–40) unlocks T4 |
| 40 | T5 | Reward for the last phase |
| 50 | Cannot be obtained | Mewtwo and Mew are final bosses only |

No boss ever exceeds the maximum tier of the phase in which it is obtained.
