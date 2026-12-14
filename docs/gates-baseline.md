| GATE | OBBLIGATORIO | CONFIGURATO | STATO | COMANDO ESEGUITO | EXIT | NOTE |
|---|---|---|---|---|---|---|
| lint | si | SI | FALLITO | ruff check app tests | 1 | 0.0s |
| typecheck | si | SI | FALLITO | mypy app --ignore-missing-imports | 1 | 0.2s |
| unit | si | SI | SUPERATO | python -m pytest -q -m not integration tests/test_jwt_rbac.py tests/test_step2_tenant_isolation.py tests/test_step3_refresh_tokens.py tests/test_step4_rbac.py | 0 | 3.3s |
| integration | si | SI | SUPERATO | python -m pytest -q tests/test_integration.py | 0 | 27.2s |
| abuse | si | SI | SUPERATO | python -m pytest -q tests -k 401 or 403 or tampered or expired or wrong_password or wrong_tenant | 0 | 4.6s |
| e2e | no | NO (dichiarato) | SALTATO | - | - | solo API, nessun frontend |
| security_scan | si | SI | FALLITO | bandit -q -r app -ll | 1 | 0.4s |
| dependency_scan | si | SI | SUPERATO | pip-audit -r requirements.txt | 0 | 9.6s |
| secrets | si | SI | FALLITO | gitleaks detect --no-banner --redact | 1 | 0.2s |
| accessibility | no | NO | NON CONFIGURATO | - | - | descritto ma senza comando: NON conta come superato |
| build | si | SI | SUPERATO | python -m compileall -q app | 0 | 0.0s |
| smoke | si | SI | SUPERATO | python scripts/smoke.py | 0 | 1.3s |
| staging | si | MANUALE | NON VERIFICABILE | - | - | nessun ambiente di staging dichiarato |
| rollback | si | MANUALE | NON VERIFICABILE | - | - | procedura da provare e annotare in docs/runbook.md |
| migrations | si | SI | SUPERATO | python -m pytest -q tests/test_migrations.py | 0 | 6.6s |
| backup_restore | si | MANUALE | NON VERIFICABILE | - | - | restore di prova da eseguire e misurare (61 §1) |
| concurrency | no | NO | NON CONFIGURATO | - | - | descritto ma senza comando: NON conta come superato |
| load | no | NO | NON CONFIGURATO | - | - | descritto ma senza comando: NON conta come superato |
| authorization | si | SI | SUPERATO | python -m pytest -q tests/test_step2_tenant_isolation.py tests/test_step4_rbac.py | 0 | 1.2s |
| dast | si | NO (dichiarato) | SALTATO | - | - | scan ZAP da eseguire su staging (reference/ci/zap-baseline.yml): nessuno staging disponibile |

Comandi eseguiti ed esiti (con exit code): lint exit 1; typecheck exit 1; unit exit 0; integration exit 0; abuse exit 0; security_scan exit 1; dependency_scan exit 0; secrets exit 1; build exit 0; smoke exit 0; migrations exit 0; authorization exit 0
Esito complessivo: BLOCCO
