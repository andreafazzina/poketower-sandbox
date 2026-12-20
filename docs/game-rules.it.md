# PokéTower — Regole di gioco

> Versione italiana di `docs/game-rules.md`, solo per consultazione: in caso di differenze vale la versione inglese.
> I numeri segnati **(da tarare)** sono provvisori: stanno in `data/*.json` e si bilanciano nello sprint S4.
> Ultimo aggiornamento: 20 dicembre 2026.
> Dettagli: [roster](game-design/roster.it.md) · [boss](game-design/bosses.it.md) · [economia](game-design/economy.it.md) · [tabella dei tipi](game-design/type-chart.it.md) · [statistiche](game-design/stats.it.md) · [mosse](game-design/moves.it.md)

## 1. Panoramica

PokéTower è un autobattler per giocatore singolo. Il giocatore scala una torre di 50 piani con una squadra di massimo 6 Pokémon. Ogni piano è una battaglia 6 contro 6 che si svolge da sola. La run finisce quando il giocatore supera il piano 50 o perde tutte e 3 le vite.

## 2. Roster

- Per l'esame: un **gruppo ristretto di Pokémon della prima generazione**, 55 forme nello store (§2.1) e 41 boss (§5.1), ognuno con i suoi tipi reali (singoli o doppi).
- Tutti i 151 arrivano solo dopo l'esame, se ne varrà la pena. Per aggiungerli servono solo dati (`data/species/<nome>.json`, generati dallo script di importazione da PokéAPI).
- Nomi di specie e mosse in inglese.
- Nel repository non c'è nessuno sprite o asset ufficiale.

### 2.1 Roster dello store (27 voci, 55 forme)

| Gruppo | Pokémon (tipi) |
| --- | --- |
| Linee a 3 stadi (8) | Bulbasaur (Grass/Poison), Charmander (Fire; Charizard Fire/Flying), Squirtle (Water), Caterpie (Bug; Butterfree Bug/Flying), Pidgey (Normal/Flying), Geodude (Rock/Ground), Gastly (Ghost/Poison), Machop (Fighting) |
| Linee a 2 stadi (12) | Rattata (Normal), Pikachu (Electric), Vulpix (Fire), Zubat (Poison/Flying), Sandshrew (Ground), Mankey (Fighting), Ponyta (Fire), Seel (Water; Dewgong Water/Ice), Voltorb (Electric), Magnemite (Electric), Exeggcute (Grass/Psychic), Staryu (Water; Starmie Water/Psychic) |
| Singoli (7) | Mr. Mime (Psychic), Scyther (Bug/Flying), Pinsir (Bug), Lapras (Water/Ice), Aerodactyl (Rock/Flying), Tangela (Grass), Jynx (Ice/Psychic) |

Presenze di tipo nello store, contate per forma e includendo i doppi tipi: Flying 9, Water 8, Poison 8, Fire 7, Grass 6, Electric 6, Bug 5, Normal 5, Ground 5, Fighting 5, Psychic 5, Rock 4, Ghost 3, Ice 3.

Esclusi dal gioco (55): pre-evoluzioni dei boss (Weedle, Kakuna, Paras, Psyduck, Koffing, Grimer, Cubone, Diglett, Meowth, Spearow, Krabby, Growlithe, Poliwag, Poliwhirl, Slowpoke, Tentacool, Shellder, Eevee, Omanyte, Kabuto, Abra, Kadabra, Bellsprout, Weepinbell, Oddish, Gloom, Nidoran♀, Nidorina, Nidoran♂, Nidorino, Rhyhorn, Magikarp, Dratini, Dragonair) ed Ekans, Arbok, Clefairy, Clefable, Jigglypuff, Wigglytuff, Venonat, Venomoth, Drowzee, Hypno, Farfetch'd, Doduo, Dodrio, Lickitung, Horsea, Seadra, Goldeen, Seaking, Chansey, Ditto, Porygon.

I tipi Steel e Fairy non esistono: Magnemite e Magneton sono Electric, Mr. Mime è Psychic.

### 2.2 Tipi

I 15 tipi della prima generazione: Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying, Psychic, Bug, Rock, Ghost, Dragon.

- La tabella dei tipi è quella moderna ristretta a questi 15 tipi, senza gli errori della prima generazione (per esempio Ghost è superefficace contro Psychic).
- Contro un difensore con doppio tipo i moltiplicatori si moltiplicano: Electric contro Gyarados (Water/Flying) = 2 × 2 = **×4**; Grass contro Gyarados = 2 × 0,5 = **×1**.
- Valori di efficacia possibili: ×0, ×0,25, ×0,5, ×1, ×2, ×4.

### 2.3 Tier e statistiche

**Regole.**

- Ogni evoluzione sale di **almeno un tier**: un Pokémon non evolve mai nello stesso tier.
- Linee a 2 stadi: la base sta esattamente un tier sotto la finale (T1 → T2 se la finale è media, T2 → T3 se è forte).
- Linee a 3 stadi: T1 → T2 → T3 o T4, secondo la forza della finale.
- Singoli: il tier con il totale di statistiche più vicino al loro.
- Soglie indicative sul totale originale (BST): T1 fino a circa 320, T2 da 330 a 440, T3 da 450 a 499, T4 da 500 in su. Golem (495) è in T4 per scelta.

| Tier | Totale statistiche **(da tarare)** | Store | Boss ottenuti |
| --- | --- | --- | --- |
| T1 | 300 | Bulbasaur, Charmander, Squirtle, Caterpie, Pidgey, Geodude, Gastly, Machop, Rattata, Zubat, Sandshrew, Mankey (12) | — |
| T2 | 400 | Ivysaur, Charmeleon, Wartortle, Metapod, Pidgeotto, Graveler, Haunter, Machoke, Raticate, Golbat, Sandslash, Primeape, Pikachu, Vulpix, Ponyta, Seel, Voltorb, Magnemite, Exeggcute, Staryu, Tangela (21) | — |
| T3 | 480 | Raichu, Ninetales, Rapidash, Dewgong, Electrode, Magneton, Exeggutor, Starmie, Butterfree, Pidgeot, Mr. Mime, Jynx, Scyther, Pinsir (14) | Piano 10; piano 20 fino al boss del piano 30 |
| T4 | 530 | Venusaur, Charizard, Blastoise, Golem, Gengar, Machamp, Aerodactyl, Lapras (8) | Piano 30; piano 20 dopo il boss del piano 30 |
| T5 | 580 | Solo forme ★★ | Piano 40 |

Nessun boss supera mai il tier massimo della fase in cui viene ottenuto.

- Le statistiche base (HP, Attack, Defense, Sp. Atk, Sp. Def, Speed) arrivano da PokéAPI come **proporzioni** e vengono scalate al totale del tier. Il profilo resta: Raticate rimane veloce e fragile, Golem lento e corazzato.
- I ritocchi per singola specie usano il campo `stat_modifier` (in percentuale) nel JSON della specie.
- Mewtwo e Mew sono solo boss finali e non si possono mai ottenere.
- Correzioni estreme da sistemare con `stat_modifier` in fase di bilanciamento: Metapod (+95%), Caterpie (+54%), Vulpix (+34%).

## 3. Battaglia

### 3.1 Prima della battaglia

Il giocatore vede la squadra nemica, compreso quale Pokémon occupa quale slot, e può riordinare la propria formazione prima di iniziare.

### 3.2 Struttura

- Lo slot *n* combatte contro lo slot nemico *n* (1 contro 1, 2 contro 2 … 6 contro 6).
- Le sei coppie combattono **tutte insieme** su un orologio a tick comune. Non ci sono turni alternati.
- Ogni squadra ha una **barra HP condivisa**. Ogni colpo riduce la barra della squadra colpita. I singoli Pokémon non vanno mai KO.
- La battaglia finisce quando una barra arriva a 0: quella squadra perde.
- **Slot di fronte vuoto:** l'attaccante colpisce direttamente la barra nemica, con efficacia ×1, contro la Defense (o Sp. Def) media della squadra nemica. Più avanti si potrà passare a colpire lo slot nemico occupato più vicino.

### 3.3 Velocità e cadenza d'attacco

- Ogni Pokémon attacca con una cadenza propria: più alta è la Speed, più breve è l'intervallo tra un attacco e l'altro, misurato in tick.
- Esempio: un Pokémon che attacca ogni 8 tick colpisce più spesso di uno che attacca ogni 20. In un dato tick, di una coppia possono attaccare entrambi, uno solo o nessuno.
- La formula che trasforma la Speed in intervallo sta in `data/economy.json` **(da tarare)**.

### 3.4 Mosse

- Ogni Pokémon ha **una sola mossa**, e nessuna mossa è condivisa tra due Pokémon (96 mosse, elenco completo in [game-design/moves.it.md](game-design/moves.it.md)).
- Una mossa fornisce **nome, tipo e categoria**. Ogni mossa ha uno dei tipi di chi la usa, quindi gode sempre dello STAB.
- **La potenza dipende dal tier** di chi la usa, non dalla mossa: T1 40, T2 60, T3 80, T4 100, T5 120 **(da tarare)**. Evolvendo il tier sale, quindi la mossa cresce da sola; una forma ★★ usa la potenza del tier successivo.
- La mossa è **fisica** (Attack contro Defense) se l'Attack del Pokémon supera il suo Sp. Atk, altrimenti è **speciale** (Sp. Atk contro Sp. Def). A parità è speciale.
- I boss in battaglia usano una potenza fissata a mano insieme alle loro statistiche.
- Le mosse sono definite in `data/moves.json`.

### 3.5 Danno

```text
danno = potenza × (Atk / Def) × STAB × efficacia × k
```

- `Atk / Def`: Attack / Defense per le mosse fisiche, Sp. Atk / Sp. Def per quelle speciali.
- `STAB` = 1,5 se il tipo della mossa coincide con uno dei tipi dell'attaccante, altrimenti 1.
- `efficacia` = prodotto dei moltiplicatori contro ciascun tipo del difensore (§2.2).
- `k` = costante di scala globale **(da tarare)**.
- I modificatori della run (§5.3) si applicano in aggiunta.

### 3.6 Effetti di stato

- Le mosse **non hanno effetti di stato propri**.
- Gli effetti di stato si sbloccano **per tipo**, come modificatori permanenti scelti dopo un boss (§5.3). Per esempio: "i Pokémon Fire ora hanno l'X% di probabilità di bruciare".
- Un Pokémon con doppio tipo ottiene l'effetto se almeno uno dei suoi tipi è sbloccato.
- Il motore ha pochi effetti riutilizzabili (`Burn`, `Paralyze`, …), ognuno in una classe propria con i soli hook che gli servono (`OnAttack`, `OnTick`). È il modificatore a registrare questi hook nel motore.
- Probabilità e durate sono dati **(da tarare)**. Tutta la casualità passa dal `RandomSource` iniettato, mai dal `random` globale.

### 3.7 Tempo massimo

- Una battaglia dura al massimo `max_ticks` tick **(da tarare, di default 600)**.
- Se allo scadere del tempo entrambe le barre sono ancora sopra 0, vince la squadra con la **percentuale di HP residua più alta**.
- La battaglia finisce in pareggio solo se le due percentuali sono identiche.

## 4. Run

### 4.1 Torre e vite

- 50 piani, con un boss ogni 10 piani (10, 20, 30, 40, 50).
- Il giocatore parte con **3 vite** (massimo 3).
- All'inizio della run il giocatore sceglie uno starter: Bulbasaur, Charmander o Squirtle.
- Monete iniziali: 2 **(da tarare)**.
- **Sconfitta:** −1 vita e meno monete per quel piano **(da tarare)**. Con 0 vite la run finisce.

### 4.2 Squadra e panchina

- La squadra cresce con le fasi: 3 → 4 → 5 → 6 slot, sbloccati battendo i boss.
- 4 posti in panchina. Le copie identiche in attesa di merge occupano un solo posto.

### 4.3 Store ed economia

- 3 slot nello store, al massimo una copia per specie, refresh gratuito a ogni piano.
- Il reroll costa 2 monete **(da tarare)**. I Pokémon si possono vendere con un rimborso parziale **(da tarare)**.
- Monete per piano, probabilità dei tier per fase e prezzi stanno in `data/economy.json` e `data/tier_odds.json` **(da tarare)**.
- Nessuna fase può produrre un Pokémon sopra il suo tier massimo, né dallo store né dai merge.

### 4.4 Merge ed evoluzione

- **2 copie identiche** → evolvono nello stadio successivo.
- **3 copie identiche** di una forma finale (o di un Pokémon senza evoluzione) → una versione **★★ shiny**, con il totale di statistiche del tier successivo (T2 ★★ = T3, T3 ★★ = T4, T4 ★★ = T5).
- Lo shiny si mostra con un filtro di colore o un'icona, senza sprite ufficiali.
- Le copie pronte a evolvere ma bloccate dal tier massimo della fase aspettano in panchina ed evolvono da sole appena si batte il boss che sblocca il loro tier.

## 5. Boss

### 5.1 Battaglie

- Un boss occupa tutti e 6 gli slot nemici e ha una riserva di HP elevata. Le sue statistiche sono fissate a mano e scalate in base al piano (non prese da PokéAPI).
- A ogni run, per ogni piano, si estrae un boss dal pool di quel piano. Il simbolo "/" indica alternative che si escludono (se esce Jolteon, non possono uscire Vaporeon e Flareon).

| Piano | Pool |
| --- | --- |
| 10 | Beedrill, Parasect, Golduck, Weezing / Muk, Hitmonlee / Hitmonchan, Onix, Marowak / Dugtrio, Persian, Fearow, Kingler |
| 20 | Arcanine, Poliwrath, Slowbro, Tentacruel, Cloyster, Electabuzz / Magmar, Vaporeon / Jolteon / Flareon, Kangaskhan / Tauros, Omastar / Kabutops |
| 30 | Alakazam, Victreebel / Vileplume, Nidoqueen / Nidoking, Rhydon, Gyarados, Snorlax |
| 40 | Articuno, Zapdos, Moltres, Dragonite |
| 50 | Mewtwo; Mew come alternativa rara |

- In tutto 41 boss: insieme allo store, nel gioco ci sono 96 dei 151 Pokémon.
- Mewtwo e Mew non si possono mai ottenere.

### 5.2 Ricompensa

Dopo aver battuto un boss:

- **Il boss entra sempre nella panchina del giocatore** (con le statistiche del suo tier, non con quelle della battaglia). Se la panchina è piena, il giocatore libera un Pokémon per fargli posto.
- In più il giocatore sceglie **1 tra 3**:
  1. **+1 vita.** Non selezionabile se il giocatore ha già 3 vite.
  2. **Un effetto di stato** per un tipo (§5.3).
  3. **Un modificatore generico** (§5.3), per esempio +1 posto in panchina o store scontato.

### 5.3 Modificatori permanenti (elenco iniziale)

- +1 moneta a ogni piano
- Reroll a 1 moneta
- +1 posto in panchina
- +10% di danno per un tipo a scelta
- La prima sconfitta della run non costa monete
- Effetto di stato per un tipo (probabilità e durate **(da tarare)**):

| Tipo | Effetto |
| --- | --- |
| Fire | Bruciatura: danno nel tempo |
| Electric | Paralisi: salta attacchi per qualche tick |
| Poison | Avvelenamento: danno nel tempo, più forte della bruciatura |
| Ice | Congelamento: smette di attaccare per qualche tick |
| Psychic | Confusione: probabilità di colpire la propria barra |
| Grass | Sonno: non attacca finché non si sveglia |

## 6. Domande aperte

- [ ] Dopo l'MVP: con lo slot di fronte vuoto, colpire lo slot nemico occupato più vicino? (§3.2)
- [ ] Elenco definitivo dei modificatori permanenti (§5.3)
- [ ] Probabilità di Mew al piano 50
- [ ] Prezzo di vendita e monete perse con una sconfitta
- [ ] Monete per piano e costo del ★★, da confermare in playtest; interessi (+1 ogni 5 monete risparmiate, massimo +2) dopo l'MVP
