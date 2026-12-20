# Economia

> Versione italiana di [economy.md](economy.md), solo per consultazione: in caso di differenze vale la versione inglese.
> Parte del game design di PokéTower. Panoramica: [../game-rules.it.md](../game-rules.it.md).
> Vedi anche: [roster.it.md](roster.it.md) · [bosses.it.md](bosses.it.md) · [type-chart.it.md](type-chart.it.md) · [stats.it.md](stats.it.md) · [moves.it.md](moves.it.md)

I numeri segnati **(da tarare)** sono valori di partenza. Stanno in `data/economy.json` e `data/tier_odds.json`
e si bilanciano nello sprint S4 con `balance/simulate_shop.py`.

## Inizio della run

- Il giocatore sceglie uno starter: Bulbasaur, Charmander o Squirtle.
- Monete iniziali: 2 **(da tarare)**, cioè al massimo 2 delle 3 offerte T1 dello store.
- 3 vite (massimo 3).

## Fasi

La torre è divisa in 5 fasi da 10 piani. Ogni boss sblocca la fase successiva.

| Fase | Piani | Tier massimo | Slot in squadra | Forme evolute nello store |
| --- | --- | --- | --- | --- |
| 1 | 1–10 | T2 | 3 | — |
| 2 | 11–20 | T3 | 4 | — |
| 3 | 21–30 | T3 | 5 | Forme evolute T2 |
| 4 | 31–40 | T4 | 6 | Forme evolute T3 |
| 5 | 41–50 | T5 (★★) | 6 | Forme evolute T4 |

Né lo store né un merge possono produrre un Pokémon sopra il tier massimo della fase.
Le copie pronte a evolvere aspettano in panchina ed evolvono da sole quando si batte il boss che sblocca il loro tier.

## Store

- 3 offerte, al massimo una copia per specie.
- Refresh gratuito a ogni piano.
- Reroll: 2 monete **(da tarare)**.
- Panchina: 4 posti. Le copie identiche in attesa di merge occupano un solo posto.

### Probabilità dei tier per fase **(da tarare)**

| Fase | T1 | T2 | T3 | T4 |
| --- | --- | --- | --- | --- |
| 1 | 70% | 30% | 0% | 0% |
| 2 | 50% | 40% | 10% | 0% |
| 3 | 35% | 45% | 20% | 0% |
| 4 | 25% | 40% | 35% | 0% |
| 5 | 10% | 30% | 35% | 25% |

Il T5 non si vende mai: si ottiene solo con i merge ★★ e dal boss del piano 40.

## Entrate **(da tarare)**

| Fase | Monete a piano | Cosa compra un piano senza risparmiare |
| --- | --- | --- |
| 1 | 2 | 2 T1, oppure 1 T2, oppure 1 reroll |
| 2–3 | 3 | 1 reroll + 1 T1, oppure 1 T2 + 1 T1 |
| 4 | 4 | 1 reroll + 1 T2, oppure 1 forma evoluta T2 |
| 5 | 5 | 1 reroll + un Pokémon da 3 monete |
| Piano del boss | +5 | Il piano dello sblocco ha sempre budget |

Circa 190 monete a run. Una sconfitta dà meno monete per quel piano **(da tarare)**.

## Prezzi

| Forma | Prezzo (monete) |
| --- | --- |
| Forma base, T1 | 1 |
| Forma base, T2 | 2 |
| Senza evoluzione, T2 (Tangela) | 3 |
| Senza evoluzione, T3 (Mr. Mime, Jynx, Scyther, Pinsir) | 6 |
| Senza evoluzione, T4 (Aerodactyl, Lapras) | 8 |
| Forma evoluta | 2 × il costo per ottenerla con il merge |
| T5 | Non in vendita |

Lo store calcola da solo i prezzi delle forme evolute, quindi nessun prezzo è scritto a mano:

```text
prezzo(forma evoluta) = 2 × prezzo(forma base) × copie necessarie
```

| Esempio | Copie necessarie | Costo con il merge | Prezzo nello store |
| --- | --- | --- | --- |
| Charmeleon (T2) | 2 Charmander | 2 | 4 |
| Charizard (T4) | 4 Charmander | 4 | 8 |
| Raticate (T2) | 2 Rattata | 2 | 4 |
| Raichu (T3) | 2 Pikachu | 4 | 8 |

Il merge resta sempre la strada più economica. Comprare una forma evoluta fa risparmiare tempo e copie, non monete.

La vendita restituisce una parte del prezzo **(da tarare)**.

## Merge

- **2 copie identiche** → lo stadio successivo della linea.
- **3 copie identiche** di una forma finale o di un Pokémon senza evoluzione → una versione **★★ shiny** con il totale di statistiche del tier successivo
  (T2 ★★ = T3, T3 ★★ = T4, T4 ★★ = T5).
- Lo shiny si mostra con un filtro di colore o un'icona, mai con sprite ufficiali.

## Domande aperte

- [ ] Prezzo di vendita e monete perse con una sconfitta
- [ ] Monete per piano e costo del ★★, da confermare in playtest
- [ ] Interessi dopo l'MVP: +1 moneta ogni 5 risparmiate, massimo +2
