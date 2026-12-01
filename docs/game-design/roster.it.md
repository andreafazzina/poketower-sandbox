# Roster

> Versione italiana di [roster.md](roster.md), solo per consultazione: in caso di differenze vale la versione inglese.
> Parte del game design di PokéTower. Panoramica: [../game-rules.it.md](../game-rules.it.md).
> Vedi anche: [bosses.it.md](bosses.it.md) · [economy.it.md](economy.it.md) · [type-chart.it.md](type-chart.it.md) · [stats.it.md](stats.it.md) · [moves.it.md](moves.it.md)

La versione per l'esame usa **96 dei 151 Pokémon della prima generazione**: 55 forme nello store e 41 boss.
Tutti i 151 si potranno aggiungere dopo l'esame; servono solo nuovi file di dati.

## Regole

- Ogni specie mantiene i suoi **tipi reali**, singoli o doppi ([type-chart.it.md](type-chart.it.md)).
- Steel e Fairy non esistono nel gioco: Magnemite e Magneton sono Electric, Mr. Mime è Psychic.
- Ogni evoluzione sale di **almeno un tier**: un Pokémon non evolve mai nello stesso tier.
- Linee a 2 stadi: la base sta esattamente un tier sotto la finale.
- Linee a 3 stadi: T1 → T2 → T3 o T4, secondo la forza della finale.
- Singoli: il tier con il totale di statistiche più vicino al loro ([stats.it.md](stats.it.md)).
- Nessuno sprite o asset ufficiale nel repository; i nomi delle specie sono in inglese.

## Tier in sintesi

| Tier | Forme | Store |
| --- | --- | --- |
| T1 | 12 | Bulbasaur, Charmander, Squirtle, Caterpie, Pidgey, Geodude, Gastly, Machop, Rattata, Zubat, Sandshrew, Mankey |
| T2 | 21 | Ivysaur, Charmeleon, Wartortle, Metapod, Pidgeotto, Graveler, Haunter, Machoke, Raticate, Golbat, Sandslash, Primeape, Pikachu, Vulpix, Ponyta, Seel, Voltorb, Magnemite, Exeggcute, Staryu, Tangela |
| T3 | 14 | Raichu, Ninetales, Rapidash, Dewgong, Electrode, Magneton, Exeggutor, Starmie, Butterfree, Pidgeot, Mr. Mime, Jynx, Scyther, Pinsir |
| T4 | 8 | Venusaur, Charizard, Blastoise, Golem, Gengar, Machamp, Aerodactyl, Lapras |
| T5 | — | Solo forme ★★ (e boss del piano 40, vedi [bosses.it.md](bosses.it.md)) |

## Linee evolutive

### Linee a 3 stadi (8)

| Linea | Tipi | Tier |
| --- | --- | --- |
| Bulbasaur → Ivysaur → Venusaur | Grass/Poison | T1 → T2 → T4 |
| Charmander → Charmeleon → Charizard | Fire (Charizard Fire/Flying) | T1 → T2 → T4 |
| Squirtle → Wartortle → Blastoise | Water | T1 → T2 → T4 |
| Caterpie → Metapod → Butterfree | Bug (Butterfree Bug/Flying) | T1 → T2 → T3 |
| Pidgey → Pidgeotto → Pidgeot | Normal/Flying | T1 → T2 → T3 |
| Geodude → Graveler → Golem | Rock/Ground | T1 → T2 → T4 |
| Gastly → Haunter → Gengar | Ghost/Poison | T1 → T2 → T4 |
| Machop → Machoke → Machamp | Fighting | T1 → T2 → T4 |

### Linee a 2 stadi (12)

| Linea | Tipi | Tier |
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

### Pokémon senza evoluzione (7)

| Pokémon | Tipi | Tier |
| --- | --- | --- |
| Tangela | Grass | T2 |
| Mr. Mime | Psychic | T3 |
| Jynx | Ice/Psychic | T3 |
| Scyther | Bug/Flying | T3 |
| Pinsir | Bug | T3 |
| Aerodactyl | Rock/Flying | T4 |
| Lapras | Water/Ice | T4 |

## Bilanciamento dei tipi nello store

Conteggio per forma: i doppi tipi contano per entrambi i tipi (55 forme, 79 presenze di tipo).

| Tipo | Forme | Tipo | Forme |
| --- | --- | --- | --- |
| Flying | 9 | Normal | 5 |
| Water | 8 | Ground | 5 |
| Poison | 8 | Fighting | 5 |
| Fire | 7 | Psychic | 5 |
| Grass | 6 | Rock | 4 |
| Electric | 6 | Ghost | 3 |
| Bug | 5 | Ice | 3 |

Dragon c'è solo come boss (Dragonite). Ghost e Ice sono bassi perché la prima generazione ha poche linee di quei tipi.

## Esclusi dal gioco (55)

**Pre-evoluzioni dei boss (34):** Weedle, Kakuna, Paras, Psyduck, Koffing, Grimer, Cubone, Diglett, Meowth, Spearow, Krabby, Growlithe, Poliwag, Poliwhirl, Slowpoke, Tentacool, Shellder, Eevee, Omanyte, Kabuto, Abra, Kadabra, Bellsprout, Weepinbell, Oddish, Gloom, Nidoran♀, Nidorina, Nidoran♂, Nidorino, Rhyhorn, Magikarp, Dratini, Dragonair.

**Linee e singoli assenti (21):** Ekans, Arbok, Clefairy, Clefable, Jigglypuff, Wigglytuff, Venonat, Venomoth, Drowzee, Hypno, Farfetch'd, Doduo, Dodrio, Lickitung, Horsea, Seadra, Goldeen, Seaking, Chansey, Ditto, Porygon.
