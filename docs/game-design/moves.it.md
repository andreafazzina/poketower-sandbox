# Mosse

> Versione italiana di [moves.md](moves.md), solo per consultazione: in caso di differenze vale la versione inglese.
> Parte del game design di PokéTower. Panoramica: [../game-rules.it.md](../game-rules.it.md).
> Vedi anche: [roster.it.md](roster.it.md) · [bosses.it.md](bosses.it.md) · [economy.it.md](economy.it.md) · [type-chart.it.md](type-chart.it.md) · [stats.it.md](stats.it.md)

Ogni Pokémon ha **una sola mossa**, e **nessuna mossa è condivisa** tra due Pokémon: 96 mosse per le 55 forme dello store e i 41 boss.
Il motore le legge da `data/moves.json`. I nomi delle mosse restano in inglese, come nel codice.

## Regole

- Una mossa fornisce **nome, tipo e categoria**. La **potenza dipende dal tier** di chi la usa, non dalla mossa.
- **Categoria:** segue la specie. È **fisica** (Attack contro Defense) se l'Attack supera lo Sp. Atk, altrimenti è **speciale** (Sp. Atk contro Sp. Def). A parità è speciale.
- **Tipo:** ogni mossa ha uno dei tipi di chi la usa, quindi gode sempre dello STAB (×1,5).
- **Evoluzione:** il Pokémon sale di tier, quindi la mossa diventa più forte da sola. Una forma ★★ usa la potenza del tier successivo.
- Le mosse **non hanno effetti di stato** propri: gli effetti arrivano dai modificatori della run ([bosses.it.md](bosses.it.md)).
- Le mosse che nei giochi originali hanno meccaniche speciali (Night Shade, Low Kick, Magnitude, Electro Ball, Future Sight…) qui sono solo un nome.
- I **boss in battaglia** usano una potenza fissata a mano insieme alle loro statistiche.

## Potenza per tier **(da tarare)**

| Tier | T1 | T2 | T3 | T4 | T5 |
| --- | --- | --- | --- | --- | --- |
| Potenza | 40 | 60 | 80 | 100 | 120 |

Stesso tier, stessa potenza: la differenza tra due Pokémon la fanno il profilo delle statistiche, la Speed e il confronto tra i tipi
([stats.it.md](stats.it.md), [type-chart.it.md](type-chart.it.md)).

## Store

### Linee a 3 stadi

| Pokémon | Tier | Mossa | Tipo | Categoria |
| --- | --- | --- | --- | --- |
| Bulbasaur | T1 | Mega Drain | Grass | Speciale |
| Ivysaur | T2 | Magical Leaf | Grass | Speciale |
| Venusaur | T4 | Solar Beam | Grass | Speciale |
| Charmander | T1 | Ember | Fire | Speciale |
| Charmeleon | T2 | Incinerate | Fire | Speciale |
| Charizard | T4 | Fire Blast | Fire | Speciale |
| Squirtle | T1 | Water Gun | Water | Speciale |
| Wartortle | T2 | Water Pulse | Water | Speciale |
| Blastoise | T4 | Hydro Pump | Water | Speciale |
| Caterpie | T1 | Bug Bite | Bug | Fisica |
| Metapod | T2 | Struggle Bug | Bug | Speciale |
| Butterfree | T3 | Bug Buzz | Bug | Speciale |
| Pidgey | T1 | Peck | Flying | Fisica |
| Pidgeotto | T2 | Wing Attack | Flying | Fisica |
| Pidgeot | T3 | Brave Bird | Flying | Fisica |
| Geodude | T1 | Rock Throw | Rock | Fisica |
| Graveler | T2 | Rock Tomb | Rock | Fisica |
| Golem | T4 | Earthquake | Ground | Fisica |
| Gastly | T1 | Night Shade | Ghost | Speciale |
| Haunter | T2 | Hex | Ghost | Speciale |
| Gengar | T4 | Shadow Ball | Ghost | Speciale |
| Machop | T1 | Karate Chop | Fighting | Fisica |
| Machoke | T2 | Submission | Fighting | Fisica |
| Machamp | T4 | Cross Chop | Fighting | Fisica |

### Linee a 2 stadi

| Pokémon | Tier | Mossa | Tipo | Categoria |
| --- | --- | --- | --- | --- |
| Rattata | T1 | Quick Attack | Normal | Fisica |
| Raticate | T2 | Hyper Fang | Normal | Fisica |
| Pikachu | T2 | Spark | Electric | Fisica |
| Raichu | T3 | Thunderbolt | Electric | Speciale |
| Vulpix | T2 | Flame Burst | Fire | Speciale |
| Ninetales | T3 | Flamethrower | Fire | Speciale |
| Zubat | T1 | Poison Fang | Poison | Fisica |
| Golbat | T2 | Cross Poison | Poison | Fisica |
| Sandshrew | T1 | Bulldoze | Ground | Fisica |
| Sandslash | T2 | Dig | Ground | Fisica |
| Mankey | T1 | Low Kick | Fighting | Fisica |
| Primeape | T2 | Close Combat | Fighting | Fisica |
| Ponyta | T2 | Flame Charge | Fire | Fisica |
| Rapidash | T3 | Blaze Kick | Fire | Fisica |
| Seel | T2 | Bubble | Water | Speciale |
| Dewgong | T3 | Aurora Beam | Ice | Speciale |
| Voltorb | T2 | Thunder Shock | Electric | Speciale |
| Electrode | T3 | Discharge | Electric | Speciale |
| Magnemite | T2 | Charge Beam | Electric | Speciale |
| Magneton | T3 | Zap Cannon | Electric | Speciale |
| Exeggcute | T2 | Confusion | Psychic | Speciale |
| Exeggutor | T3 | Leaf Storm | Grass | Speciale |
| Staryu | T2 | Bubble Beam | Water | Speciale |
| Starmie | T3 | Psybeam | Psychic | Speciale |

### Pokémon senza evoluzione

| Pokémon | Tier | Mossa | Tipo | Categoria |
| --- | --- | --- | --- | --- |
| Mr. Mime | T3 | Extrasensory | Psychic | Speciale |
| Scyther | T3 | X-Scissor | Bug | Fisica |
| Pinsir | T3 | Lunge | Bug | Fisica |
| Lapras | T4 | Surf | Water | Speciale |
| Aerodactyl | T4 | Stone Edge | Rock | Fisica |
| Tangela | T2 | Giga Drain | Grass | Speciale |
| Jynx | T3 | Ice Beam | Ice | Speciale |

Pikachu e Caterpie hanno l'Attack leggermente più alto dello Sp. Atk: partono con una mossa fisica e cambiano categoria quando evolvono.

## Boss

| Piano | Boss | Mossa | Tipo | Categoria |
| --- | --- | --- | --- | --- |
| 10 | Beedrill | Twineedle | Bug | Fisica |
| 10 | Parasect | Seed Bomb | Grass | Fisica |
| 10 | Golduck | Muddy Water | Water | Speciale |
| 10 | Weezing | Gunk Shot | Poison | Fisica |
| 10 | Muk | Poison Jab | Poison | Fisica |
| 10 | Hitmonlee | High Jump Kick | Fighting | Fisica |
| 10 | Hitmonchan | Sky Uppercut | Fighting | Fisica |
| 10 | Onix | Rock Slide | Rock | Fisica |
| 10 | Marowak | Bonemerang | Ground | Fisica |
| 10 | Dugtrio | Magnitude | Ground | Fisica |
| 10 | Persian | Slash | Normal | Fisica |
| 10 | Fearow | Drill Peck | Flying | Fisica |
| 10 | Kingler | Crabhammer | Water | Fisica |
| 20 | Arcanine | Fire Fang | Fire | Fisica |
| 20 | Poliwrath | Dynamic Punch | Fighting | Fisica |
| 20 | Slowbro | Psyshock | Psychic | Speciale |
| 20 | Tentacruel | Sludge Bomb | Poison | Speciale |
| 20 | Cloyster | Icicle Crash | Ice | Fisica |
| 20 | Electabuzz | Electro Ball | Electric | Speciale |
| 20 | Magmar | Lava Plume | Fire | Speciale |
| 20 | Vaporeon | Scald | Water | Speciale |
| 20 | Jolteon | Volt Switch | Electric | Speciale |
| 20 | Flareon | Flare Blitz | Fire | Fisica |
| 20 | Kangaskhan | Mega Punch | Normal | Fisica |
| 20 | Tauros | Thrash | Normal | Fisica |
| 20 | Omastar | Ancient Power | Rock | Speciale |
| 20 | Kabutops | Razor Shell | Water | Fisica |
| 30 | Alakazam | Psychic | Psychic | Speciale |
| 30 | Victreebel | Leaf Blade | Grass | Fisica |
| 30 | Vileplume | Petal Dance | Grass | Speciale |
| 30 | Nidoqueen | Poison Tail | Poison | Fisica |
| 30 | Nidoking | High Horsepower | Ground | Fisica |
| 30 | Rhydon | Drill Run | Ground | Fisica |
| 30 | Gyarados | Waterfall | Water | Fisica |
| 30 | Snorlax | Body Slam | Normal | Fisica |
| 40 | Articuno | Blizzard | Ice | Speciale |
| 40 | Zapdos | Thunder | Electric | Speciale |
| 40 | Moltres | Heat Wave | Fire | Speciale |
| 40 | Dragonite | Outrage | Dragon | Fisica |
| 50 | Mewtwo | Psystrike | Psychic | Speciale |
| 50 | Mew | Future Sight | Psychic | Speciale |
