# UI Screens & User Flow Specification (Dev B)

Questo documento definisce l'architettura delle schermate, il modello dati del salvataggio (`RunState`) e i flussi dell'interfaccia utente (React + TypeScript) per **PokéTower Autobattler**, allineato con `docs/game-rules.md` e con la revisione del team.

> **Nota sulla lingua e IP:** Tutte le etichette visibili all'utente nel codice e nell'interfaccia finale devono essere in **inglese** (es. `PLAY`, `CONTINUE`, `CREDITS`). Nessun asset o sprite protetto da copyright deve essere salvato nel repository pubblico.

## Layout Globale (Persistente)

Presente in tutte le schermate di gioco attive (dalla Schermata 2 in poi):

* **Top-Left Header:** Indicatore del piano attuale (es. `Floor 12 / 50`), dello stage corrente (es. `Stage 2`) e icona/badge se il piano corrente è un Boss (`BOSS FIGHT`).
* **Top-Right Header:** Pulsante icona per aprire il **Menu / Settings Modal** (contiene: toggle velocità animazioni `Fast Mode`, audio/effetti, salvataggio ed uscita al menu principale).
* **Parametri URL:** Supporto per `?seed=<int>&fast=1` per disattivare le animazioni durante i test E2E.

## 1. Main Menu & Run Setup (`StartScreen`)

Schermata di ingresso all'applicazione con tre azioni principali: **`PLAY`**, **`CONTINUE`**, **`CREDITS`**.

### 1.1 Azione: `CREDITS`

* Apre un modal in sovraimpressione con una breve descrizione del progetto (fan-made, non-commercial), i nomi degli autori e il link al repository GitHub.

### 1.2 Azione: `CONTINUE`

* Mostra la lista delle run salvate recuperabili (mostrando `trainer_name`, `floor`, `lives` e la squadra attuale).
* *Nota tecnica API:* L'elenco degli ID delle run attive viene salvato nel `localStorage` del browser (oppure recuperato tramite `GET /api/runs`).
* **Ripristino basato su `screen` (stato UI):** Caricando una run, la UI indirizza automaticamente l'utente alla vista corretta in base al campo `screen` salvato (distinto da `stage`, che indica la fascia dei 10 piani):
  * `screen == "LINEUP"` $\rightarrow$ **Schermata 2** (`LineupAndStoreScreen`)
  * `screen == "BOSS_BENCH_OVERFLOW"` $\rightarrow$ **Schermata 2/3 con `BenchOverflowModal` aperto** (per liberare 1 posto in panchina e far entrare il boss catturato)
  * `screen == "BOSS_REWARD"` $\rightarrow$ **Schermata 2/3 con `BossRewardModal` aperto** (impedisce di saltare la scelta o rerollare i premi)
  * `screen == "VICTORY"` o `"GAME_OVER"` $\rightarrow$ **Schermata 4** (`EndRunScreen`)

### 1.3 Azione: `PLAY` (Starter Selection & Trainer Name)

* Apre un modal con un campo per inserire il **Trainer Name** e 3 capsule/sfere selezionabili corrispondenti ai 3 starter base (es. Grass, Fire, Water).
* **Fix Touch/Mobile e Regole di Gioco:** Le specie base non hanno passive proprie (gli effetti di stato si sbloccano tramite i modificatori dei boss). Pertanto:
  * **Desktop (Hover):** Passando il mouse si mostra l'anteprima dello sprite, il **tipo/i tipi**, la **mossa** e le **statistiche base**.
  * **Mobile & Desktop (Tap/Click):** Il primo click/tap seleziona lo starter mostrando la scheda informativa (tipi, mossa, statistiche); un pulsante dedicato **`Start Run`** conferma la scelta, chiama `POST /api/runs` e avvia la partita.

## 2. Preparation & Shop (`LineupAndStoreScreen`)

Schermata principale di gestione tra una battaglia e l'altra (attiva quando `screen == "LINEUP"`).

### 2.1 Layout Responsive (Mobile-First)

* **Desktop (3 colonne + bottom bar):**
  * *Sinistra:* Barra verticale dei modificatori ed effetti di stato attivi (`modifiers`).
  * *Centro:* Arena di schieramento (Slot Player a sx vs Slot Preview Avversario a dx) + pulsante **`FIGHT`**.
  * *Destra:* Panchina delle riserve (`Bench`).
  * *In basso:* Barra del Negozio (`Shop`).
* **Mobile / Tablet (Stack verticale):**
  * *Riga 1:* Barra orizzontale compatta dei modificatori attivi.
  * *Riga 2:* Preview Avversario (sopra) e Squadra Player (sotto) + pulsante **`FIGHT`**.
  * *Riga 3:* Panchina delle riserve (`Bench`) a scorrimento orizzontale.
  * *Riga 4 (Bottom):* Negozio (`Shop`).

### 2.2 Dettaglio Componenti & Interazioni

* **Squadra Player e Slot Bloccati:**
  * La squadra ha fino a 6 posizioni totali, ma gli slot attivi crescono progressivamente per stage ($3 \rightarrow 4 \rightarrow 5 \rightarrow 6$) sbloccandosi dopo i boss.
  * La UI renderizza `active_lineup_slots` slot interattivi e mostra gli slot rimanenti (fino a 6) con un'icona lucchetto e l'indicazione del piano boss che li sbloccherà.
* **Preview Avversario:** Mostra gli sprite e gli slot occupati del prossimo avversario (`next_enemy`, sola lettura).
* **Panchina (`Bench`) e Stack delle Copie:**
  * La panchina ha una capienza di `bench_capacity` posti (base **4**, espandibile a **5** tramite modificatore).
  * **Stacking per Merge:** Le copie identiche di una specie in attesa di merge occupano **un solo slot** della panchina, mostrando un badge con il conteggio (es. `x2`).
  * **Evoluzioni Bloccate dal Tier:** Se una coppia è pronta a evolvere ma l'evoluzione supera il tier massimo dello `stage` corrente, la card mostra un badge chiaro: **`Ready to evolve after Boss`**.
  * **Forme Shiny:** Se un'unità ha `is_shiny: true`, viene renderizzata con un filtro colore dedicato (es. `hue-rotate`) e un'icona stella/scintilla, senza usare sprite ufficiali.
* **Schieramento & Panchina (Drag & Drop + Tap):**
  * Implementato con `dnd-kit` per il trascinamento fluido su mouse e touch.
  * Supporta anche la selezione a due click (*"tocca unità per selezionarla -> tocca slot vuoto/occupato per spostarla o scambiarla"*). Ogni modifica invia `PUT /api/runs/{id}/lineup`.
* **Modificatori ed Effetti Attivi:** Icone dei modificatori ottenuti dai boss (`modifiers`, es. effetti di stato per tipo o sconti reroll). Al click/tap (o hover su desktop) aprono un tooltip/popover con la descrizione completa.
* **Barra del Negozio (`Shop`):**
  * *Sinistra:* Indicatore **Vite rimanenti** (`lives`, es. `3/3 Hearts`) e indicatore **Monete disponibili** (`coins`, es. `10 Coins`).
  * *Centro:* Card degli $N$ Pokémon acquistabili (`shop_offers`) con sprite, tipi, tier e costo. Pulsante/click **`Buy <Species>`** (chiama `POST /api/runs/{id}/shop/buy`).
  * *Destra:* Pulsante **`Reroll`** (con costo visibile, chiama `POST /api/runs/{id}/shop/reroll`) e pulsante **`Freeze / Lock`** (imposta `shop_locked = true/false` per bloccare le offerte per il turno successivo).
* **Vendita Unità:**
  * Selezionando un'unità in campo o in panchina (o trascinandola sull'area del negozio), compare il pulsante **`Sell (+X Coins)`** che invia `POST /api/runs/{id}/units/{uid}/sell` usando l'`uid` univoco dell'unità.

## 3. Combat & Boss Rewards (`BattleScreen`)

Schermata di riproduzione deterministica della battaglia simulata dal server (`POST /api/runs/{id}/battles`).

### 3.1 Arena di Combattimento

* **Layout:** Le due squadre sono schierate fronte a fronte (Player a sinistra, Enemy/Boss a destra).
* **Barre HP Condivise:** Sopra ciascuno schieramento è presente una barra HP totale numerica e grafica che si riduce in tempo reale in base agli eventi del `BattleResult`.
* **Animazioni e Controlli:**
  * Le unità eseguono un'animazione di scatto verso il centro quando attaccano e mostrano indicatori visivi per stati alterati (es. Burn, Paralysis) e moltiplicatori (`Super Effective!`).
  * Controlli di riproduzione: velocità `1x` / `2x` e pulsante **`Skip`** (attivo istantaneamente se `fast=1`).
* **Stato UI circostante:** Negozio e panchina restano visibili su desktop (ma **esplicitamente disabilitati/bloccati** ai click durante il replay) oppure nascosti su mobile.

### 3.2 Fine Battaglia, Cattura Boss & Ricompense

* **Battaglia Standard (Vittoria o Sconfitta):**
  * **Vittoria:** Banner `Victory! +X Coins`, poi ritorno alla **Schermata 2** aggiornata.
  * **Sconfitta:** Banner `Defeat! -1 Life, -Y Coins` (mostra sia la perdita della vita sia la penalità di monete prevista per il piano), poi ritorno alla **Schermata 2** (o Schermata 4 se `lives == 0`).
* **Battaglia Boss (Vittoria):**
  * Il boss sconfitto entra **sempre** nella panchina del giocatore:
    1. **Gestione Panchina Piena (`screen == "BOSS_BENCH_OVERFLOW"`):** Se la panchina ha già raggiunto `bench_capacity` posti occupati, prima della scelta della ricompensa si apre il **`BenchOverflowModal`**. Il giocatore deve vendere o liberare almeno 1 posto dalla panchina/squadra (chiamando `POST /api/runs/{id}/units/{uid}/sell` o riorganizzando) affinché il boss possa entrare.
    2. **Scelta Ricompensa (`screen == "BOSS_REWARD"`):** Una volta inserito il boss in panchina, si apre il **`BossRewardModal`** (non chiudibile senza scelta) che mostra le 3 opzioni salvate in `pending_boss_rewards`:
       * **Extra Life (`+1 Life`):** *Disabilitato/non selezionabile* se il giocatore ha già `lives == 3`.
       * **Elemental Status Effect:** Sblocca un effetto di stato per un tipo (es. `status_fire_burn`).
       * **Generic Run Modifier:** Un bonus passivo per la run (es. `reroll_discount`, `+1 Bench Capacity`, `+1 Lineup Slot`).
    3. Cliccando su una ricompensa valida si invia `POST /api/runs/{id}/boss-reward`, avvengono eventuali evoluzioni precedentemente bloccate dal tier e si torna alla **Schermata 2** (`screen == "LINEUP"`).

## 4. End of Run: Victory & Game Over (`EndRunScreen`)

Schermata conclusiva raggiunta al completamento del Piano 50 (`screen == "VICTORY"`) oppure all'esaurimento delle vite (`screen == "GAME_OVER"`).

### 4.1 Contenuti

* **Intestazione Esito:** `TOWER CLEARED! (Victory)` oppure `GAME OVER` con il nome dell'allenatore (`trainer_name`).
* **Run Summary & Stats (alimentati da `RunState.stats`):**
  * Piano massimo raggiunto (`Floor Reached`).
  * Squadra finale schierata (`lineup`) e modificatori accumulati (`modifiers`).
  * Registro statistiche della run: battaglie vinte/perse, reroll effettuati, merge/evoluzioni completate, boss sconfitti.
* **Azioni:** Pulsante **`Back to Main Menu`** per tornare alla **Schermata 1** e iniziare una nuova partita.

## 5. Struttura del Salvataggio (`RunState` - Contratto SQLite & API)

Per garantire il determinismo, prevenire il *save-scumming* e ricostruire fedelmente qualsiasi schermata al ricaricamento, il salvataggio su SQLite (e il payload JSON restituito dalle API) segue questa struttura concordata con Dev A:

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

### Dettagli tecnici concordati nel modello:

1. **`screen` vs `stage`:** `screen` governa lo stato della UI (`LINEUP`, `BOSS_BENCH_OVERFLOW`, `BOSS_REWARD`, `VICTORY`, `GAME_OVER`); `stage` (1–5) rappresenta la fascia corrente dei 10 piani che determina `max_shop_tier` e `active_lineup_slots`.
2. **`active_lineup_slots` & `bench_capacity`:** Controllano dinamicamente quanti slot della squadra sono sbloccati ($3 \rightarrow 6$) e quanti posti ha la panchina ($4 \rightarrow 5$).
3. **`bench` a stack e `pending_evolution`:** Le copie identiche vengono raggruppate per occupare 1 solo posto in panchina, mantenendo però gli `uid` individuali (e l'eventuale flag `is_shiny`) per la vendita singola. Se `pending_evolution` è `true`, la UI segnala che la coppia evolverà dopo il boss.
4. **`boss_plan`:** Estratto a inizio run per tutti i piani boss (10, 20, 30, 40, 50) secondo i pool corretti (es. Onix/Beedrill/Persian al piano 10; Snorlax al piano 30).
5. **`rng_state`:** Serializzazione dello stato interno di `SeededRandom` concordata con Dev A per garantire la riproducibilità esatta dopo ogni salvataggio.

## 6. Riepilogo Flusso e Mappatura API

| Schermata / Modal | Azione Utente | Endpoint API Coinvolto |
| :--- | :--- | :--- |
| **1. StartScreen** | Conferma Starter & Nome (`Start Run`) | `POST /api/runs` |
| **1. StartScreen** | Carica Salvataggio (`Continue`) | `GET /api/runs/{id}` |
| **2. LineupAndStore** | Sposta / Scambia Pokémon | `PUT /api/runs/{id}/lineup` |
| **2. LineupAndStore** | Acquista Pokémon | `POST /api/runs/{id}/shop/buy` |
| **2. LineupAndStore** | Aggiorna Negozio (`Reroll`) | `POST /api/runs/{id}/shop/reroll` |
| **2. LineupAndStore** | Blocca/Sblocca Negozio (`Freeze`) | `POST /api/runs/{id}/shop/lock` *(da concordare in `schemas.py`)* |
| **2. LineupAndStore** | Vendi Pokémon (`Sell`) | `POST /api/runs/{id}/units/{uid}/sell` |
| **2. -> 3. BattleScreen** | Avvia Combattimento (`Fight`) | `POST /api/runs/{id}/battles` |
| **3. BenchOverflowModal** | Libera posto per il Boss catturato | `POST /api/runs/{id}/units/{uid}/sell` |
| **3. BossRewardModal** | Scegli Ricompensa Boss (1 di 3) | `POST /api/runs/{id}/boss-reward` |