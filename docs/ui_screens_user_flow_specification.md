# UI Screens & User Flow Specification (Dev B)

This document defines the screen architecture, save state data model (`RunState`), and user interface flows (React + TypeScript) for **PokéTower Autobattler**, fully aligned with `docs/game-rules.md` and the team's architectural review.

> **Language & IP Note:** All user-facing labels in the codebase and final UI must be in **English** (e.g., `PLAY`, `CONTINUE`, `CREDITS`). No copyrighted sprites or official assets may be stored in the public repository.

## Global Layout (Persistent)

Displayed across all active gameplay screens (from Screen 2 onward):

* **Top-Left Header:** Current floor indicator (e.g., `Floor 12 / 50`), current stage (e.g., `Stage 2`), and a badge/icon if the current floor is a Boss encounter (`BOSS FIGHT`).
* **Top-Right Header:** Icon button to open the **Menu / Settings Modal** (contains: `Fast Mode` animation toggle, audio/effects settings, manual save/exit to main menu).
* **URL Parameters:** Support for `?seed=<int>&fast=1` to disable animations during E2E tests.

---

## 1. Main Menu & Run Setup (`StartScreen`)

Entry screen of the application featuring three main actions: **`PLAY`**, **`CONTINUE`**, and **`CREDITS`**.

### 1.1 Action: `CREDITS`
* Opens an overlay modal displaying a brief project description (fan-made, non-commercial), the authors' names, and the link to the GitHub repository.

### 1.2 Action: `CONTINUE`
* Displays a list of recoverable saved runs (showing `trainer_name`, `floor`, `lives`, and current lineup).
* *API Technical Note:* Active run IDs are stored in the browser's `localStorage` (or fetched via `GET /api/runs`).
* **State Restoration via `screen` (UI state):** When loading a run, the UI automatically routes the player to the exact view matching the saved `screen` field (distinct from `stage`, which represents the 10-floor bracket):
  * `screen == "LINEUP"` $\rightarrow$ **Screen 2** (`LineupAndStoreScreen`)
  * `screen == "BOSS_BENCH_OVERFLOW"` $\rightarrow$ **Screen 2/3 with `BenchOverflowModal` open** (to free up 1 bench slot so the captured boss can enter)
  * `screen == "BOSS_REWARD"` $\rightarrow$ **Screen 2/3 with `BossRewardModal` open** (prevents skipping the choice or rerolling rewards)
  * `screen == "VICTORY"` or `"GAME_OVER"` $\rightarrow$ **Screen 4** (`EndRunScreen`)

### 1.3 Action: `PLAY` (Starter Selection & Trainer Name)
* Opens a modal with an input field for the **Trainer Name** and 3 selectable capsules/orbs corresponding to the 3 base starters (e.g., Grass, Fire, Water).
* **Touch/Mobile & Game Rules Fix:** Base species do not have innate passives (status effects are unlocked via boss modifiers). Therefore:
  * **Desktop (Hover):** Hovering previews the starter's sprite, **type(s)**, **move**, and **base stats**.
  * **Mobile & Desktop (Tap/Click):** The first click/tap selects the starter and displays its info card (types, move, stats); a dedicated **`Start Run`** button confirms the choice, calls `POST /api/runs`, and starts the run.

---

## 2. Preparation & Shop (`LineupAndStoreScreen`)

Main management screen between battles (active when `screen == "LINEUP"`).

### 2.1 Responsive Layout (Mobile-First)
* **Desktop (3 columns + bottom bar):**
  * *Left:* Vertical sidebar of active modifiers and elemental status effects (`modifiers`).
  * *Center:* Deployment arena (Player Slots on the left vs. Enemy Preview Slots on the right) + **`FIGHT`** button.
  * *Right:* Reserve bench (`Bench`).
  * *Bottom:* Shop bar (`Shop`).
* **Mobile / Tablet (Vertical stack):**
  * *Row 1:* Compact horizontal bar of active modifiers.
  * *Row 2:* Enemy Preview (top) and Player Lineup (bottom) + **`FIGHT`** button.
  * *Row 3:* Horizontally scrollable reserve bench (`Bench`).
  * *Row 4 (Bottom):* Shop bar (`Shop`).

### 2.2 Component Details & Interactions
* **Player Lineup & Locked Slots:**
  * The team has up to 6 total positions, but active slots scale progressively by stage ($3 \rightarrow 4 \rightarrow 5 \rightarrow 6$), unlocking after boss fights.
  * The UI renders `active_lineup_slots` interactive slots and displays the remaining slots (up to 6) with a lock icon indicating which boss floor will unlock them.
* **Enemy Preview:** Displays the sprites and occupied slots of the upcoming opponent (`next_enemy`, read-only).
* **Reserve Bench (`Bench`) & Copy Stacking:**
  * The bench has a capacity of `bench_capacity` slots (base **4**, expandable to **5** via a run modifier).
  * **Merge Stacking:** Identical copies of a species waiting to merge occupy **a single bench slot**, displaying a count badge (e.g., `x2`).
  * **Tier-Locked Evolutions:** If a pair is ready to evolve but the evolved form exceeds the maximum tier of the current `stage`, the card displays a clear badge: **`Ready to evolve after Boss`**.
  * **Shiny Forms:** If a unit has `is_shiny: true`, it is rendered with a color filter (e.g., `hue-rotate`) and a star/sparkle icon, without using official sprites.
* **Lineup & Bench Management (Drag & Drop + Tap):**
  * Implemented with `dnd-kit` for smooth dragging on both mouse and touch screens.
  * Also supports two-step tap selection (*"tap a unit to select it -> tap an empty/occupied slot to move or swap it"*). Every change sends `PUT /api/runs/{id}/lineup`.
* **Active Modifiers & Effects:** Icons representing modifiers acquired from bosses (`modifiers`, e.g., elemental status effects or reroll discounts). Clicking/tapping (or hovering on desktop) opens a tooltip/popover with the full description.
* **Shop Bar (`Shop`):**
  * *Left:* **Remaining Lives** indicator (`lives`, e.g., `3/3 Hearts`) and **Available Coins** indicator (`coins`, e.g., `10 Coins`).
  * *Center:* Cards for the $N$ purchasable Pokémon (`shop_offers`) showing sprite, types, tier, and cost. Clicking **`Buy <Species>`** calls `POST /api/runs/{id}/shop/buy`.
  * *Right:* **`Reroll`** button (with visible cost, calls `POST /api/runs/{id}/shop/reroll`) and **`Freeze / Lock`** toggle button (sets `shop_locked = true/false` to freeze current offers for the next turn).
* **Selling Units:**
  * Selecting a unit on the field or bench (or dragging it onto the shop area) reveals a **`Sell (+X Coins)`** button that sends `POST /api/runs/{id}/units/{uid}/sell` using the unit's unique `uid`.

---

## 3. Combat & Boss Rewards (`BattleScreen`)

Deterministic replay screen for the battle simulated by the server (`POST /api/runs/{id}/battles`).

### 3.1 Battle Arena
* **Layout:** Both teams face each other (Player on the left, Enemy/Boss on the right).
* **Shared HP Bars:** Above each team is a numeric and visual total HP bar that depletes in real time based on `BattleResult` events.
* **Animations & Controls:**
  * Units perform a dash animation toward the center when attacking and show visual indicators for status conditions (e.g., Burn, Paralysis) and type multipliers (`Super Effective!`).
  * Playback controls: `1x` / `2x` speed toggle and **`Skip`** button (triggered automatically if `fast=1`).
* **Surrounding UI State:** Shop and bench remain visible on desktop (but **explicitly disabled/blocked** from clicks during replay) or hidden on mobile to maximize arena space.

### 3.2 Post-Battle, Boss Capture & Rewards
* **Standard Battle (Victory or Defeat):**
  * **Victory:** Banner `Victory! +X Coins`, then returns to the updated **Screen 2**.
  * **Defeat:** Banner `Defeat! -1 Life, -Y Coins` (displays both the life lost and the floor's coin penalty), then returns to **Screen 2** (or **Screen 4** if `lives == 0`).
* **Boss Battle (Victory):**
  * The defeated boss **always** joins the player's bench:
    1. **Full Bench Handling (`screen == "BOSS_BENCH_OVERFLOW"`):** If the bench already has `bench_capacity` occupied slots, **`BenchOverflowModal`** opens before the reward selection. The player must sell or free up at least 1 slot from the bench/lineup (calling `POST /api/runs/{id}/units/{uid}/sell` or rearranging) so the boss can enter.
    2. **Reward Selection (`screen == "BOSS_REWARD"`):** Once the boss is placed on the bench, **`BossRewardModal`** opens (non-dismissible until a choice is made), displaying the 3 options stored in `pending_boss_rewards`:
       * **Extra Life (`+1 Life`):** *Disabled/unselectable* if the player already has `lives == 3`.
       * **Elemental Status Effect:** Unlocks a status effect for a specific type (e.g., `status_fire_burn`).
       * **Generic Run Modifier:** A passive run bonus (e.g., `reroll_discount`, `+1 Bench Capacity`, `+1 Lineup Slot`).
    3. Clicking a valid reward sends `POST /api/runs/{id}/boss-reward`, triggers any tier-locked evolutions, and returns to **Screen 2** (`screen == "LINEUP"`).

---

## 4. End of Run: Victory & Game Over (`EndRunScreen`)

Final screen reached upon clearing Floor 50 (`screen == "VICTORY"`) or losing all lives (`screen == "GAME_OVER"`).

### 4.1 Contents
* **Outcome Header:** `TOWER CLEARED! (Victory)` or `GAME OVER` alongside the player's `trainer_name`.
* **Run Summary & Stats (powered by `RunState.stats`):**
  * Highest floor reached (`Floor Reached`).
  * Final deployed team (`lineup`) and accumulated modifiers (`modifiers`).
  * Run statistics log: battles won/lost, rerolls used, merges/evolutions completed, bosses defeated.
* **Actions:** **`Back to Main Menu`** button to return to **Screen 1** and start a new run.

---

## 5. Save State Structure (`RunState` - SQLite & API Contract)

To ensure determinism, prevent save-scumming, and accurately restore any screen upon reload, the SQLite save record (and JSON payload returned by the API) follows this contract agreed with Dev A:

```json
{
  "id": "run_8f92a1",
  "trainer_name": "Red",
  "screen": "LINEUP",
  "stage": 2,
  "seed": 42,
  "rng_state": "serialized_seeded_random_state",
  "floor": 12,
  "lives": 3,
  "coins": 10,
  "max_shop_tier": 2,
  "active_lineup_slots": 4,
  "bench_capacity": 4,
  "lineup": [
    { "uid": "u_01", "species_id": "charmeleon", "is_shiny": false, "pending_evolution": false },
    { "uid": "u_02", "species_id": "onix", "is_shiny": false, "pending_evolution": false },
    null,
    null
  ],
  "bench": [
    {
      "stack_id": "stk_01",
      "species_id": "pikachu",
      "count": 2,
      "units": [
        { "uid": "u_03", "is_shiny": false },
        { "uid": "u_04", "is_shiny": true }
      ],
      "pending_evolution": true
    }
  ],
  "modifiers": ["status_fire_burn", "reroll_discount"],
  "shop_offers": [
    { "index": 0, "species_id": "squirtle", "cost": 1, "is_shiny": false, "sold": false }
  ],
  "shop_locked": false,
  "boss_plan": {
    "10": "onix",
    "20": "gyarados",
    "30": "snorlax",
    "40": "zapdos",
    "50": "mewtwo"
  },
  "next_enemy": {
    "type": "TRAINER",
    "slots": ["gastly", null, "zubat", null]
  },
  "defeated_bosses": ["onix"],
  "pending_boss_rewards": [],
  "stats": {
    "battles_won": 11,
    "battles_lost": 0,
    "rerolls_used": 4,
    "merges_done": 2
  }
}
```

### Key Technical Details Agreed in the Model:
1. **`screen` vs `stage`:** `screen` governs the UI state (`LINEUP`, `BOSS_BENCH_OVERFLOW`, `BOSS_REWARD`, `VICTORY`, `GAME_OVER`); `stage` (1–5) represents the current 10-floor bracket determining `max_shop_tier` and `active_lineup_slots`.
2. **`active_lineup_slots` & `bench_capacity`:** Dynamically control how many lineup slots are unlocked ($3 \rightarrow 6$) and how many bench slots are available ($4 \rightarrow 5$).
3. **Stacked `bench` & `pending_evolution`:** Identical copies are grouped to occupy 1 single bench slot while preserving individual `uid`s (and the `is_shiny` flag) for single-unit selling. If `pending_evolution` is `true`, the UI signals that the pair will evolve after the boss.
4. **`boss_plan`:** Drawn at the start of the run for all boss floors (10, 20, 30, 40, 50) from their respective pools (e.g., Onix/Beedrill/Persian at Floor 10; Snorlax at Floor 30).
5. **`rng_state`:** Serialized internal state of `SeededRandom` agreed with Dev A to guarantee exact reproducibility across reloads.

---

## 6. Flow Summary & API Mapping

| Screen / Modal | User Action | API Endpoint |
| :--- | :--- | :--- |
| **1. StartScreen** | Confirm Starter & Name (`Start Run`) | `POST /api/runs` |
| **1. StartScreen** | Load Save (`Continue`) | `GET /api/runs/{id}` |
| **2. LineupAndStore** | Move / Swap Pokémon | `PUT /api/runs/{id}/lineup` |
| **2. LineupAndStore** | Buy Pokémon | `POST /api/runs/{id}/shop/buy` |
| **2. LineupAndStore** | Refresh Shop (`Reroll`) | `POST /api/runs/{id}/shop/reroll` |
| **2. LineupAndStore** | Freeze/Unfreeze Shop (`Freeze`) | `POST /api/runs/{id}/shop/lock` *(to be finalized in `schemas.py`)* |
| **2. LineupAndStore** | Sell Pokémon (`Sell`) | `POST /api/runs/{id}/units/{uid}/sell` |
| **2. -> 3. BattleScreen** | Start Battle (`Fight`) | `POST /api/runs/{id}/battles` |
| **3. BenchOverflowModal** | Free slot for captured Boss | `POST /api/runs/{id}/units/{uid}/sell` |
| **3. BossRewardModal** | Choose Boss Reward (1 of 3) | `POST /api/runs/{id}/boss-reward` |