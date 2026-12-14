# PROFILO: SaaS MULTI-TENANT [v3.0]

> Si aggiunge al CORE e a SPEC §7 (multi-tenancy). Attivalo quando più aziende usano la stessa installazione e c'è un piano, una quota o un abbonamento.
> Con pagamenti: anche `34`. Con legale: `46` (cancellazione del tenant, dati dei clienti). Se ogni cliente ha un'istanza separata, non è questo profilo.

## 1. Decisioni in SPEC (mai all'AI)
- **Isolamento** (SPEC §7): `tenant_id` su ogni tabella, schema per tenant, oppure istanza separata. Una scelta, motivata.
- **Cos'è il tenant:** azienda, workspace, team? Un utente può stare in più tenant? Chi crea e cancella?
- **Piani e limiti:** tabella con una riga per risorsa misurata e per funzione, colonne per ogni piano.
- **Prova gratuita:** durata e cosa succede alla scadenza.
- **Superamento quota:** blocco, avviso o addebito extra, per ogni risorsa.

## 2. Isolamento dei dati
- Ogni query è filtrata dal tenant derivato dalla sessione lato server, mai da un parametro del client.
- Meglio un meccanismo centrale (Row-Level Security o un livello di accesso che aggiunge sempre il filtro) che ricordarsi il filtro in ogni query.
- Cache, code, file, indici di ricerca, log e backup sono dati del tenant: chiavi e percorsi separati per tenant.
- Job in background: portano il tenant con sé e lo riapplicano.

## 3. Piani e quote
- Limiti e funzioni del piano si controllano **sul server**, a ogni richiesta rilevante.
- Il piano arriva dal database aggiornato da eventi verificati del provider di pagamento (`34` §5), mai dal client.
- Contatori di quota con incremento atomico e finestra temporale definita.
- Downgrade: i dati oltre il nuovo limite restano accessibili in sola lettura o nascosti, come da SPEC. Mai cancellati in silenzio.
- Sospensione: blocca l'uso, non cancella i dati.

## 4. Ciclo di vita
- Creazione del tenant atomica: tenant, primo amministratore e impostazioni insieme. Se un passo fallisce, nessuno stato a metà.
- Inviti con scadenza. Un utente rimosso perde subito l'accesso: sessioni revocate.
- Cancellazione del tenant: periodo di grazia dichiarato, poi cancellazione di dati, file e backup (`46` §9), provata su dati di prova.
- Esportazione dei dati del tenant prevista dal design.

## 5. Pannello di amministrazione della piattaforma
- Accesso separato, con MFA. Ogni azione amministrativa registrata (chi, cosa, quando, su quale tenant).
- «Impersonare» un utente, se previsto: visibile all'utente, limitato nel tempo, registrato.

## 6. Test
- Due tenant di prova: A non legge, modifica, elenca o esporta dati di B. Su ogni endpoint, coda, file e ricerca.
- `tenant_id`, piano o ruolo manipolati nel corpo della richiesta → ignorati.
- Quota esaurita → comportamento di SPEC, mai oltre il limite in silenzio.
- Downgrade con dati oltre il limite → nessuna perdita.
- Tenant sospeso → accesso bloccato, dati intatti. Cancellazione → dati spariti da database, file e backup di prova.
- Utente rimosso → sessioni non più valide.

## 7. Fuori da questo profilo
Fatturazione e denaro (`34`). Requisiti enterprise (SLA, audit, SSO, residenza dei dati): domande aperte in SPEC §10, non assunti.
