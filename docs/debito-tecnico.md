# Debito tecnico — saas-auth

> Metodo: `kit/63_ADOZIONE_E_MANUTENZIONE.md` §5. Un rischio alto senza scadenza non e' ammesso. Rilettura mensile.
> Origine: audit di adozione e baseline dei gate del 2026-12-14 (`docs/gates-baseline.md`). Le scadenze sono proposte: le conferma il proprietario del progetto.

| ID | Problema | Dove | Rischio | Origine | Decisione | Scadenza | Stato |
|----|----------|------|---------|---------|-----------|----------|-------|
| D1 | Tabelle dello schema public create all'avvio con `create_all`; nessuna migrazione versionata (alembic configurato ma senza `versions/`) | app/main.py | alto | audit + gate 15 | migrazione iniziale Alembic, `create_all` tolto dall'avvio | 2026-12-31 | CHIUSO 2026-12-14 — tests/test_migrations.py, docs/interventi/2026-12-14-migrazioni-schema-public.md |
| D2 | `create_all` crea anche `permissions` e `role_permissions` nello schema public, dove non devono stare (vivono negli schemi dei tenant). Il search_path dei tenant non include public, quindi oggi non sono usate | modelli in app/models/permission.py senza schema | medio | analisi intervento D1 | dopo D1 le nuove installazioni non le creano; sulle esistenti rimuoverle con una migrazione dedicata dopo averne verificato il contenuto (vuote?) | 2027-01-31 | APERTO |
| D3 | Tre query SQL costruite con f-string sul nome dello schema (bandit B608) | app/api/v1/endpoints/admin.py:86,159; roles.py:36 | medio | gate 7 | verificare che lo schema venga sempre da `safe_slug`/token firmato; se si', eccezione mirata `# nosec B608` con commento; altrimenti `quote_ident` | 2027-01-15 | APERTO |
| D4 | CORS `*` con `allow_credentials=True` quando DEBUG e' attivo | app/main.py | alto | audit | origini esplicite da variabile d'ambiente anche in debug (45 §4) | 2026-12-31 | APERTO |
| D5 | Nessuna intestazione di sicurezza HTTP (CSP, X-Content-Type-Options, frame-ancestors) | app/main.py | medio | audit | middleware di intestazioni + verifica con gate 20 | 2027-01-31 | APERTO |
| D6 | Dipendenze con `>=` e nessun lockfile: il build di domani non e' quello di oggi | requirements.txt | medio | audit | lockfile (`uv lock` o `pip-compile --generate-hashes`) | 2027-01-31 | APERTO |
| D7 | `.env.test` committato (valori di test, nessun segreto reale) e un JWT d'esempio nei test: gitleaks li segnala | .env.test, tests/test_integration.py:781 | basso | gate 9 | `.gitleaksignore` con le impronte dei due ritrovamenti (44 §4.5) | 2027-01-31 | APERTO |
| D8 | Lint: 145 problemi ruff (91 correggibili in automatico); typecheck: 8 errori mypy in 3 file | app, tests | basso | gate 1-2 | un intervento preventivo dedicato, dopo D1 | 2027-02-28 | APERTO |
| D9 | Nessun ambiente di staging, rollback e restore mai provati | — | alto | gate 13, 14, 16 | definire hosting e staging; provare rollback e restore e scriverli in docs/runbook.md | 2027-01-31 | APERTO |
