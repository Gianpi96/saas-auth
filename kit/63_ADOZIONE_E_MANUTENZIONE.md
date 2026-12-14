# ADOZIONE E MANUTENZIONE — progetti esistenti nel tempo [v3.2]

> Si attiva in automatico nel flusso di modifica (`--flow modifica`) e con `vibe.py adopt`.
> `01` dice come si fa UN intervento senza rompere nulla. Questo file dice come si porta il kit su un progetto che già esiste e come lo si mantiene per anni, intervento dopo intervento.
> Nato dall'analisi di 12 progetti reali (dicembre 2026): nessuno conservava SPEC, decisioni o configurazione dei gate nel repository; 9 su 12 creavano le tabelle all'avvio invece che con migrazioni; 9 su 10 progetti Python non fissavano le versioni delle dipendenze; nessuno impostava le intestazioni di sicurezza HTTP; nessuna CI controllava dipendenze, segreti o sicurezza del codice.

## 1. Adozione: portare il kit su un progetto esistente
Una volta per progetto, prima del primo intervento. Non si corregge niente in questa fase: si guarda e si scrive.

1. **`python vibe.py adopt <cartella> --type <tipo> [--profile FULL|LIGHT] [--grande]`** dalla cartella del kit. Crea i file del kit senza sovrascrivere quelli esistenti, propone i comandi dei gate, crea `docs/debito-tecnico.md` con i risultati dell'audit.
2. **Leggi i comandi proposti** (`python tools/run_gates.py --list`), correggili, poi esegui i gate e salva la baseline:
   `python vibe.py gates . --save-baseline docs/gates-baseline.json --report docs/gates-baseline.md`
3. **SPEC ricostruita dal codice** (`SPEC.md`, sezioni del template `10`): cosa fa oggi il sistema, ruoli e permessi, modello dati, regole di dominio, integrazioni. Scritta da ciò che il codice FA, non da ciò che dovrebbe fare. I dubbi vanno in §10 «Domande aperte». È lavoro per l'AI con revisione umana: «Leggi il codice e compila SPEC.md descrivendo il comportamento attuale. Dove il codice è ambiguo, non decidere: scrivi la domanda.»
4. **Modello delle minacce** (`60`) se il profilo è FULL. Sul codice esistente le minacce senza contromisura vanno nel debito (§5), non si correggono subito.
5. **Gate in CI** (`reference/ci/`): da questo momento ogni PR passa dai gate. I gate rossi preesistenti non bloccano il lavoro nuovo grazie alla baseline (§4), ma restano nel debito.
6. **Commit dei file del kit** (§3). Fine dell'adozione: il progetto è ripartibile da chiunque.

## 2. Tipi di intervento
Ogni intervento ha un tipo, scritto in `INTAKE.md` §0. Il tipo decide la prudenza.

| Tipo | Cos'è | In più rispetto a `01` |
|---|---|---|
| Correttivo | un bug | test che riproduce il bug, rosso prima e verde dopo |
| Evolutivo | una funzione nuova o cambiata | aggiornare SPEC e minacce prima del codice |
| Adeguativo | aggiornamento di dipendenze, linguaggio, framework, piattaforma | §6 |
| Preventivo | riduzione del debito (§5) | una voce di debito alla volta, con test prima |
| Urgente | produzione ferma o dati a rischio | `61` §4: si contiene prima, l'intervento vero segue con il flusso normale |

## 3. Continuità: cosa vive nel repository
Un intervento fatto bene ma non documentato costringe il prossimo a ricominciare da zero.
- **Si versionano sempre:** `SPEC.md` (aggiornata, descrive il sistema di OGGI), `CLAUDE.md`/`AGENTS.md`, `vibe.project.json`, `vibe.gates.json`, `docs/` (minacce, SLO, runbook, decisioni, debito, baseline, interventi).
- **Archivio degli interventi:** a fine intervento si COPIA `INTAKE.md` in `docs/interventi/AAAA-MM-GG-titolo.md`, con il report di fine intervento in fondo. Poi `INTAKE.md` torna al modello vuoto (`11`) **mantenendo il blocco ROUTING in cima**: è la configurazione del progetto e `vibe.py validate` la cerca lì.
- **SPEC viva:** un intervento evolutivo aggiorna `SPEC.md` nella stessa PR. Una SPEC che descrive il sistema di un anno fa è peggio di nessuna SPEC.
- **Mai segreti** in questi file: solo nomi di variabili, mai valori (`00` §3).
- `vibe.py validate` segnala i file del kit non tracciati da git.

## 4. Baseline e regressioni tra interventi
- `docs/gates-baseline.json` fotografa lo stato dei gate. Ogni intervento si confronta con lei: `python vibe.py gates . --baseline docs/gates-baseline.json`, e così anche la CI delle PR (`reference/ci/gates.yml` con `--baseline`). Un gate rosso già in baseline è PREESISTENTE (non blocca l'intervento, resta nel debito); un gate rosso nuovo è una regressione e blocca. La consegna (`vibe.py ready`) invece non usa la baseline: con debito rosso aperto il progetto non è PRONTO.
- Quando un intervento preventivo fa diventare verde un gate, si aggiorna la baseline nella stessa PR (`--save-baseline`). La baseline migliora e non peggiora mai: aggiornarla per nascondere un gate diventato rosso è un fallimento del lavoro (`44` §6).
- Il numero di test passati non scende tra un intervento e l'altro (`44` §6).

## 5. Registro del debito tecnico — `docs/debito-tecnico.md`
Ogni problema trovato e non risolto subito ha una riga. Ciò che non è scritto viene dimenticato.

```
| ID | Problema | Dove | Rischio | Origine | Decisione | Scadenza | Stato |
|----|----------|------|---------|---------|-----------|----------|-------|
| D1 | Tabelle create all'avvio (create_all), nessuna migrazione | app/main.py | alto | audit adozione | introdurre Alembic con migrazione iniziale | 2027-01-31 | APERTO |
| D2 | python-jose con vulnerabilità note senza correzione | pyproject.toml | alto | gate 8 | sostituire con PyJWT | 2026-12-31 | APERTO |
```

- **Rischio:** alto (sicurezza, dati, denaro), medio (affidabilità, manutenibilità), basso (stile, pulizia).
- **Origine:** audit, gate, minaccia senza contromisura, incidente, revisione.
- **Rischio alto senza scadenza non è ammesso.** Un rischio alto si chiude prima di qualunque intervento evolutivo sulla stessa area.
- Ogni intervento preventivo chiude una riga, con il test che lo dimostra.
- Rilettura del registro: mensile (`61` §6).

## 6. Aggiornamenti (interventi adeguativi)
- **Minori e patch:** dalle PR automatiche di Dependabot o Renovate (`reference/ci/dependabot.yml`), che passano dai gate. Nessuna PR automatica unita con i gate rossi.
- **Major di una libreria:** un intervento per libreria. Leggi le note di rilascio, elenca le rotture che toccano il progetto, aggiorna, gate completi, collaudo di modifica (`41`).
- **Linguaggio o framework (es. Python 3.11 → 3.13, Next 14 → 15):** intervento dedicato, mai insieme a una funzione nuova. Prima la CI con entrambe le versioni, poi lo switch, poi la rimozione della vecchia.
- **Dipendenze fissate:** lockfile sempre nel repository (`uv.lock`, `poetry.lock`, `requirements.txt` generato con hash, `package-lock.json`). Intervalli aperti come `>=` senza lockfile rendono il build di domani diverso da quello di oggi: nei 12 progetti analizzati era la norma.
- **Fine del supporto:** le date di fine supporto di linguaggio, framework e database stanno in `docs/slo.md` (`61` §6). Si pianifica l'aggiornamento almeno 3 mesi prima.

## 7. Problemi ricorrenti nei progetti fatti con l'AI
Trovati nei 12 progetti analizzati. In adozione e in ogni intervento sull'area, l'AI li cerca esplicitamente. `vibe.py audit` ne segnala la maggior parte.

| Problema | Regola | Come si cerca |
|---|---|---|
| Tabelle create all'avvio (`create_all`) invece che con migrazioni | `00` §5 | audit |
| Dipendenze senza versione fissata e senza lockfile | §6 | audit |
| Intestazioni di sicurezza HTTP assenti (CSP, X-Content-Type-Options, frame-ancestors) | `45` §4 | audit, gate 20 |
| CORS con `*`, a volte insieme alle credenziali | `45` §4 | audit |
| Librerie JWT con vulnerabilità note (es. python-jose) | `48` Auth | gate 8 |
| CI che esegue solo i test: niente dipendenze, segreti, sicurezza del codice | `44` §7 | lettura della CI |
| Valori d'esempio di chiavi nei README e nei test segnalati come segreti | `44` §4.5 | gate 9, eccezioni mirate |
| Nessun test sui permessi tra utenti (A legge i dati di B) | `00` §6 | gate 19 |

## 8. Verifica
- [ ] Adozione: baseline salvata, SPEC ricostruita, debito registrato, gate in CI, file del kit nel repository.
- [ ] Ogni intervento: tipo dichiarato, copia di INTAKE archiviata in `docs/interventi/` (INTAKE di nuovo vuoto con il ROUTING), SPEC aggiornata se evolutivo, nessuna regressione rispetto alla baseline.
- [ ] Nessun rischio alto nel debito oltre la sua scadenza.
