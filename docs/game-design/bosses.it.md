# Boss

> Versione italiana di [bosses.md](bosses.md), solo per consultazione: in caso di differenze vale la versione inglese.
> Parte del game design di PokéTower. Panoramica: [../game-rules.it.md](../game-rules.it.md).
> Vedi anche: [roster.it.md](roster.it.md) · [economy.it.md](economy.it.md) · [type-chart.it.md](type-chart.it.md) · [stats.it.md](stats.it.md) · [moves.it.md](moves.it.md)

Ogni 10 piani c'è un boss. Pool di boss ampi rendono ogni run diversa e permettono di tenere lo store piccolo:
41 Pokémon sono boss, e in ogni run ne compaiono 5.

## Battaglie contro i boss

- Un boss occupa tutti e 6 gli slot nemici e ha una riserva di HP elevata.
- In battaglia le sue statistiche sono **fissate a mano e scalate in base al piano**, non prese da PokéAPI.
- A inizio run si estrae un boss per piano dal pool di quel piano.
- Il simbolo "/" indica alternative che si escludono: se esce Jolteon, non possono uscire Vaporeon e Flareon.
- La forza dei pool cresce dal piano 10 al piano 50.

## Pool per piano

### Piano 10 — 1 su 10

| Boss | Tipi |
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

### Piano 20 — 1 su 9

| Boss | Tipi |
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

### Piano 30 — 1 su 6

| Boss | Tipi |
| --- | --- |
| Alakazam | Psychic |
| Victreebel / Vileplume | Grass/Poison |
| Nidoqueen / Nidoking | Poison/Ground |
| Rhydon | Ground/Rock |
| Gyarados | Water/Flying |
| Snorlax | Normal |

### Piano 40 — 1 su 4

| Boss | Tipi |
| --- | --- |
| Articuno | Ice/Flying |
| Zapdos | Electric/Flying |
| Moltres | Fire/Flying |
| Dragonite | Dragon/Flying |

Tutti i boss del piano 40 sono Flying: l'esame finale premia le squadre costruite su Electric, Rock o Ice.

### Piano 50

| Boss | Tipi |
| --- | --- |
| Mewtwo | Psychic |
| Mew (alternativa rara, probabilità **(da tarare)**) | Psychic |

## Ricompensa

Dopo aver battuto un boss:

1. **Il boss entra sempre nella panchina del giocatore**, con le statistiche del suo tier (non con quelle della battaglia).
   Se la panchina è piena, il giocatore libera un Pokémon per fargli posto.
2. In più il giocatore sceglie **1 tra 3**:
   - **+1 vita**: non selezionabile se il giocatore ha già 3 vite;
   - **un effetto di stato per un tipo**, per esempio "i Pokémon Fire ora hanno l'X% di probabilità di bruciare";
   - **un modificatore generico**, per esempio +1 posto in panchina o store scontato.

I modificatori valgono per il resto della run. L'elenco completo è in [../game-rules.it.md](../game-rules.it.md) §5.3.

## Tier di un boss ottenuto

| Piano | Tier all'ottenimento | Perché |
| --- | --- | --- |
| 10 | T3 | La fase 2 (piani 11–20) sblocca il T3 |
| 20 | T3, diventa T4 dopo il boss del piano 30 | Pool più forte, ma la fase 3 ha ancora il T3 come limite |
| 30 | T4 | La fase 4 (piani 31–40) sblocca il T4 |
| 40 | T5 | Ricompensa per l'ultima fase |
| 50 | Non ottenibile | Mewtwo e Mew sono solo boss finali |

Nessun boss supera mai il tier massimo della fase in cui viene ottenuto.
