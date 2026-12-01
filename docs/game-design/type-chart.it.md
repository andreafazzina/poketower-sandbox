# Tabella dei tipi

> Versione italiana di [type-chart.md](type-chart.md), solo per consultazione: in caso di differenze vale la versione inglese.
> Parte del game design di PokéTower. Panoramica: [../game-rules.it.md](../game-rules.it.md).
> Vedi anche: [roster.it.md](roster.it.md) · [bosses.it.md](bosses.it.md) · [economy.it.md](economy.it.md) · [stats.it.md](stats.it.md) · [moves.it.md](moves.it.md)

PokéTower usa i **15 tipi della prima generazione** con la tabella di efficacia **moderna**.
Il motore legge gli stessi valori da `data/type_chart.json`. I nomi dei tipi restano in inglese, come nel codice.

## Regole

- Tipi: Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying, Psychic, Bug, Rock, Ghost, Dragon.
- Steel, Dark e Fairy non esistono: i loro confronti vengono semplicemente tolti dalla tabella moderna.
- Ogni specie mantiene i suoi tipi reali, singoli o doppi.
- **Doppi tipi:** i moltiplicatori contro ciascun tipo del difensore si moltiplicano tra loro.
  - Electric contro Gyarados (Water/Flying) = 2 × 2 = **×4**
  - Grass contro Gyarados (Water/Flying) = 2 × ½ = **×1**
  - Ground contro Charizard (Fire/Flying) = 2 × 0 = **×0**
- Valori possibili: ×0, ×¼, ×½, ×1, ×2, ×4.
- **STAB:** una mossa dello stesso tipo dell'attaccante (uno dei suoi tipi) fa ×1,5.

## Differenze rispetto ai giochi originali della prima generazione

La tabella moderna corregge gli errori della prima generazione:

| Confronto | Prima generazione | PokéTower |
| --- | --- | --- |
| Ghost → Psychic | ×0 | **×2** |
| Bug → Poison | ×2 | ×½ |
| Poison → Bug | ×2 | ×1 |
| Ice → Fire | ×1 | ×½ |

## Tabella

Righe = tipo che attacca, colonne = tipo che difende. **2** = superefficace, ½ = poco efficace, **0** = nessun effetto, · = ×1.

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

## Riepilogo per tipo

| Tipo | Forte contro (×2) | Poco efficace contro (×½) | Nessun effetto (×0) | Subisce ×2 da | Resiste a | Immune a |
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

## Note sul roster

- Ground è l'unico tipo immune a Electric; Flying e Ghost aggiungono le immunità a Ground e a Normal/Fighting.
- Nello store non c'è nessun Pokémon Dragon: solo il boss Dragonite è debole a Ice e Dragon.
- Tutti i boss del piano 40 sono Flying, quindi a fine run vengono premiate le squadre Electric, Ice e Rock.
