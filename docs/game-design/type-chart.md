# Type chart

> Part of the PokéTower game design. Overview: [../game-rules.md](../game-rules.md).
> Related: [roster.md](roster.md) · [bosses.md](bosses.md) · [economy.md](economy.md) · [stats.md](stats.md) · [moves.md](moves.md)

PokéTower uses the **15 Generation I types** with the **modern** effectiveness chart.
The engine reads the same values from `data/type_chart.json`.

## Rules

- Types: Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying, Psychic, Bug, Rock, Ghost, Dragon.
- Steel, Dark and Fairy do not exist. Their matchups are simply dropped from the modern chart.
- Every species keeps its real types, single or dual.
- **Dual types:** the multipliers against each of the defender's types are multiplied together.
  - Electric vs Gyarados (Water/Flying) = 2 × 2 = **×4**
  - Grass vs Gyarados (Water/Flying) = 2 × ½ = **×1**
  - Ground vs Charizard (Fire/Flying) = 2 × 0 = **×0**
- Possible values: ×0, ×¼, ×½, ×1, ×2, ×4.
- **STAB:** a move whose type matches one of the attacker's types deals ×1.5.

## Differences from the original Generation I games

The modern chart fixes the Gen I bugs:

| Matchup | Gen I | PokéTower |
| --- | --- | --- |
| Ghost → Psychic | ×0 | **×2** |
| Bug → Poison | ×2 | ×½ |
| Poison → Bug | ×2 | ×1 |
| Ice → Fire | ×1 | ×½ |

## Chart

Rows = attacking type, columns = defending type. **2** = super effective, ½ = not very effective, **0** = no effect, · = ×1.

| ATK ↓ / DEF → | NOR | FIR | WAT | ELE | GRA | ICE | FIG | POI | GRO | FLY | PSY | BUG | ROC | GHO | DRA |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Normal** | · | · | · | · | · | · | · | · | · | · | · | · | ½ | **0** | · |
| **Fire** | · | ½ | ½ | · | **2** | **2** | · | · | · | · | · | **2** | ½ | · | ½ |
| **Water** | · | **2** | ½ | · | ½ | · | · | · | **2** | · | · | · | **2** | · | ½ |
| **Electric** | · | · | **2** | ½ | ½ | · | · | · | **0** | **2** | · | · | · | · | ½ |
| **Grass** | · | ½ | **2** | · | ½ | · | · | ½ | **2** | ½ | · | ½ | **2** | · | ½ |
| **Ice** | · | ½ | ½ | · | **2** | ½ | · | · | **2** | **2** | · | · | · | · | **2** |
| **Fighting** | **2** | · | · | · | · | **2** | · | ½ | · | ½ | ½ | ½ | **2** | **0** | · |
| **Poison** | · | · | · | · | **2** | · | · | ½ | ½ | · | · | · | ½ | ½ | · |
| **Ground** | · | **2** | · | **2** | ½ | · | · | **2** | · | **0** | · | ½ | **2** | · | · |
| **Flying** | · | · | · | ½ | **2** | · | **2** | · | · | · | · | **2** | ½ | · | · |
| **Psychic** | · | · | · | · | · | · | **2** | **2** | · | · | ½ | · | · | · | · |
| **Bug** | · | ½ | · | · | **2** | · | ½ | ½ | · | ½ | **2** | · | · | ½ | · |
| **Rock** | · | **2** | · | · | · | **2** | ½ | · | ½ | **2** | · | **2** | · | · | · |
| **Ghost** | **0** | · | · | · | · | · | · | · | · | · | **2** | · | · | **2** | · |
| **Dragon** | · | · | · | · | · | · | · | · | · | · | · | · | · | · | **2** |

## Summary by type

| Type | Strong against (×2) | Weak against (×½) | No effect (×0) | Takes ×2 from | Resists | Immune to |
| --- | --- | --- | --- | --- | --- | --- |
| **Normal** | — | Rock | Ghost | Fighting | — | Ghost |
| **Fire** | Grass, Ice, Bug | Fire, Water, Rock, Dragon | — | Water, Ground, Rock | Fire, Grass, Ice, Bug | — |
| **Water** | Fire, Ground, Rock | Water, Grass, Dragon | — | Electric, Grass | Fire, Water, Ice | — |
| **Electric** | Water, Flying | Electric, Grass, Dragon | Ground | Ground | Electric, Flying | — |
| **Grass** | Water, Ground, Rock | Fire, Grass, Poison, Flying, Bug, Dragon | — | Fire, Ice, Poison, Flying, Bug | Water, Electric, Grass, Ground | — |
| **Ice** | Grass, Ground, Flying, Dragon | Fire, Water, Ice | — | Fire, Fighting, Rock | Ice | — |
| **Fighting** | Normal, Ice, Rock | Poison, Flying, Psychic, Bug | Ghost | Flying, Psychic | Bug, Rock | — |
| **Poison** | Grass | Poison, Ground, Rock, Ghost | — | Ground, Psychic | Grass, Fighting, Poison, Bug | — |
| **Ground** | Fire, Electric, Poison, Rock | Grass, Bug | Flying | Water, Grass, Ice | Poison, Rock | Electric |
| **Flying** | Grass, Fighting, Bug | Electric, Rock | — | Electric, Ice, Rock | Grass, Fighting, Bug | Ground |
| **Psychic** | Fighting, Poison | Psychic | — | Bug, Ghost | Fighting, Psychic | — |
| **Bug** | Grass, Psychic | Fire, Fighting, Poison, Flying, Ghost | — | Fire, Flying, Rock | Grass, Fighting, Ground | — |
| **Rock** | Fire, Ice, Flying, Bug | Fighting, Ground | — | Water, Grass, Fighting, Ground | Normal, Fire, Poison, Flying | — |
| **Ghost** | Psychic, Ghost | — | Normal | Ghost | Poison, Bug | Normal, Fighting |
| **Dragon** | Dragon | — | — | Ice, Dragon | Fire, Water, Electric, Grass | — |

## Notes for the roster

- Ground is the only type immune to Electric; Flying and Ghost add immunities to Ground and to Normal/Fighting.
- Dragon has no Dragon-type store Pokémon: only the Dragonite boss is weak to Ice and Dragon.
- All floor-40 bosses are Flying, so Electric, Ice and Rock teams are rewarded at the end of the run.
