# Economy

> Part of the PokéTower game design. Overview: [../game-rules.md](../game-rules.md).
> Related: [roster.md](roster.md) · [bosses.md](bosses.md) · [type-chart.md](type-chart.md) · [stats.md](stats.md) · [moves.md](moves.md)

Numbers marked **(tune)** are starting values. They live in `data/economy.json` and `data/tier_odds.json`
and are balanced in sprint S4 with `balance/simulate_shop.py`.

## Start of a run

- The player picks a starter: Bulbasaur, Charmander or Squirtle.
- Starting coins: 2 **(tune)**, enough for at most 2 of the 3 T1 offers in the store.
- 3 lives (maximum 3).

## Phases

The tower is split into 5 phases of 10 floors. Each boss unlocks the next phase.

| Phase | Floors | Max tier | Team slots | Evolved forms in the store |
| --- | --- | --- | --- | --- |
| 1 | 1–10 | T2 | 3 | — |
| 2 | 11–20 | T3 | 4 | — |
| 3 | 21–30 | T3 | 5 | T2 evolved forms |
| 4 | 31–40 | T4 | 6 | T3 evolved forms |
| 5 | 41–50 | T5 (★★) | 6 | T4 evolved forms |

Neither the store nor a merge can produce a Pokémon above the phase's max tier.
Copies that are ready to evolve wait on the bench and evolve automatically when the boss that unlocks their tier is beaten.

## Store

- 3 offers, at most one copy per species.
- Free refresh on every floor.
- Reroll: 2 coins **(tune)**.
- Bench: 4 slots. Identical copies waiting to merge share one slot.

### Tier odds per phase **(tune)**

| Phase | T1 | T2 | T3 | T4 |
| --- | --- | --- | --- | --- |
| 1 | 70% | 30% | 0% | 0% |
| 2 | 50% | 40% | 10% | 0% |
| 3 | 35% | 45% | 20% | 0% |
| 4 | 25% | 40% | 35% | 0% |
| 5 | 10% | 30% | 35% | 25% |

T5 is never sold: it comes only from ★★ merges and from the floor-40 boss.

## Income **(tune)**

| Phase | Coins per floor | What one floor buys without saving |
| --- | --- | --- |
| 1 | 2 | 2 T1, or 1 T2, or 1 reroll |
| 2–3 | 3 | 1 reroll + 1 T1, or 1 T2 + 1 T1 |
| 4 | 4 | 1 reroll + 1 T2, or 1 evolved T2 form |
| 5 | 5 | 1 reroll + a 3-coin Pokémon |
| Boss floor | +5 | The unlock floor always has budget |

About 190 coins per run. A defeat gives fewer coins for that floor **(tune)**.

## Prices

| Form | Price (coins) |
| --- | --- |
| Base form, T1 | 1 |
| Base form, T2 | 2 |
| Single-stage, T2 (Tangela) | 3 |
| Single-stage, T3 (Mr. Mime, Jynx, Scyther, Pinsir) | 6 |
| Single-stage, T4 (Aerodactyl, Lapras) | 8 |
| Evolved form | 2 × the cost of reaching it by merge |
| T5 | Not sold |

The store computes evolved-form prices itself, so no price is written by hand:

```
price(evolved form) = 2 × price(base form) × copies needed
```

| Example | Copies needed | Merge cost | Store price |
| --- | --- | --- | --- |
| Charmeleon (T2) | 2 Charmander | 2 | 4 |
| Charizard (T4) | 4 Charmander | 4 | 8 |
| Raticate (T2) | 2 Rattata | 2 | 4 |
| Raichu (T3) | 2 Pikachu | 4 | 8 |

Merging is always the cheapest route. Buying an evolved form saves time and copies, not coins.

Selling refunds part of the price **(tune)**.

## Merge

- **2 identical copies** → the next stage of the line.
- **3 identical copies** of a final form or of a single-stage Pokémon → a **★★ shiny** version with the stat total of the next tier
  (T2 ★★ = T3, T3 ★★ = T4, T4 ★★ = T5).
- Shiny is shown with a color filter or an icon, never with official sprites.

## Open questions

- [ ] Sell price and coins lost on defeat
- [ ] Coins per floor and ★★ cost, to confirm in playtest
- [ ] Interest after the MVP: +1 coin per 5 saved, max +2
