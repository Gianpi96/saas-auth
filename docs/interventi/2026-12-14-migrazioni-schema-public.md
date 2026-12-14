# Intervento 2026-12-14 — schema public dalle migrazioni (debito D1)

## §0 — Identità
- **Progetto / repo:** Gianpi96/saas-auth, branch `vibe-kit-adozione`
- **Tipo (`63` §2):** preventivo (debito D1)
- **Chi ha scritto il codice:** altro sviluppatore (generato con AI), letto per intero nell'area toccata
- **Moduli pertinenti all'area toccata:** `01`, `63`, `44`, `48` (PostgreSQL, migrazioni), `61` (runbook)
- **Urgenza e vincoli:** nessuna urgenza; nessuna produzione nota

## §1 — Stato del codice
- **Stack e versioni:** Python 3.12 in CI (3.13 in locale), FastAPI, SQLAlchemy async, PostgreSQL 16, Alembic
- **Come si avvia e si testa:** `alembic upgrade head`; `uvicorn app.main:app`; `pytest tests` con `TEST_DATABASE_URL`
- **Baseline:** `docs/gates-baseline.md` (2026-12-14): 8 gate superati, 5 falliti (lint, typecheck, security_scan, secrets, migrations), 3 manuali, dast saltato. Suite completa: 142 test, tutti verdi.
- **Ambiente disponibile:** PostgreSQL 16 locale di test
- **Produzione attiva?** Non nota. Per i database esistenti: procedura in `docs/runbook.md`.

## §2 — La modifica
- **Cosa deve cambiare:** lo schema public (`tenants`, `refresh_tokens`, tipo `tenant_plan_enum`) nasce da una migrazione Alembic versionata; l'avvio dell'app non crea piu' tabelle.
- **Dove:** `app/main.py` (lifespan), `alembic/env.py`, `alembic/versions/0001_schema_public_iniziale.py` (nuovo), `alembic/script.py.mako` (template standard, mancava)
- **Perche':** `00` §5 (schema solo tramite migrazioni). Con `create_all` le modifiche allo schema non sono tracciate e non si possono applicare o annullare in modo controllato.

## §3 — Cosa NON deve cambiare
- Struttura delle tabelle `tenants` e `refresh_tokens`: identica (verificato con `compare_metadata` in `tests/test_migrations.py`).
- Tabelle degli schemi tenant: create da `tenant_service.py` come prima, non toccate.
- Test esistenti: tutti verdi come in baseline (la fixture di test continua a usare `create_all` sul database di test: fuori scope).
- API e comportamento degli endpoint: invariati.

## §4 — Mappa dei rischi
- **Chi dipende dalla zona:** avvio dell'app, CI (`.github/workflows/test.yml`), chiunque avvii il progetto in locale.
- **Danno peggiore:** un database esistente in cui qualcuno lancia `alembic upgrade head` → errore «table already exists» (nessuna perdita di dati: la migrazione si ferma). Mitigazione: procedura `stamp 0001` provata e scritta.
- **Rollback:** revert del commit; per lo schema `alembic downgrade base` (provato su database di test).
- **Test esistenti sull'area:** nessuno sulle migrazioni prima di questo intervento → scritti per primi.

## §5 — Fuori scope
- Tabelle orfane `public.permissions` e `public.role_permissions` sui database esistenti (debito D2).
- Fixture di test che usa `create_all` (resta, e' solo per il database di test).
- Gli altri gate rossi della baseline (debito D3-D8).

---

## Report di fine intervento
- Task/Intervento: preventivo D1 — schema public dalle migrazioni Alembic (questo file)
- Comandi eseguiti ed esiti (con exit code):
  - PRIMA: `python tools/run_gates.py --save-baseline docs/gates-baseline.json` → exit 1, BLOCCO (migrations FALLITO, exit 1)
  - test nuovi prima della correzione: `pytest tests/test_migrations.py` → exit 1, 4 falliti (upgrade crea solo alembic_version; avvio app crea le tabelle)
  - mutazione: rimosso un indice dalla migrazione → `test_schema_migrato_coincide_con_i_modelli` exit 1 (il test se ne accorge); ripristinato
  - DOPO: `pytest tests/test_migrations.py` → exit 0, 4 passati
  - DOPO: `pytest tests` → exit 0, 146 passati (142 della baseline + 4 nuovi)
  - DOPO: `python vibe.py gates . --baseline docs/gates-baseline.json` → migrations SUPERATO; nessun gate peggiorato; lint, typecheck, security_scan, secrets PREESISTENTI
  - procedura database esistente su copia del vecchio schema: `alembic stamp 0001` → ok; `alembic check` → «No new upgrade operations detected»; `alembic upgrade head` → nessuna operazione; `alembic current` → `0001 (head)`
- File toccati: app/main.py, alembic/env.py, alembic/script.py.mako (nuovo), alembic/versions/0001_schema_public_iniziale.py (nuovo), tests/test_migrations.py (nuovo), vibe.gates.json (gate migrations), README.md, docs/runbook.md, docs/debito-tecnico.md, docs/gates-baseline.*
- Controlli SALTATI e perché: staging, rollback e backup_restore (nessun ambiente, gate manuali); dast (nessuno staging). Lint, typecheck, security, segreti: rossi PREESISTENTI, nessun peggioramento.
- Cosa resta da collaudo umano: su ogni database esistente, la procedura di `docs/runbook.md` (backup, stamp, check) PRIMA di avviare questa versione; rilettura del diff.
- File kit letti: 01 (CLAUDE.md), 63_ADOZIONE_E_MANUTENZIONE.md, 44_QUALITY_GATES.md, 48_SKILLS_BACKEND.md, 61_PRODUZIONE_E_INCIDENTI.md

## Trovato durante l'intervento (in `docs/debito-tecnico.md`)
- `alembic/script.py.mako` mancava: nessuna migrazione poteva essere generata.
- Confronto dei tipi di Alembic: un ENUM in public riletto dal database perde lo schema e risultava come differenza; corretto con `compare_type` in `env.py`, altrimenti ogni `autogenerate` avrebbe prodotto una migrazione inutile.
- Tabelle orfane in public (D2).
