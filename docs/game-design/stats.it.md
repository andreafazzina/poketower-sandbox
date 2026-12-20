# Statistiche

> Versione italiana di [stats.md](stats.md), solo per consultazione: in caso di differenze vale la versione inglese.
> Parte del game design di PokéTower. Panoramica: [../game-rules.it.md](../game-rules.it.md).
> Vedi anche: [roster.it.md](roster.it.md) · [bosses.it.md](bosses.it.md) · [economy.it.md](economy.it.md) · [type-chart.it.md](type-chart.it.md) · [moves.it.md](moves.it.md)

Ogni Pokémon mantiene le **proporzioni** delle sue statistiche reali, scalate a un **totale fisso per tier**.
Un Pokémon più forte del suo tier viene depotenziato, uno più debole potenziato, e il profilo resta lo stesso:
Raticate rimane veloce e fragile, Golem lento e corazzato.

HP, Attack, Defense, Sp. Atk, Sp. Def, Speed. I valori base arrivano da PokéAPI.

- **Attack / Defense** valgono per le mosse fisiche, **Sp. Atk / Sp. Def** per quelle speciali.
- La mossa di un Pokémon è fisica se il suo Attack supera lo Sp. Atk, altrimenti è speciale.
- **Speed** decide la cadenza d'attacco: più è alta, più è breve l'intervallo tra un attacco e l'altro, in tick.
- **HP** si somma alla barra HP condivisa della squadra.

## Totali per tier **(da tarare)**

| Tier | Totale statistiche |
| --- | --- |
| T1 | 300 |
| T2 | 400 |
| T3 | 480 |
| T4 | 530 |
| T5 | 580 |

## Normalizzazione

```text
stat = round(stat_base / totale_base × totale_tier × (1 + stat_modifier))
```

- `totale_base` = somma delle sei statistiche base di PokéAPI.
- `stat_modifier` = percentuale opzionale per specie nel JSON della specie (di default 0), per il bilanciamento fine.
- Lo script di importazione applica la formula; il motore legge i valori finali.

## Forme ★★

Una forma ★★ mantiene le stesse proporzioni e viene scalata al totale del **tier successivo**:
un T2 ★★ usa il totale del T3, un T3 ★★ quello del T4, un T4 ★★ quello del T5.

## Boss

- I **boss ottenuti** si normalizzano come qualsiasi specie, con il totale del loro tier ([bosses.it.md](bosses.it.md)).
- I **boss in battaglia** non usano questa tabella: le loro statistiche sono fissate a mano e scalate in base al piano.

## Effetto del totale del tier

Totale originale = somma delle statistiche base nei giochi moderni. Correzione = quanto lo cambia il totale del tier.

| Pokémon | Tier | Totale originale | Totale del tier | Correzione |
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

Le correzioni più forti da tenere d'occhio con `stat_modifier` in fase di bilanciamento:

- **Metapod (+95%)** e **Caterpie (+54%)**: la linea più debole dei giochi; il bozzolo resta un muro con attacco bassissimo.
- **Vulpix (+34%)**: abbassarla a T1 porterebbe Ninetales in T2 con −21%, che è peggio.

## Tabella per specie

La tabella delle statistiche finali di ogni specie viene **generata** da `data/species/*.json`, mai scritta a mano,
così la documentazione coincide sempre con i dati che legge il motore.

<!-- BEGIN GENERATED: species stats -->
<!-- END GENERATED -->
