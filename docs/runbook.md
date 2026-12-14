# Runbook — saas-auth

> Formato e scenari minimi: `kit/61_PRODUZIONE_E_INCIDENTI.md` §3. Ogni procedura indica la data in cui e' stata provata, oppure NON PROVATA.

Contatti: [DA COMPILARE]
Accessi (link, mai password): [DA COMPILARE]

## Comandi base
- Versione in produzione: [DA COMPILARE]
- Log recenti: [DA COMPILARE]
- Rollback: [DA COMPILARE] — NON PROVATA
- Restore del backup: [DA COMPILARE] — NON PROVATA

## Migrazioni del database (schema public)
- Nuova installazione o aggiornamento: `alembic upgrade head` prima di avviare la nuova versione dell'app.
- **Database creato prima delle migrazioni** (tabelle create dall'app all'avvio, versioni fino al 2026-12-14). Provata il 2026-12-14 su una copia che riproduce il vecchio schema:
  1. Backup del database (e restore di prova, se non ne esiste uno recente).
  2. `alembic stamp 0001`: registra la versione senza eseguire nulla.
  3. `alembic check` → deve rispondere «No new upgrade operations detected». Se segnala differenze: fermarsi, non avviare l'app, analizzare (per tornare indietro: `alembic stamp base`, che toglie solo la registrazione della versione).
  4. `alembic upgrade head` → nessuna operazione; `alembic current` → `0001 (head)`.
  5. Le tabelle `public.permissions` e `public.role_permissions` lasciate dal vecchio avvio restano: non sono usate e non vanno toccate in questa fase (debito D2).
- Rollback di una migrazione: `alembic downgrade -1`, provato su database di test (tests/test_migrations.py). Sulla produzione SOLO con backup verificato e conferma per quella singola azione.

## Scenari
### Il sito non risponde
### Errori 5xx in aumento
### Un servizio esterno e' giu'
### Segreto esposto
1. Revoca subito la chiave. 2. Generane una nuova. 3. Rideploy. 4. Controlla l'uso della chiave nei log del fornitore.
### Sospetto accesso non autorizzato ai dati
