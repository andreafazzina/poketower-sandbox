# PokéTower Autobattler — Piano operativo di progetto

Nov 23, 2026 · Andrea

## Sintesi

Piano allineato alle linee guida provvisorie del professore (27 punti): motore di battaglia in Python puro e deterministico, API FastAPI, UI React responsive; sviluppo con coding agent regolato da `AGENTS.md`, skill e workflow RPAC.

- **Stack:** Python 3.13 (FastAPI, Pydantic, pytest + pytest-mock, pytest-bdd + pytest-playwright); ruff per lint, formattazione e ordine degli import; mypy --strict come type checker (scelta confermata: ruff + mypy); React + TypeScript + Vite per la UI; SQLite; immagine Docker multi-architettura su ghcr.io.
- **Principio cardine:** il server simula l'intera battaglia con un seed e restituisce un log di eventi; il browser lo anima e basta. Così ogni battaglia è testabile e riproducibile.
- **Agentic engineering (4 punti):** `AGENTS.md` e `.agents/skills/` dalla prima settimana, ciclo RPAC su ogni task, commit e PR fatti solo da Andrea e Davide (l'agente suggerisce), nessun output dell'AI su `main` senza review dell'altro componente. L'agente MCP di bilanciamento diventa opzionale.
- **Qualità verificata dalla pipeline:** copertura almeno 90% bloccante, E2E con BDD e Page Object, unit test su Linux, macOS e Windows, immagine per x86 e ARM, UI usabile da smartphone e tablet.
- **Lingua:** tutto in inglese (codice, commenti, commit, README, relazione, dati di gioco). Questo piano resta in italiano perché è solo per voi.
- **Divisione del lavoro:** Dev A "Motore & Agentic" (dominio, dati, unit test, skill); Dev B "Piattaforma & UI" (API, React, Docker, CI/CD, Playwright, cross-platform). Confine: contratti Pydantic congelati nella prima settimana.
- **Prima di scrivere codice:** email di proposta al professore e approvazione, issue nel repo del corso, repo pubblico con i topic `unict-sqpd` e `unict-sqpd-2026-2027`.
- **Tempi:** 11 settimane dall'approvazione a 8 ore/settimana a testa (circa 176 ore di team); MVP giocabile a fine settimana 5.
- **Domande aperte:** data di consegna; le linee guida sono provvisorie e vanno ricontrollate quando esce la versione definitiva.

**Aggiornamento del 1° dicembre 2026.** Regole di gioco riviste: roster ristretto per l'esame con 15 tipi e doppi tipi, statistiche reali con fisico e speciale, combattimento in parallelo per velocità, effetti di stato come modificatori per tipo, boss sempre ottenuto più una scelta 1 di 3. Dettagli nelle sezioni 2.6 e 2.7 e in `docs/game-rules.md`.

**Allineamento del 7 dicembre 2026.** Tolte le parti rimaste dalla versione precedente: niente più passive per Pokémon o per mossa (solo effetti di stato sbloccati dai boss), roster definitivo, prezzi dei Pokémon senza evoluzione aggiornati, monete perse con la sconfitta da tarare, simulazione dell'economia da rifare sul nuovo roster.

**Allineamento del 20 dicembre 2026.** Piano confrontato con le linee guida e con i documenti del repo (gerarchia: linee guida del professore > questo piano > docs del repo). Decisioni: commit e PR li fanno solo Andrea e Davide, l'agente suggerisce e basta; skill riviste (sezione 2.2) con quelle delle slide e le skill RPAC; `AGENTS.md` con sezioni "Workflow (RPAC)" e "Definition of Done"; copertura ≥ 90% bloccante in `pyproject.toml`; CI con job separati per lint e mypy e test su ubuntu, macOS e Windows; type checker confermato: ruff + mypy --strict; a tempo scaduto vince la percentuale di HP più alta, pareggio solo a percentuali identiche; il ★★ di un T2 vale un T3 (provvisorio); starter e monete iniziali da scrivere anche in `docs/game-rules.md`; niente issue obbligatorie, branch senza numero; Docker, `.dockerignore`, workflow ghcr.io e scheletro React obbligatori, pre-commit, template di issue e PR e `CODEOWNERS` facoltativi; `.vscode/` ignorata tranne `launch.json`; il repo resta "Poke-Tower_AutoBattler". Albero delle cartelle (1.4) aggiornato allo stato del repo.

## 1. Architettura del progetto e stack tecnologico

Scelta: client-server con motore Python e UI React. È la forma suggerita dalle linee guida: Python sul backend, framework moderno sul frontend, web app testata con Playwright. Il motore non conosce HTTP né il browser: riceve due squadre e un seed, restituisce un `BattleResult` con gli eventi tick per tick.

### 1.1 Alternative valutate

|**Approccio**|**Pro**|**Contro**|**Verdetto**|
|---|---|---|---|
|A. Solo client TypeScript (Canvas/Phaser), hosting statico|Nessun server, deploy gratuito su GitHub Pages|Niente backend Python, niente database né API (punto "Tecnologie"); pytest e mock delle slide da trasporre in TS|Scartato|
|B. Python nel browser (Pyodide/PyScript)|Un solo linguaggio|Circa 10 MB di runtime, Playwright lento, nessun framework frontend moderno|Scartato|
|C. TypeScript full-stack (Node + Vitest)|Tipi condivisi tra motore e UI|Ammesso dalle linee guida, ma lontano dagli esempi del corso (pytest, `mocker.spy`)|Alternativa|
|D. Motore Python + API FastAPI + UI React|Coincide con le linee guida; motore testabile headless; contratto API netto tra le due persone|Due linguaggi|**Raccomandato**|

Framework frontend: React con dnd-kit, che gestisce il trascinamento anche al tocco su smartphone e tablet. Vue 3 o Svelte vanno ugualmente bene se il collega li conosce già.

### 1.2 Stack raccomandato

|**Livello**|**Scelta**|**Perché, nel gioco o per i criteri**|
|---|---|---|
|Linguaggio motore|Python 3.13: `dataclass(frozen=True, slots=True)`, `Enum`, `Protocol`, `ABC`|`Species` e `Move` immutabili; `PokemonType` come enum; hook degli effetti di stato come protocolli|
|Ambiente e dipendenze|uv con `pyproject.toml` + `uv.lock`|Stesso ambiente su Linux, macOS, Windows, in CI e nel container|
|API|FastAPI + Pydantic v2 + Uvicorn|Schemi tipizzati → OpenAPI → tipi TypeScript generati|
|Persistenza|SQLite dietro `RunRepository` (in memoria nei test)|Stato della run; insieme all'API vale il punto "Tecnologie"|
|UI|React + TypeScript strict + Vite; dnd-kit; CSS responsive mobile-first; Canvas per il replay|Store, box, schieramento, battaglia, ricompensa boss, usabili da desktop, tablet e smartphone|
|Lint, formattazione, tipi|ruff (lint, `ruff format`, regola `I` per gli import) + mypy --strict (scelta confermata); eslint + `tsc --noEmit`; pre-commit facoltativo|Regole sempre attive, warning corretti, type hint precisi su parametri e ritorni|
|Test|pytest, pytest-mock, pytest-cov (soglia 90%), pytest-bdd, pytest-playwright; hypothesis opzionale|Vedi 1.6|
|Agentic engineering|`AGENTS.md`, skill in `.agents/skills/`, workflow RPAC con un coding agent (Claude Code o equivalente)|Criterio da 4 punti, vedi 2.2|
|Agente nel gioco (opzionale)|SDK Python `mcp` (FastMCP)|Bilanciamento automatico, solo se avanza tempo|
|Container e rilascio|Docker multi-stage, buildx multi-architettura (amd64 + arm64), `compose.yaml`; immagine su ghcr.io; deploy online|Criteri "Docker e delivery" e "Cross-platform"|
|Cross-platform|CI su ubuntu, macos e windows; Playwright con profili smartphone e tablet|Criterio da 2 punti|

### 1.3 Vista d'insieme

**Il motore puro sta al centro: UI, API e agente lo usano senza duplicarlo**

```text
┌───────────────────────────────────────────────┐   ┌───────────────────────────────────────────┐
│ Browser: UI React responsive                  │   │ Client MCP (opzionale)                    │
│ Store, box e schieramento delle 6 posizioni   │   │ Claude Desktop, Claude Code o script SDK  │
│ Replay della battaglia dal log di eventi      │   │ Chiede simulazioni e propone patch        │
└───────────────────────────────────────────────┘   └───────────────────────────────────────────┘
                 ↓ REST JSON                                      ↓ protocollo MCP
┌───────────────────────────────────────────────┐   ┌───────────────────────────────────────────┐
│ API FastAPI                                   │   │ Server MCP (opzionale)                    │
│ Router REST e schemi Pydantic (contratti)     │   │ simulate_runs, tier_report, matchup       │
│ Valida l'input, serve la UI compilata         │   │ Bot euristici che giocano le run          │
└───────────────────────────────────────────────┘   └───────────────────────────────────────────┘
                       ↓                                     ↓ usa il motore senza HTTP
┌───────────────────────────────────────────────┐
│ RunService (casi d'uso)                       │
│ buy, sell, reroll, lineup, fight, reward      │
│ Aggiorna monete, vite, piani e merge          │
└───────────────────────────────────────────────┘
                       ↓                                                  ↓
┌───────────────────────────────────────────────────────────────────────────────────────────────┐
│ Motore di dominio puro                                                                        │
│ BattleEngine, DamageCalculator, TypeChart, StatusManager                                      │
│ Effetti di stato, BossSide, RunModifier, Shop, MergeService                                   │
│ Nessun I/O: riceve squadre e seed, restituisce BattleResult con gli eventi                    │
└───────────────────────────────────────────────────────────────────────────────────────────────┘
               ↕ RunRepository                               ↑ caricati e validati all'avvio
┌───────────────────────────────────────────────┐   ┌───────────────────────────────────────────┐
│ SQLite                                        │   │ Dati di gioco JSON                        │
│ RunRepository: stato salvato delle run        │   │ Specie, mosse, tipi, tier, economia, boss │
└───────────────────────────────────────────────┘   └───────────────────────────────────────────┘

Container Docker (amd64 + arm64): stessa immagine per sviluppo, CI e produzione
```

La UI e l'agente arrivano al motore per strade diverse (REST e MCP), ma usano lo stesso codice: una regola cambiata vale subito per il gioco, i test e le simulazioni.

### 1.4 Struttura del repository

Monorepo unico, separato per proprietario: `backend/src/poketower/domain` è di Dev A, `frontend/` e la configurazione Docker di Dev B. `AGENTS.md`, `.agents/skills/`, `Dockerfile`, `.dockerignore` e `compose.yaml` stanno nella root. I dati di gioco stanno in un file per specie, con nomi inglesi.

Stato al 20 dicembre 2026: le voci senza segno esistono già nel repo (`Poke-Tower_AutoBattler`, owner Gasspire); quelle con **(da fare)** sono previste; quelle con **(facoltativo)** si fanno solo se avanza tempo.

```
Poke-Tower_AutoBattler/
├── AGENTS.md                      # regole del progetto per il coding agent
├── README.md                      # per ora solo il titolo; installazione, avvio, screenshot, link online (da fare)
├── LICENSE
├── .gitignore                     # .vscode/ ignorata tranne launch.json; .claude/ ignorata
├── .agents/
│   └── skills/
│       ├── conventional-commits/SKILL.md
│       ├── tdd/SKILL.md
│       ├── refine-ticket/SKILL.md               (da fare)
│       ├── create-implementation-plan/SKILL.md  (da fare)
│       ├── execute-plan-tasks/SKILL.md          (da fare)
│       ├── self-review/SKILL.md                 (da fare)
│       ├── handover/SKILL.md                    (da fare)
│       ├── playwright-page-objects/SKILL.md     (da fare)
│       ├── add-species/SKILL.md                 (da fare)
│       └── add-status-effect/SKILL.md           (da fare)
├── .github/
│   ├── workflows/            ci.yml · e2e.yml (da fare) · docker-publish.yml (da fare) · release.yml (da fare)
│   ├── ISSUE_TEMPLATE/       (facoltativo)
│   ├── pull_request_template.md   (facoltativo)
│   └── CODEOWNERS                 (facoltativo)
├── .vscode/launch.json            (da fare; unico file di .vscode/ versionato)
├── Dockerfile · .dockerignore     (da fare, obbligatori)
├── compose.yaml                   (da fare) · compose.dev.yaml (facoltativo)
├── backend/
│   ├── pyproject.toml · uv.lock · .python-version · README.md
│   ├── src/poketower/
│   │   ├── __init__.py
│   │   ├── domain/                 # (da fare) puro: niente I/O, niente FastAPI
│   │   │   ├── elements.py         # PokemonType, TypeChart
│   │   │   ├── species.py          # Species, Move, Tier
│   │   │   ├── unit.py             # PokemonUnit (istanza posseduta)
│   │   │   ├── battle/             # engine, damage, sides, events, effects/
│   │   │   ├── run/                # Run, FloorPlan, Rewards, RunModifier
│   │   │   ├── shop/               # Shop, TierOdds, MergeService
│   │   │   └── ports.py            # RandomSource, RunRepository, DataCatalog
│   │   ├── application/            # (da fare) RunService: buy, sell, reroll, fight, choose_reward
│   │   ├── infrastructure/         # (da fare) SqliteRunRepository, JsonDataCatalog, SeededRandom
│   │   ├── api/                    # (da fare) router FastAPI, schemas.py (contratti), deps.py
│   │   └── agent/                  # (facoltativo) mcp_server.py, bots.py
│   ├── data/                       # (da fare)
│   │   ├── species/                # charmander.json, charmeleon.json, …
│   │   └── type_chart.json · moves.json · tier_odds.json · bosses.json · economy.json
│   ├── balance/simulate_shop.py    # (da fare) simulazione dell'economia
│   └── tests/
│       ├── test_smoke.py
│       ├── unit/ · contract/ · golden/ · integration/   (da fare)
│       └── e2e/                                         (da fare)
│           ├── features/           # Gherkin: run_start, merge, defeat, boss_reward
│           ├── steps/              # step definition pytest-bdd
│           └── pages/              # Page Object: store, lineup, battle, boss_reward
├── frontend/                       # (da fare, scheletro React obbligatorio)
│   ├── package.json · tsconfig.json · vite.config.ts
│   └── src/
│       ├── api/                    # client.ts, types.gen.ts (da OpenAPI), mock.ts
│       ├── components/             # PokemonCard, Slot, HpBar, ShopOffer
│       ├── screens/                # Store, Lineup, Battle, BossReward, GameOver
│       └── render/                 # battleReplay.ts
└── docs/
    ├── game-rules.md               # fonte di verità delle regole
    ├── game-design/                # roster, bosses, economy, type-chart, stats, moves
    ├── DEVLOG.md                   # privato di Andrea, mai committato (.git/info/exclude)
    ├── report.md                   # (da fare) relazione in inglese per la consegna
    └── adr/ · api.md · screenshots/   (da fare)
```

### 1.5 Containerizzazione con Docker

Un'unica immagine serve API e UI compilata, così Playwright testa esattamente ciò che viene pubblicato.

1. **Stage `frontend-build`** (`node:22-alpine`): `npm ci && npm run build` produce `dist/`.
2. **Stage `runtime`** (`python:3.13-slim` + uv): `uv sync --frozen --no-dev`; copia `src/`, `data/` e `dist/` in `/app/static`; utente non-root; `EXPOSE 8000`; `HEALTHCHECK` su `/api/health`; avvio con Uvicorn.
3. **`.dockerignore`**: esclude `.git/`, `.venv/`, `node_modules/`, `__pycache__/`, `test-results/`, `*.db`.
4. **`compose.yaml`** nella root, con due servizi: `app` (porta 8000, volume `runs-data` per SQLite) ed `e2e` (immagine ufficiale Playwright Python), che parte quando `app` è healthy ed esegue la suite BDD.
5. **`compose.dev.yaml`**: bind mount del codice, `uvicorn --reload`, Vite dev server sulla 5173 con proxy `/api`, debugpy sulla 5678.
6. **Multi-architettura:** `docker/setup-qemu-action` + `docker/setup-buildx-action` con `platforms: linux/amd64,linux/arm64`. La stessa immagine gira su PC x86, Mac con Apple Silicon e schede ARM.

### 1.6 Architettura dei test

Piramide: tanti test veloci sul motore, pochi E2E sui flussi che un giocatore percorre davvero. Ogni test segue Arrange-Act-Assert, con i tre blocchi commentati.

|**Livello**|**Cosa copre**|**Strumenti**|**Esempio nel gioco**|**Quando gira**|
|---|---|---|---|---|
|Unit dominio (circa 70%)|TypeChart, DamageCalculator, effetti di stato, TierOdds, MergeService, vite e monete della Run|pytest, `parametrize`, pytest-mock|Water Gun contro Charmander (Fire) = ×2; Electric contro Geodude (Rock/Ground) = 0 danni; Electric contro Gyarados (Water/Flying) = ×4|Ogni push, su 3 sistemi operativi|
|Contract (LSP)|La stessa suite su `TeamSide` e `BossSide`|pytest con fixture parametrizzate|Il boss risponde a `unit_at(slot)` per tutti e 6 gli slot|Ogni push|
|Property (opzionale)|Invarianti|hypothesis|HP mai negativi; monete mai sotto zero; battaglia finita entro il tick massimo|Ogni push|
|Golden replay|Regressioni del motore|JSON di eventi salvato|Battaglia con seed 42: log identico finché non si aggiorna lo snapshot di proposito|Ogni push|
|Integrazione API|Casi d'uso via HTTP|FastAPI `TestClient` + repository in memoria|`POST /buy` → `POST /battles` → monete aggiornate|Ogni push|
|E2E|4 flussi critici scritti in Gherkin su Page Object, in viewport desktop, tablet e smartphone|pytest-bdd, pytest-playwright, tracing|Vedi sotto|Ogni PR e ogni notte|

Copertura minima 90% sul codice Python, con la pipeline che fallisce sotto soglia (`--cov-fail-under=90`). Dalla misura si escludono solo i blocchi `if __name__ == "__main__"` e i `Protocol`, niente esclusioni di comodo.

Esempio di scenario BDD e del suo Page Object. I locator usano ruolo, etichetta o testo visibile, mai `data-testid`.

```gherkin
Feature: Evolution by merge
  Scenario: Two identical Pokémon evolve
    Given a new run with seed 42
    When I buy "Charmander" twice
    Then I see "Charmeleon" in my box
    And I do not see "Charmander" in my box
```

```python
class StorePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def buy(self, species: str) -> None:
        self.page.get_by_role("button", name=f"Buy {species}").click()

    def box_entry(self, species: str) -> Locator:
        return self.page.get_by_role("list", name="Box").get_by_text(species)
```

### 1.7 GitHub Actions

Pipeline semplice e sempre verde: ogni controllo che fallisce fa fallire il job.

|**Workflow**|**Trigger**|**Job**|**Blocca il merge**|
|---|---|---|---|
|`ci.yml`|push e pull_request|`lint` (ruff check, ruff format --check; eslint quando esiste `frontend/`) · `types` (mypy --strict; tsc quando esiste `frontend/`) · `test` su matrice ubuntu, macos, windows con copertura ≥ 90% · `build-frontend` (quando esiste `frontend/`)|Sì|
|`e2e.yml`|pull_request verso main, cron notturno|build con Compose → attesa healthcheck → pytest-bdd + Playwright su desktop, tablet e smartphone → upload delle trace come artifact|Sì|
|`docker-publish.yml`|push su main e tag|buildx multi-architettura → push su ghcr.io (`latest`, sha, versione)|No|
|`release.yml`|push di un tag `v*.*.*`|`gh release create --generate-notes` → deploy online (Render o Fly.io); il link va nel README|No|
|`balance.yml` (opzionale)|`workflow_dispatch`|simulazioni con i bot → report di bilanciamento come artifact|No|

Estratto di `ci.yml`, job dei test:

```yaml
test:
  strategy:
    matrix:
      os: [ubuntu-latest, macos-latest, windows-latest]
  runs-on: ${{ matrix.os }}
  steps:
    - uses: actions/checkout@v4
    - uses: astral-sh/setup-uv@v6
    - run: uv sync --locked
      working-directory: backend
    - run: uv run pytest
      working-directory: backend
```

La soglia sta in `pyproject.toml` (`addopts = "--cov=poketower --cov-report=term-missing --cov-fail-under=90"`), così vale uguale in locale e in CI.

## 2. Mappatura dei requisiti del corso sul gioco

Ogni argomento del corso ha un punto preciso del gioco in cui serve davvero. La sezione 2.5 verifica il piano contro i 12 criteri di valutazione del professore (27 punti).

### 2.1 I 9 requisiti, punto per punto

|**#**|**Requisito**|**Dove**|**Come, con esempio del gioco**|**Evidenza da mostrare**|
|---|---|---|---|---|
|1|Git|Tutto il repo|Un nuovo `data/species/pinsir.json` nasce untracked; modificato `type_chart.json` è modified; `git add -p` mette in staged solo il fix del moltiplicatore. `.gitignore` per `.venv/`, `__pycache__/`, `*.db`, `test-results/`. Branch brevi da `main`, rebase prima della PR, squash merge. `git bisect run uv run pytest tests/golden` per trovare il commit che ha cambiato una battaglia. Ogni commit in Conventional Commits e in inglese, controllato in CI|Storico pulito, tag `v0.1.0` e `v1.0.0`, una sessione di bisect documentata|
|2|GitHub, PR, Actions|`.github/`|Repo pubblico con topic `unict-sqpd` e `unict-sqpd-2026-2027`. Niente issue obbligatorie: ogni modifica ha il suo branch e la sua PR; template di issue e PR facoltativi. Protezione di `main` con 1 approvazione obbligatoria. Review con commenti veri, non solo approvazioni. Label `ai-assisted` sulle PR prodotte con l'agente|PR commentate, workflow verdi, nessuna PR aperta alla consegna|
|3|Python, tipi, ambienti, OOP|`domain/`, `pyproject.toml`|`class PokemonType(Enum)`; `@dataclass(frozen=True, slots=True) class Move(name: str, type: PokemonType, category: MoveCategory)` (la potenza dipende dal tier, non dalla mossa); `Protocol` per `RandomSource` e per gli hook degli effetti di stato; `ABC Combatant`. Type hint su ogni parametro e valore di ritorno. Ambiente isolato con uv e lockfile. Nomi di specie e mosse in inglese (Water Gun, Water Pulse, Hydro Pump)|Type checker a zero errori, nessun `type: ignore`|
|4|Unit test, mock, patch, spy|`tests/unit`|Arrange-Act-Assert in ogni test. `parametrize` sulla matrice dei tipi (×2, ×0.5, ×0). Mock: un `RandomSource` finto con `chance()` sempre vero forza la paralisi di Pikachu quando il modificatore "Electric: paralisi" è attivo. Patch: `mocker.patch.object(tier_odds, "roll", return_value=Tier.T3)` per lo store dopo il primo boss. Spy: `mocker.spy(DamageCalculator, "compute")` verifica che un Pokémon paralizzato non attacchi per 15 tick|Copertura ≥ 90% bloccante in CI|
|5|E2E con Playwright|`tests/e2e`|Quattro flussi in Gherkin (BDD) su Page Object, con seed fisso e animazioni disattivate (`?seed=42&fast=1`): (a) nuova run → acquisto → schieramento → vittoria; (b) due Charmander → Charmeleon; (c) sconfitta → da 3 a 2 vite e monete ridotte (importo da tarare); (d) piano 10 → boss → ricompensa. Locator per ruolo, etichetta o testo. Ogni flusso gira anche con viewport smartphone e tablet|Trace scaricabili dagli artifact della CI|
|6|SOLID e Clean Code|`domain/battle`, `domain/shop`|Vedi 2.4. File piccoli divisi per scopo, funzioni sotto 20 righe, niente duplicazioni, costanti di bilanciamento in `economy.json`|ADR in `docs/adr/`|
|7|CI/CD, debug, analisi statica|`.github/`, `.vscode/`|CI della sezione 1.7 partendo dalla pipeline di qd-starter-pack, su 3 sistemi operativi. `launch.json` (unico file di `.vscode/` versionato) con "API (uvicorn --reload)", "pytest file corrente", "Attach al container (debugpy :5678)". Breakpoint condizionale in `DamageCalculator.compute` con `tick == 120`. `PWDEBUG=1` per Playwright|Badge CI, screenshot di una sessione di debug nella relazione|
|8|Docker|Root del repo|Immagine multi-stage e multi-architettura, `.dockerignore`, `compose.yaml`; pubblicata su ghcr.io a ogni merge su `main`|`docker compose up` funziona su un PC pulito|
|9|Agent AI e MCP|`AGENTS.md`, `.agents/skills/`; opzionale `agent/`|Il criterio valutato è lo sviluppo con coding agent: vedi 2.2. L'agente MCP nel gioco è un'aggiunta opzionale: vedi 2.3|`AGENTS.md`, skill, PR `ai-assisted` revisionate|

### 2.2 Agentic engineering: come sviluppate con il coding agent

Il professore valuta il modo in cui usate il coding agent, non un agente dentro il gioco: 4 punti su 27. Servono tre cose presenti dal primo giorno.

**`AGENTS.md` nella root**, in inglese, con:

- panoramica del gioco e mappa delle cartelle, con chi possiede cosa;
- comandi: test, lint, type check, build del frontend, `docker compose up`;
- regole: tutto in inglese; type hint ovunque; niente `random` globale nel dominio; niente `# noqa` o `type: ignore` senza motivazione; test Arrange-Act-Assert; copertura ≥ 90%; Conventional Commits; mai push diretto su `main`;
- confini: l'agente non esegue mai `git add`, `git commit` o `git push` (commit e PR li fanno solo Andrea e Davide); non modifica `api/schemas.py` senza una PR `contract-change` e non abbassa le soglie della CI;
- sezione breve **"Workflow (RPAC)"**: le quattro fasi e la skill di ciascuna (sotto);
- sezione breve **"Definition of Done"**: test verdi, copertura ≥ 90%, `ruff check`, `ruff format --check` e `mypy` puliti.

**Skill in `.agents/skills/`**, una per istruzione ricorrente:

|**Skill**|**Quando si usa**|**Cosa produce**|
|---|---|---|
|`conventional-commits` (già nel repo)|Serve un messaggio di commit|Messaggio Conventional Commit da copiare; non esegue mai `git commit`. Tipi: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, più `build` (dipendenze e build), `ci` (pipeline), `perf` (prestazioni)|
|`tdd` (già nel repo)|Logica di gioco nuova o modificata|Ciclo red-green-refactor: test AAA in `backend/tests/` prima del codice|
|`refine-ticket`|Refine di RPAC|Task chiarito con criteri di accettazione verificabili|
|`create-implementation-plan`|Plan di RPAC|Piano con file da toccare, test da scrivere e rischi, da approvare prima del codice|
|`execute-plan-tasks`|Act di RPAC|Implementazione del piano un passo alla volta, con i test (usa `tdd`)|
|`self-review`|Consolidate, prima della PR|Controllo del diff contro `AGENTS.md` e Definition of Done|
|`handover`|Consolidate, fine sessione|Riepilogo per l'altro componente e aggiornamenti proposti ad `AGENTS.md` o alle skill|
|`playwright-page-objects`|Nuovo flusso utente E2E|File `.feature`, step pytest-bdd, metodi del Page Object con locator per ruolo, etichetta o testo|
|`add-species`|Nuovo Pokémon o evoluzione|JSON in `data/species/`, test parametrizzato su tier e catena evolutiva|
|`add-status-effect`|Nuovo effetto di stato sbloccabile per tipo|Classe che implementa solo gli hook necessari, registrazione tramite `RunModifier`, unit test con `FixedRandom` e spy|

**Workflow RPAC su ogni task:**

1. **Refine** (`refine-ticket`): sviluppatore e agente chiariscono il task fino a criteri di accettazione verificabili, scritti poi nella descrizione della PR. Esempio: "con seed 7 la bruciatura infligge 3 tick da 4 HP".
2. **Plan** (`create-implementation-plan`): l'agente propone file da toccare, test da scrivere e rischi; lo sviluppatore approva o corregge prima di qualsiasi codice. Il piano finisce nella descrizione della PR.
3. **Act** (`execute-plan-tasks`, `tdd`): l'agente scrive codice e test nel working tree del branch dedicato; lo sviluppatore rivede, fa lui `git add`, `git commit` e `git push` (messaggio suggerito da `conventional-commits`) e apre la PR. La CI deve essere verde.
4. **Consolidate** (`self-review`, `handover`): l'altro componente fa review con commenti; ciò che si è imparato aggiorna `AGENTS.md` o una skill. Un errore ricorrente dell'agente diventa una regola.

Nessun output dell'AI arriva su `main` senza l'approvazione dell'altro componente, e l'agente non fa mai commit, push o PR. La descrizione della PR ha una sezione "AI usage" e la relazione finale riporta due o tre esempi concreti. Le fasi RPAC sono descritte qui secondo il loro nome: verificate i dettagli sulla pagina linkata nelle linee guida.

### 2.3 Agente AI dentro il gioco (opzionale)

Non richiesto dalle linee guida: si fa solo se a metà dello sprint 4 il resto è completo. Arricchisce il punto "Tecnologie" e la relazione.

|**Caso**|**Cosa fa**|**Valore**|**Fattibilità**|
|---|---|---|---|
|**A. Bilanciamento via MCP**|Un server MCP espone il motore come tool; un client MCP simula migliaia di run e propone modifiche ai JSON delle specie|Alto|**Alta**: il motore è già puro e headless|
|B. Assistente in-game|Suggerisce acquisti e posizionamento|Medio|Media: chiave API a runtime, E2E da mockare|
|C. Generatore di boss|Un LLM propone boss validati dagli schemi Pydantic|Medio|Media: output da controllare sempre|

Se si fa, si sceglie A. Tool del server `poketower-sim`: `simulate_battle`, `simulate_runs`, `tier_report`, `type_matchup_matrix`, `propose_species_patch` (diff JSON validato, senza scrivere su disco). Le modifiche proposte passano da un branch `balance/` e da una PR revisionata come tutte le altre.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("poketower-sim")

@mcp.tool()
def simulate_runs(policy: str, runs: int = 500, seed: int = 0) -> RunStats:
    """Simulate full tower runs with a bot and return aggregate statistics."""
    bot = BOTS[policy]
    return run_simulator.simulate(bot, runs=runs, rng=SeededRandom(seed))
```

### 2.4 SOLID applicato al combattimento

|**Principio**|**Dove**|**Applicazione concreta**|**Cosa evita**|
|---|---|---|---|
|**S**ingle Responsibility|`battle/`|`BattleEngine` orchestra i tick; `DamageCalculator` calcola il danno; `TypeChart` conosce solo i moltiplicatori; `StatusManager` gestisce paralisi e bruciature; `EventLog` registra|Un `Battle` da 600 righe che cambia per ogni nuova regola|
|**O**pen-Closed|`battle/effects/`|Ogni effetto di stato (`Burn`, `Paralyze`, `Poison`, `Freeze`, `Confuse`, `Sleep`) è una classe registrata in `STATUS_EFFECTS: dict[str, StatusEffect]`. Un `RunModifier` lo attiva per un tipo. Aggiungere un effetto significa un nuovo file e una riga di registrazione|`if pokemon_type == ...` sparsi nel loop|
|**L**iskov Substitution|`battle/sides.py`|`TeamSide` (6 Pokémon, barra HP condivisa) e `BossSide` (un'entità sui 6 slot, pool HP elevato) implementano `Combatant`: `unit_at(slot)`, `receive_damage(n)`, `is_defeated()`. La stessa suite di contract test gira su entrambi|Un boss che lancia eccezioni dove una squadra restituisce `None`|
|**I**nterface Segregation|`effects/`, `run/`|Hook separati: `OnBattleStart`, `OnAttack`, `OnTick`. `Paralyze` implementa solo `OnAttack`; `Burn` `OnAttack` + `OnTick`. I modificatori generici (+1 moneta, reroll scontato…) sono `RunModifier` che non vedono il motore|Classi costrette a implementare hook vuoti|
|**D**ependency Inversion|Tutto il dominio|Il motore dipende da `RandomSource` e `TypeChart`, `RunService` da `RunRepository`. In produzione `SeededRandom` e `SqliteRunRepository`; nei test `FixedRandom` e `InMemoryRunRepository`. FastAPI le inietta con `Depends`|`random.random()` dentro il motore: test non deterministici|

Evoluzioni e mosse stanno nei dati: Squirtle → Wartortle → Blastoise e Water Gun → Water Pulse → Hydro Pump (elenco completo in `docs/game-design/moves.md`). `MergeService` legge `evolves_to` e non contiene nomi di Pokémon.

```python
class OnAttack(Protocol):
    def on_attack(self, ctx: AttackContext) -> list[BattleEvent]: ...

class OnTick(Protocol):
    def on_tick(self, ctx: TickContext) -> list[BattleEvent]: ...

@dataclass(frozen=True, slots=True)
class Paralyze:  # implements OnAttack only
    chance: float = 0.25
    duration_ticks: int = 15

    def on_attack(self, ctx: AttackContext) -> list[BattleEvent]:
        if ctx.target is None or not ctx.rng.chance(self.chance):
            return []
        ctx.statuses.apply(ctx.target, Paralyzed(self.duration_ticks))
        return [StatusApplied(tick=ctx.tick, slot=ctx.slot, status="paralyzed")]
```

Regola di danno: quella della sezione 2.7. Non esistono passive per Pokémon o per mossa: gli **effetti di stato** (`Burn`, `Paralyze`, …) sono classi con i soli hook che servono (`OnAttack`, `OnTick`) e si attivano per tipo con un `RunModifier` scelto dopo un boss. Un modificatore deve quindi poter registrare hook nel motore, non solo cambiare numeri.

### 2.5 Copertura dei criteri di valutazione

Ogni criterio ha un punto del piano che lo soddisfa e una prova da mostrare alla presentazione.

|**Criterio**|**Punti**|**Dove nel piano**|**Prova da mostrare**|
|---|---|---|---|
|Git e collaborazione|4|2.1, 3.4|Commit conventional, PR commentate, regola su `main`, nulla lasciato a metà|
|Agentic engineering|4|2.2|`AGENTS.md`, skill in `.agents/skills/`, piani RPAC nelle PR, label `ai-assisted`|
|Unit test|3|1.6, 2.1|Copertura ≥ 90% bloccante, `parametrize`, AAA, mock e spy|
|Test E2E|3|1.6, 2.1|Gherkin + Page Object, locator per ruolo, eseguiti in CI|
|Pipeline|2|1.7|`ci.yml` verde; un controllo rotto la fa fallire|
|Lint e type check|2|1.2, 2.1|Zero warning, regole attive, type hint completi|
|Struttura e qualità del codice|2|1.4, 2.4|File piccoli, UI separata dalla logica, tutto in inglese|
|Docker e delivery|2|1.5, 1.7|Dockerfile, `.dockerignore`, `compose.yaml`, immagine su ghcr.io, release|
|Cross-platform|2|1.5, 1.7, 4.2|Matrice su 3 sistemi operativi, immagine amd64 + arm64, UI responsive con E2E mobile|
|Documentazione e facilità di prova|1|1.4|README con installazione, screenshot e link alla versione online|
|Tecnologie del progetto|1|1.2|FastAPI + SQLite (più MCP se fatto)|
|Relazione|1|1.4, 4.2|`docs/report.md` in inglese: architettura, scelte tecniche, criteri, uso degli agenti|

### 2.6 Roster, tier ed economia

Per l'esame il roster è un gruppo ristretto di Pokémon della prima generazione, definito qui sotto (55 forme nello store e 41 boss), con i loro tipi reali (anche doppi), su 5 tier. Tutti i 151 arrivano solo dopo l'esame, se ne varrà la pena: servono solo nuovi file JSON. I boss dei piani 10–40 si possono ottenere in squadra; Mewtwo e Mew restano solo boss. Le statistiche base arrivano da PokeAPI e vengono scalate a un totale fisso per tier.

**Tipi.** I 15 tipi della prima generazione: Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying, Psychic, Bug, Rock, Ghost, Dragon. Ogni specie ha i suoi tipi reali, anche doppi: contro un doppio tipo i moltiplicatori si moltiplicano (Electric contro Gyarados, Water/Flying = ×4). Tabella dei moltiplicatori moderna ristretta ai 15 tipi, senza gli errori della prima generazione (Ghost contro Psychic).

**Tier.** Il tier misura quanto è difficile ottenere un Pokémon e quanto è forte. Regola fissa: ogni evoluzione sale di almeno un tier. Linee a 2 stadi: la base sta un tier sotto la finale (T1 → T2 se la finale è media, T2 → T3 se è forte). Linee a 3 stadi: T1 → T2 → T3 o T4. Singoli: il tier con il totale più vicino al loro.

|**Tier**|**Totale statistiche (da tarare)**|**Store**|**Boss ottenuti**|
|---|---|---|---|
|T1|300|Bulbasaur, Charmander, Squirtle, Caterpie, Pidgey, Geodude, Gastly, Machop, Rattata, Zubat, Sandshrew, Mankey (12)|—|
|T2|400|Ivysaur, Charmeleon, Wartortle, Metapod, Pidgeotto, Graveler, Haunter, Machoke, Raticate, Golbat, Sandslash, Primeape, Pikachu, Vulpix, Ponyta, Seel, Voltorb, Magnemite, Exeggcute, Staryu, Tangela (21)|—|
|T3|480|Raichu, Ninetales, Rapidash, Dewgong, Electrode, Magneton, Exeggutor, Starmie, Butterfree, Pidgeot, Mr. Mime, Jynx, Scyther, Pinsir (14)|Piano 10; piano 20 fino al boss del piano 30|
|T4|530|Venusaur, Charizard, Blastoise, Golem, Gengar, Machamp, Aerodactyl, Lapras (8)|Piano 30; piano 20 dopo il boss del piano 30|
|T5|580|Solo forme ★★|Piano 40|
|—|—|—|Piano 50 (Mewtwo, Mew): non ottenibili|

**Soglie usate.** Sul totale originale (BST): T1 fino a circa 320, T2 da 330 a 440, T3 da 450 a 499, T4 da 500 in su; Golem (495) è in T4 per scelta. Casi limite da correggere con `stat_modifier` in fase di bilanciamento: Metapod (+95%), Caterpie (+54%), Vulpix (+34%).

**Roster dello store (27 voci, 55 forme).** Il tier di ogni forma è nella tabella dei tier.

|**Gruppo**|**Pokémon**|
|---|---|
|Linee a 3 stadi (8)|Bulbasaur, Charmander, Squirtle, Caterpie, Pidgey, Geodude, Gastly, Machop|
|Linee a 2 stadi (12)|Rattata, Pikachu, Vulpix, Zubat, Sandshrew, Mankey, Ponyta, Seel, Voltorb, Magnemite, Exeggcute, Staryu|
|Singoli (7)|Mr. Mime, Scyther, Pinsir, Lapras, Aerodactyl, Tangela, Jynx|

Presenze di tipo nello store, contando i doppi tipi: Flying 9, Water 8, Poison 8, Fire 7, Grass 6, Electric 6, Bug 5, Normal 5, Ground 5, Fighting 5, Psychic 5, Rock 4, Ghost 3, Ice 3.

**Esclusi (55).** Pre-evoluzioni dei boss (34): Weedle, Kakuna, Paras, Psyduck, Koffing, Grimer, Cubone, Diglett, Meowth, Spearow, Krabby, Growlithe, Poliwag, Poliwhirl, Slowpoke, Tentacool, Shellder, Eevee, Omanyte, Kabuto, Abra, Kadabra, Bellsprout, Weepinbell, Oddish, Gloom, Nidoran♀, Nidorina, Nidoran♂, Nidorino, Rhyhorn, Magikarp, Dratini, Dragonair. Assenti (21): Ekans, Arbok, Clefairy, Clefable, Jigglypuff, Wigglytuff, Venonat, Venomoth, Drowzee, Hypno, Farfetch'd, Doduo, Dodrio, Lickitung, Horsea, Seadra, Goldeen, Seaking, Chansey, Ditto, Porygon.

**Statistiche normalizzate.** Lo script di importazione scala le statistiche base al totale del tier. Il totale fisso fa da correttivo: chi è più forte del suo tier viene depotenziato (per esempio Golbat, Primeape, Sandslash, Exeggutor, Starmie), chi è più debole viene potenziato (per esempio Metapod, Caterpie, Vulpix, Pikachu, Butterfree). Tabella completa in `docs/game-design/stats.md`. Il profilo resta: Raticate rimane veloce e fragile, Golem lento e corazzato. Ritocchi ulteriori si fanno per specie nel JSON con un campo `stat_modifier` in percentuale.

**Merge.** Due copie uguali evolvono nello stadio successivo. Tre copie della stessa forma finale o senza evoluzione diventano una versione ★★ **shiny**, con il totale del tier successivo: un T2 ★★ vale un T3 (provvisorio: Tangela, Raticate, Golbat, Sandslash, Primeape), un T3 ★★ vale un T4, un T4 ★★ vale un T5. Lo shiny è reso con un filtro di colore o un'icona, senza sprite ufficiali.

**Fasi e sblocchi.** Né il merge né lo store possono produrre un tier più alto di quello della fase. Le copie pronte restano in panchina ed evolvono da sole appena battuto il boss che sblocca il loro tier. Anche con la massima fortuna, Charizard non arriva prima del piano 31: la fase 4 è quella delle evoluzioni, la fase 5 quella della disposizione.

|**Fase**|**Piani**|**Tier massimo**|**Sbloccato dal boss precedente**|
|---|---|---|---|
|1|1–10|T2|Squadra da 3|
|2|11–20|T3|+1 slot (4); finali delle linee a 2 stadi|
|3|21–30|T3|+1 slot (5); stadi intermedi nello store|
|4|31–40|T4|+1 slot (6); finali delle linee a 3 stadi; finali T3 nello store|
|5|41–50|T5 (★★)|Finali T4 e Lapras nello store|

**Squadra, riserve e store.** Si sceglie uno starter (Bulbasaur, Charmander o Squirtle) e si parte con 2 monete, cioè al massimo 2 dei 3 Pokémon T1 dello store. Le riserve sono 4: con la squadra da 6 fanno 10 Pokémon per i 14 tipi dello store (Dragon c'è solo tra i boss), e le copie identiche in attesa di merge occupano un solo posto. Lo store ha 3 slot, al massimo una copia per specie, refresh gratuito a ogni piano e reroll a 2 monete. Le entrate crescono con le fasi (tabella sotto), così anche a fine run ogni piano permette un reroll e un acquisto senza risparmiare per più piani.

|**Fase**|**T1**|**T2**|**T3**|**T4**|
|---|---|---|---|---|
|1 (piani 1–10)|70%|30%|0%|0%|
|2 (11–20)|50%|40%|10%|0%|
|3 (21–30)|35%|45%|20%|0%|
|4 (31–40)|25%|40%|35%|0%|
|5 (41–50)|10%|30%|35%|25%|

|**Fase**|**Monete a piano**|**Cosa permette un piano senza risparmiare**|
|---|---|---|
|1 (piani 1–10)|2|2 T1, oppure 1 T2, oppure 1 reroll|
|2–3 (11–30)|3|1 reroll + 1 T1, oppure 1 T2 + 1 T1|
|4 (31–40)|4|1 reroll + 1 T2, oppure 1 stadio intermedio|
|5 (41–50)|5|1 reroll + un Pokémon da 3; una forma finale in 2 piani|
|Boss|+5|Il piano dello sblocco ha sempre budget|

In tutto circa 190 monete a run. Il ★★ richiede 3 copie della forma finale: con 2 copie e queste entrate quasi tutta la collezione diventerebbe T5 entro il piano 50.

> **Da rifare.** La simulazione qui sotto è stata fatta sul vecchio roster a 9 tipi e 50 forme: va ripetuta con il roster attuale (55 forme, 15 tipi, doppi tipi) prima di confermare entrate e costo del ★★.

**Economia verificata anche sul giocatore medio (roster vecchio).** Lo script `balance/simulate_shop.py` simula due profili: l'esperto, che non spreca monete, e il giocatore medio, che fa reroll per gusto anche restando a zero, salta copie utili e compra d'impulso. Gli sblocchi decidono quando arrivano le forme finali, il numero di copie quante linee sono complete al piano 40: con il merge a 2 le linee finali sono 7,8 su 8, con il merge a 3 solo 5,7.

|**Economia (squadra 6 + 4 riserve)**|**Giocatore**|**Linee finali al piano 40**|**Run con almeno 6 finali**|**★★ al piano 50**|
|---|---|---|---|---|
|2 fisse, boss +3, ★★ con 2 copie|Medio|7,3 su 10|93%|1,9|
|**2-3-3-4-5, boss +5, ★★ con 3 copie**|Esperto|9,8 su 10|100%|4,4|
|**2-3-3-4-5, boss +5, ★★ con 3 copie**|Medio|8,9 su 10|100%|1,9|

Con l'economia scelta anche il giocatore medio arriva alla fase 5 con la squadra completa; l'esperto si distingue nei ★★ e nella copertura dei tipi. Un reroll gratis a piano e uno slot sempre utile nello store sono stati testati e scartati: annullano la differenza tra i due profili.

**Aiuti UI per il giocatore medio (Dev B).** Non cambiano il bilanciamento, riducono gli sprechi:

- progresso del merge sulle carte dello store ("Charmander 1/2") e Pokémon utili evidenziati;
- pulsante "blocca store" gratuito, per tenere l'offerta al piano successivo;
- costo del reroll sempre visibile, con un avviso se dopo il reroll non resta il prezzo di un T1;
- anteprima dello sblocco prima del boss ("dopo il boss: Charmeleon ×2 → Charizard").

**Boss ottenuti e sblocchi.** Il boss del piano 10 entra come T3. Quello del piano 20 entra come T3 e sale a T4 dopo il boss del piano 30. Quelli dei piani 30 e 40 entrano come T4 e T5. Nessun boss supera mai il tier massimo della fase in cui arriva.

**Prezzi nello store.**

|**Forma**|**Prezzo (monete)**|
|---|---|
|Base T1|1|
|Base T2|2|
|T2 senza evoluzione (Tangela)|3|
|T3 senza evoluzione (Mr. Mime, Scyther, Pinsir, Jynx)|6|
|T4 senza evoluzione (Lapras, Aerodactyl)|8|
|Stadio evoluto|Doppio del costo con il merge (sotto)|
|T5|Non si compra: solo merge ★★ o boss del piano 40|

**Evoluzioni anche nello store.** Gli stadi evoluti non si ottengono solo con il merge: ai piani alti compaiono anche nello store. Il prezzo è il doppio di quanto costano le copie base necessarie per arrivarci con il merge. Il merge resta sempre la via più economica, lo store fa risparmiare tempo e copie, non monete.

|**Stadio (esempio)**|**Costo con il merge**|**Compare nello store**|**Prezzo nello store**|
|---|---|---|---|
|Stadio 1 (Charmander)|—|Dal piano 1|1|
|Stadio intermedio (Charmeleon)|2 copie base = 2|Dal piano 21|4|
|Finale di linea a 2 stadi (Ninetales)|2 copie base T2 = 4|Dal piano 31|8|
|Finale di linea a 3 stadi (Charizard)|4 copie base = 4|Dal piano 41|8|

Nei dati ogni specie ha i piani in cui può comparire nello store. Il prezzo non si scrive a mano: `Shop` lo calcola come 2 × (costo della forma base × copie necessarie), quindi vale per tutte le linee e per i tier più costosi.

**Boss.** In battaglia hanno statistiche fissate a mano e scalate in base al piano, non prese da PokéAPI. Una volta battuti, quelli dei piani 10–40 si possono ottenere in squadra ed entrano con le statistiche del loro tier, non con quelle del combattimento. Dragonite sta al piano 40 perché è il più forte del pool (BST circa 600): ottenuto al piano 10 romperebbe la run.

|**Piano**|**Pool (1 boss per run; "/" = alternative che si escludono)**|
|---|---|
|10|Beedrill, Parasect, Golduck, Weezing / Muk, Hitmonlee / Hitmonchan, Onix, Marowak / Dugtrio, Persian, Fearow, Kingler|
|20|Arcanine, Poliwrath, Slowbro, Tentacruel, Cloyster, Electabuzz / Magmar, Vaporeon / Jolteon / Flareon, Kangaskhan / Tauros, Omastar / Kabutops|
|30|Alakazam, Victreebel / Vileplume, Nidoqueen / Nidoking, Rhydon, Gyarados, Snorlax|
|40|Articuno, Zapdos, Moltres, Dragonite|
|50|Mewtwo; Mew come alternativa rara|

In totale 41 boss: con i 55 dello store sono 96 Pokémon su 151.

**Da decidere**

- [ ] Tier dei 151 e casi speciali: Magikarp, Ditto, Eevee, linea di Dratini, leggendari
- [ ] Slot vuoto: dopo l'MVP valutare il bersaglio adiacente (si attacca il nemico più vicino)
- [ ] Elenco definitivo dei modificatori permanenti
- [ ] Probabilità di Mew al piano 50
- [ ] Rifare la simulazione dell'economia (`balance/simulate_shop.py`) sul roster attuale
- [ ] Confermare in playtest entrate e costo del ★★; interessi (+1 ogni 5 monete risparmiate, massimo +2) dopo l'MVP
- [ ] Prezzo di vendita e monete perse con una sconfitta (si perde una parte, importo da tarare)

### 2.7 Regole di combattimento e ricompense

Le sei coppie di slot combattono in parallelo e ogni danno scende dalla barra HP condivisa della squadra colpita. Il riferimento completo, in inglese, è `docs/game-rules.md`.

|**Regola**|**Decisione**|
|---|---|
|Visibilità|Il giocatore vede la squadra nemica, con gli slot, prima dello scontro|
|Scontri|Slot 1 contro slot 1 … slot 6 contro slot 6, tutti insieme su un orologio a tick comune|
|Velocità|Ogni Pokémon attacca con una cadenza propria: più Speed = intervallo in tick più breve. Nessun turno alternato|
|HP|Nessun KO individuale: vince chi porta a 0 la barra avversaria. Con lo slot di fronte vuoto il colpo va diretto sulla barra, con efficacia ×1 e contro la difesa media della squadra nemica|
|Mossa|Una per Pokémon, migliora con l'evoluzione; fisica (Attack/Defense) o speciale (Sp. Atk/Sp. Def)|
|Effetti di stato|Sbloccati come modificatori permanenti per tipo, per esempio "i Pokémon Fire hanno il X% di probabilità di bruciare". Le mosse non hanno effetti propri|
|Tempo scaduto|Al tick massimo vince la squadra con la percentuale di HP più alta; pareggio solo se le percentuali sono identiche|
|Sconfitta|−1 vita su 3 e meno monete (importo da tarare)|
|Ricompensa boss|Il boss sconfitto entra sempre in panchina; se è piena, il giocatore libera un Pokémon. In più si sceglie 1 di 3: +1 vita (non selezionabile con 3 vite), un effetto di stato per tipo, un modificatore generico (+1 riserva, store scontato, …)|

Formula del danno, semplificata da quella dei giochi (costante `k` da tarare):

```math
\text{danno} = \text{potenza} \times \frac{\text{Atk}}{\text{Def}} \times \text{STAB} \times \text{efficacia} \times k
```

STAB = 1,5 se la mossa ha uno dei tipi dell'attaccante, altrimenti 1. L'efficacia è il prodotto dei moltiplicatori contro i tipi del difensore.

**Mosse.** Ogni Pokémon ha una mossa diversa da tutti gli altri: 96 mosse per i 55 dello store e i 41 boss, elencate in `docs/game-design/moves.md` e in `data/moves.json`. La mossa dà nome, tipo (sempre uno dei tipi del Pokémon, quindi con STAB) e categoria (fisica se l'Attack supera lo Sp. Atk, altrimenti speciale). La potenza dipende dal tier: T1 40, T2 60, T3 80, T4 100, T5 120 (da tarare). Evolvendo il tier sale, quindi la mossa scala da sola.

**Modificatori permanenti (elenco iniziale).** +1 moneta a ogni piano; reroll a 1 moneta; +1 posto in panchina; +10% di danno a un tipo scelto; prima sconfitta della run senza perdita di monete; un effetto di stato per tipo, che vale anche per i doppi tipi (Fire bruciatura, Electric paralisi, Poison avvelenamento, Ice congelamento, Psychic confusione, Grass sonno).

## 3. Organizzazione del lavoro in due

Due ruoli con cartelle distinte e un contratto congelato in settimana 1: Dev A non tocca `frontend/`, Dev B non tocca `domain/`. Il voto è individuale e si decide alla presentazione, quindi ognuno deve saper spiegare tutto il progetto: per questo ogni sprint c'è almeno un task nell'area dell'altro, e ognuno revisiona tutte le PR dell'altro.

### 3.1 Ripartizione delle responsabilità

|**Area**|**Dev A — Motore & Agentic**|**Dev B — Piattaforma & UI**|
|---|---|---|
|Cartelle di proprietà|`domain/`, `data/`, `tests/unit`, `tests/contract`, `tests/golden`, `.agents/skills/`, `agent/` (opzionale)|`api/`, `application/`, `infrastructure/`, `frontend/`, `Dockerfile`, `compose.yaml`, `.github/`, `tests/integration`, `tests/e2e`|
|Meccaniche|Tipi e moltiplicatori, loop a tick, barra HP condivisa, effetti di stato, boss, evoluzioni, generatore avversari per piano|Store, box e schieramento in React; replay animato; ricompensa boss; schermate vite e game over; layout responsive e touch|
|Criteri del professore|Unit test (copertura, AAA, mock e spy), lint e tipi, SOLID, skill dell'agente|Pipeline, Docker e delivery, E2E con BDD e Page Object, cross-platform, README|
|Scambio per sprint (esempi)|S2: primo scenario BDD del merge; S4: job della matrice OS|S1: effetto `Burn` con i suoi unit test; S3: `RunModifier` di un boss|
|Condiviso, in pair|`AGENTS.md`, `api/schemas.py` (contratti), `pyproject.toml`, `docs/game-rules.md`, `docs/report.md`|Idem|

### 3.2 Contratti di interfaccia

Due confini, entrambi tipizzati. Si cambiano solo con una PR dedicata etichettata `contract-change` e approvata da entrambi.

**Confine 1 — motore ↔ servizi (Python).** Una funzione pura, nessuno stato nascosto:

```python
def simulate_battle(
    player: TeamSnapshot,
    enemy: TeamSnapshot | BossSnapshot,
    *,
    rng: RandomSource,
    modifiers: Sequence[RunModifier] = (),
    max_ticks: int = 600,
) -> BattleResult: ...

@dataclass(frozen=True, slots=True)
class BattleResult:
    winner: Side            # PLAYER, ENEMY or DRAW (tick limit reached with identical HP %)
    ticks: int
    player_hp_left: int
    enemy_hp_left: int
    events: tuple[BattleEvent, ...]   # Attack, StatusApplied, DotTick, SkippedTurn, BattleEnd
```

**Confine 2 — API ↔ UI (REST JSON).** Gli schemi Pydantic generano `openapi.json`; `openapi-typescript` produce `frontend/src/api/types.gen.ts`. Dev B lavora contro `mock.ts` finché l'endpoint reale non esiste.

|**Metodo e percorso**|**Scopo**|**Risposta**|
|---|---|---|
|`POST /api/runs`|Nuova run (seed opzionale)|`RunState`: piano 1, 3 vite, monete iniziali, store|
|`GET /api/runs/{id}`|Stato corrente|`RunState`|
|`POST /api/runs/{id}/shop/buy`|Compra l'offerta `index`|`RunState` (eventuale merge ed evoluzione già applicati)|
|`POST /api/runs/{id}/shop/reroll`|Nuove proposte a pagamento|`RunState`|
|`POST /api/runs/{id}/units/{uid}/sell`|Vendita con rimborso|`RunState`|
|`PUT /api/runs/{id}/lineup`|Posizioni 1–6 e box|`RunState`|
|`POST /api/runs/{id}/battles`|Combatte il piano corrente|`BattleOutcome`: `BattleResult` + monete + vite + prossima fase|
|`POST /api/runs/{id}/boss-reward`|Scelta 1 di 3 dopo un boss|`RunState`|
|`GET /api/health`|Healthcheck per Docker e CI|`{"status": "ok"}`|

### 3.3 Regole anti-conflitto

- Un file JSON per specie: aggiungere Pinsir e Raichu in parallelo non genera conflitti.
- `CODEOWNERS` (facoltativo) assegna in automatico la review al proprietario della cartella (la review dei code owner non è obbligatoria nella regola del professore, ma aiuta).
- File condivisi (`AGENTS.md`, `pyproject.toml`, `package.json`, `schemas.py`, workflow) solo in PR piccole e separate.
- Formattazione automatica (ruff format, prettier), anche in pre-commit se lo si attiva (facoltativo): nessun conflitto da spazi o virgole.
- Branch di vita massima 3 giorni; rebase su `main` ogni giorno di lavoro.

### 3.4 Workflow Git e GitHub

**Impostazione del repository (settimana 1):**

- Repo **pubblico**: la regola di protezione non funziona sui repo privati con account gratuito, e il repo deve comparire nel catalogo del corso.
- Topic `unict-sqpd` e `unict-sqpd-2026-2027`.
- Regola su `main` (Settings → Branches → Add rule): "Require a pull request before merging" con 1 approvazione. In più consigliamo di rendere obbligatori i check della CI.
- README, `AGENTS.md` e tutto il resto in inglese fin dal primo commit; template di issue e PR facoltativi.

**Modello di branching: GitHub Flow.** `main` è protetto e sempre rilasciabile; tutto passa da branch brevi e PR. Niente `develop`: con due persone aggiunge merge senza aggiungere sicurezza.

|**Prefisso del branch**|**Uso**|**Esempio**|
|---|---|---|
|`feat/`|Nuova funzionalità|`feat/burn-status-effect`|
|`fix/`|Correzione|`fix/reroll-cost-not-deducted`|
|`test/`|Solo test|`test/merge-bdd-scenario`|
|`balance/`|Modifiche ai dati di bilanciamento|`balance/raichu-power`|
|`chore/`, `ci/`, `docs/`|Configurazione, pipeline, documentazione|`ci/os-matrix`|

**Niente issue obbligatorie.** Ogni modifica ha un branch `<tipo>/<descrizione-breve>` (senza numero di issue) e una PR. Modifiche collegate vanno nello stesso branch; cose non collegate in branch separati. I criteri di accettazione della fase Refine stanno nella descrizione della PR. Issue e Project board restano facoltativi.

**Regole delle Pull Request.**

- Titolo in formato Conventional Commit, che diventa il messaggio dello squash merge. Anche i commit intermedi del branch seguono la convenzione (un controllo commitlint in CI è facoltativo).
- Commit, push e apertura della PR li fanno solo Andrea e Davide; l'agente suggerisce il messaggio con la skill `conventional-commits`.
- Massimo circa 400 righe modificate; oltre si divide.
- Merge solo con CI verde e approvazione dell'altro componente.
- Descrizione con checklist (template facoltativo): test aggiunti, copertura ≥ 90%, nessun warning, `docs/game-rules.md` aggiornato se cambia una regola, screenshot desktop e mobile per le modifiche UI, sezione "AI usage".
- Le PR prodotte con il coding agent hanno la label `ai-assisted` e il piano RPAC nella descrizione. Alla consegna nessuna PR aperta e nessun branch abbandonato.

**Code review reciproca.** Ogni PR riceve commenti scritti, non solo un'approvazione: il criterio da 4 punti chiede PR "revisionate e commentate". Chi revisiona controlla test che falliscono senza la modifica, nomi chiari in inglese, assenza di `random` globale nel motore, nessuna costante di bilanciamento nel codice. Commenti con prefisso `blocking:` o `nit:`.

**Conventional Commits**, in inglese. Tipi `feat`, `fix`, `test`, `refactor`, `docs`, `ci` (pipeline), `build` (dipendenze e build), `chore`, `perf` (prestazioni); scope `engine`, `effect`, `boss`, `shop`, `run`, `api`, `ui`, `agents`, `data`, `docker`.

```text
feat(effect): add burn damage-over-time status effect
fix(shop): deduct reroll cost before drawing new offers
test(e2e): add bdd scenario for evolution by merge
docs(agents): add add-species skill
ci: run unit tests on ubuntu, macos and windows
feat(boss)!: boss rewards apply as RunModifier

BREAKING CHANGE: RunState.modifiers replaces RunState.relics
```

**Cadenza.** Pianificazione di 30 minuti a inizio sprint, aggiornamento asincrono sulle PR, demo di 15 minuti a fine sprint con tag di versione. Nell'ultimo sprint, una prova della presentazione in cui ognuno spiega la parte dell'altro.

## 4. Roadmap e gestione dei tempi

Piano in 11 settimane a partire dall'approvazione del professore: fondamenta in 1 settimana, poi 5 sprint da 2 settimane. MVP giocabile a fine settimana 5, gameplay completo a fine settimana 7, consegna a fine settimana 11 con margine incluso.

### 4.0 Prima dello sprint 0

Le linee guida chiedono l'approvazione dell'idea prima di iniziare il progetto.

- [Email a stefano.borzi@unict.it](mailto:stefano.borzi@unict.it) con nome, cognome, matricola e username GitHub di entrambi, più l'idea del gioco descritta in dettaglio con le funzionalità.
- Attendere l'approvazione via email.
- Aprire nel repo del corso una issue analoga a quelle già presenti.
- Creare il repo pubblico con i topic `unict-sqpd` e `unict-sqpd-2026-2027` e attivare la regola su `main`.

### 4.1 Assunzioni

- 8 ore a settimana a testa, quindi 16 ore di team a settimana e circa 176 ore in totale.
- Roster: un gruppo ristretto di Pokémon della prima generazione (55 forme nello store e 41 boss, sezione 2.6) con i 15 tipi e i doppi tipi, i 151 solo dopo l'esame, 5 tier, 5 boss per run estratti da un pool (sezione 2.6).
- Si contano settimane lavorative: le vacanze di Natale spostano il calendario di 1–2 settimane. Le linee guida sono provvisorie: la tabella 2.5 va ricontrollata quando esce la versione definitiva.

### 4.2 Fasi e gate

**MVP giocabile a fine settimana 5 di 11**

|**S0** sett. 1|**S1** sett. 2-3|**S2** sett. 4-5|**S3** sett. 6-7|**S4** sett. 8-9|**S5** sett. 10-11|
|---|---|---|---|---|---|
|Fondamenta<br>Contratti v0<br>AGENTS.md e CI|Motore<br>Barra HP unica<br>Replay in UI|Torre e store<br>Merge, bruciatura e paralisi<br>Primi test BDD|Boss e ricompense<br>Effetti di stato per tipo<br>Roster completo, E2E in CI|E2E mobile<br>Bilanciamento<br>Release e deploy|Consolidamento<br>Bug e tuning<br>Relazione e demo|

◆ **MVP v0.1.0** fine sett. 5 · ◇ **Gameplay completo** fine sett. 7 · ◇ **Consegna v1.0.0** fine sett. 11

I gate sono di qualità, non di calendario: lo sprint successivo parte solo quando l'uscita verificabile in tabella è vera su `main` con CI verde.

|**Sprint**|**Settimane**|**Dev A — Motore & Agentic**|**Dev B — Piattaforma & UI**|**Uscita verificabile**|
|---|---|---|---|---|
|S0 Fondamenta|1|Schema dati Pydantic con nomi inglesi, `TypeChart` con 15 tipi e doppi tipi, 10 specie tier 1–2, `docs/game-rules.md`; `AGENTS.md` v1 in pair|Repo pubblico, topic, regola su `main`; uv, ruff, mypy --strict, pre-commit (facoltativo); `ci.yml` con job separati lint, mypy e test, soglia 90% e matrice su 3 sistemi operativi; Dockerfile e `.dockerignore`; scheletro React|Contratti v0 congelati; CI verde su 3 sistemi operativi; `AGENTS.md` con RPAC e Definition of Done; prime 2 skill (`conventional-commits`, `tdd`, già fatte)|
|S1 Motore|2–3|Loop a tick con cadenza d'attacco data dalla velocità, barra HP condivisa, scontri speculari in parallelo, mossa unica (fisica o speciale), `DamageCalculator`, `BattleEvent`, `RandomSource`, test golden; skill RPAC (`refine-ticket`, `create-implementation-plan`, `execute-plan-tasks`) e `add-species`|API `POST /runs` e `/battles`; schermate di schieramento e replay contro `mock.ts`, layout responsive di base|Battaglia 6 vs 6 riprodotta nel browser, anche in viewport smartphone|
|S2 Torre e store|4–5|`Run` (50 piani, 3 vite, monete perse con la sconfitta da tarare), `Shop` con tier e reroll, vendita, `MergeService`, generatore avversari, motore degli effetti di stato (bruciatura, paralisi) con i suoi test e la skill `add-status-effect`, primo blocco del roster|Store e box con dnd-kit (anche touch), SQLite, primi 2 scenari BDD con Page Object in `e2e.yml` (skill `playwright-page-objects`), `docker-publish.yml` su ghcr.io|**MVP `v0.1.0`**: 50 piani giocabili senza boss|
|S3 Gameplay completo|6–7|Boss ogni 10 piani (`BossSide`), boss sempre ottenuto e scelta 1 di 3 (+1 vita, effetto di stato, modificatore generico come `RunModifier`), tier migliori dopo ogni boss, effetti di stato come modificatori per tipo, roster completo (55 forme e 41 boss)|UI boss e ricompensa, scenari BDD di sconfitta e boss, `compose.yaml` con servizio E2E, immagine amd64 + arm64|Run completa da 1 a 50 con 5 boss|
|S4 Qualità e delivery|8–9|Bilanciamento con uno script di simulazione sui dati; aggiornamento di skill e `AGENTS.md` (Consolidate, skill `self-review` e `handover`); bozza della relazione (architettura e scelte); agente MCP solo se tutto è verde|E2E con profili tablet e smartphone, rifinitura touch; `release.yml` e deploy online; README con screenshot e link; configurazioni di debug VS Code|Cross-platform dimostrato; app online|
|S5 Consolidamento|10–11|Bug, tuning finale, relazione completa (criteri soddisfatti e uso degli agenti)|Bug, rifinitura UI, chiusura di PR e branch; prova della presentazione|**Consegna `v1.0.0`** e email al professore per fissare la presentazione|

### 4.3 MVP, gameplay completo, integrazioni avanzate

Gran parte dei criteri riguarda come lavorate dal primo commit: `AGENTS.md`, Conventional Commits, PR revisionate e CI non possono partire a metà progetto. Per questo stanno nell'MVP.

|**Funzionalità**|**Livello**|**Sprint**|
|---|---|---|
|Repo pubblico, topic, regola su `main`, Conventional Commits|MVP|S0|
|`AGENTS.md`, skill e ciclo RPAC su ogni task|MVP (continuo)|Da S0|
|CI con lint, formattazione, tipi, test, copertura ≥ 90%, matrice 3 sistemi operativi|MVP|S0|
|Dockerfile e `.dockerignore`|MVP|S0|
|Battaglia 6 vs 6 con barra HP condivisa e moltiplicatori di tipo|MVP|S1|
|Torre da 50 piani, 3 vite, monete perse con la sconfitta (da tarare)|MVP|S2|
|Store a tier, reroll, vendita, box, merge con evoluzione|MVP|S2|
|Motore degli effetti di stato (bruciatura, paralisi), primo blocco del roster|MVP|S2|
|Raid Boss ogni 10 piani e 3 ricompense|Gameplay completo|S3|
|Modificatori permanenti come ricompensa e tier migliori dopo ogni boss|Gameplay completo|S3|
|Effetti di stato come modificatori per tipo, roster completo (55 forme e 41 boss)|Gameplay completo|S3|
|Bilanciamento|Gameplay completo|S4–S5|
|E2E BDD + Page Object eseguiti in CI|Integrazione avanzata|S2–S3|
|Immagine multi-architettura su ghcr.io, `compose.yaml`|Integrazione avanzata|S2–S3|
|UI responsive testata su tablet e smartphone|Integrazione avanzata|S4|
|Release, deploy online, README con screenshot e link|Integrazione avanzata|S4|
|Relazione in inglese in `docs/report.md`|Consegna|S4–S5|
|Agente MCP di bilanciamento|Opzionale|S4|

### 4.4 Dipendenze critiche

1. **Approvazione del professore** blocca tutto. Contromisura: email questa settimana; nell'attesa si studiano le slide e si prepara in locale la bozza di `AGENTS.md`.
2. **Contratti v0 (S0)** bloccano UI e API. Contromisura: si scrivono in pair il primo giorno; la UI usa `mock.ts`.
3. **`AGENTS.md` e regola su `main` (S0)** vanno attivi prima della prima PR: le PR fatte prima non dimostrano il workflow.
4. **Determinismo (`RandomSource` + seed)** blocca test golden ed E2E stabili. Va fatto in S1 prima di qualsiasi effetto di stato con probabilità.
5. **Motore (S1)** blocca store e boss. Gli effetti di stato si aggiungono solo con il loop a tick stabile.
6. **`Run` e generatore avversari (S2)** bloccano i boss e la torre completa.
7. **Healthcheck e Compose (S3)** bloccano gli E2E completi in CI.
8. **Gameplay completo (S3)** blocca il bilanciamento: bilanciare prima dei boss significa rifarlo.

### 4.5 Rischi e contromisure

|**Rischio**|**Probabilità**|**Impatto**|**Contromisura**|**Segnale d'allarme**|
|---|---|---|---|---|
|Approvazione che tarda o chiede modifiche all'idea|Media|Alto|Email subito, idea descritta per funzionalità, MVP già ridotto e indicato come tale|Nessuna risposta dopo 2 settimane|
|Copertura sotto il 90%|Media|Alto (3 punti)|Logica tutta in Python e UI sottile; soglia bloccante dal primo giorno; test in ogni PR|Copertura che scende per due PR di fila|
|Scope eccessivo (151 specie, 15 tipi)|Alta|Alto|Roster ristretto per l'esame, i 151 dopo l'esame; effetti di stato come modificatori per tipo invece di passive per Pokémon|A metà S2 lo store non è giocabile|
|Battaglie non riproducibili|Media|Alto|Mai `random` globale nel motore; `RandomSource` iniettato; regola in `AGENTS.md`|Un test golden fallisce "a volte"|
|Test che passano su Linux e falliscono su Windows o macOS|Media|Medio|`pathlib`, `.gitattributes` per i fine riga, matrice attiva dal primo giorno|Job Windows rosso|
|Drag & drop scomodo al tocco|Media|Medio|dnd-kit con sensori touch; in alternativa tocca per scegliere e tocca per posizionare|Scenario BDD mobile instabile|
|E2E instabili per le animazioni|Media|Medio|Modalità `fast=1`, seed fisso, `expect` con attesa automatica, mai `sleep`|Un test passa solo al secondo tentativo|
|Output del coding agent accettato senza capirlo|Media|Alto|RPAC con piano approvato prima del codice; review con commenti; prova della presentazione incrociata|Uno dei due non sa spiegare un modulo|
|Bilanciamento rotto|Alta|Medio|Costanti nei JSON; script di simulazione; invarianti testati|Win rate di una specie sopra il 65%|
|Conflitti di merge|Media|Medio|Un file per specie, `CODEOWNERS`, PR piccole, rebase quotidiano|Più di un conflitto a settimana|
|Disponibilità part-time irregolare|Alta|Alto|Margine in S5; MVP prima di tutto; MCP opzionale da tagliare per primo|Meno di 12 ore di team per 2 settimane|
|Proprietà intellettuale Pokémon con repo obbligatoriamente pubblico|Media|Medio|Nessuno sprite o asset ufficiale nel repo; disclaimer "fan-made, non-commercial" nel README|Asset ufficiali in una PR|
|Linee guida definitive diverse da quelle provvisorie|Media|Medio|Ricontrollare la tabella 2.5 all'uscita della versione finale|Nuovo documento del professore|
