# SPEC — saas-auth (ricostruita dal codice)

> Adozione del kit (`kit/63_ADOZIONE_E_MANUTENZIONE.md` §1.3). Descrive cosa il sistema FA OGGI, letto dal codice, non cosa dovrebbe fare.
> Dove il codice e' ambiguo non si decide: si scrive la domanda in §10. Da aggiornare a ogni intervento evolutivo.

---

# SPEC — specifica di progetto [TEMPLATE]

> Diventa `SPEC.md` nel repo. Ogni riga vuota è una decisione che l'AI prenderà al posto tuo: se una sezione sembra ovvia, è quella che sbaglierà.
> Prima di scrivere codice: fai confermare la SPEC al cliente per iscritto («confermi che è questo?»).

## §0 — Identità

- **Nome / repo:**
- **Cliente e settore:** [serve anche per il tono visivo, §18]
- **Obiettivo in una frase:**
- **Profilo:** FULL / LIGHT — [motivo, `00` §2]
- **ROUTING:** [blocco da `02_PROJECT_ROUTER.md` §5]
- **Stato attuale:** [da zero / esiste già X]
- **Scadenza e vincoli:**

## §1 — Stack e ambiente

- **OS di sviluppo:** [es. Windows 11, macOS, Linux]
- **Linguaggi e versioni:** [es. Python 3.12, Node 22]
- **Framework e librerie:** [precise, oppure «proponi tu e motiva in una riga ciascuna»]
- **Database:**
- **Competenze backend attive (`48`):** [elenco scelto tra quelle della lista, con una riga di motivo ciascuna; le altre restano fuori]
- **Hosting e deploy previsti:** [dove gira davvero, regione dei dati]
- **Servizi esterni:** [API terze, email, storage, pagamenti]

## §2 — Modello dati

Per ogni entità: campi (tipo, obbligatorio, unico, default), relazioni, regole.
Dichiara per ogni campo lo scopo. Un campo senza scopo non esiste (minimizzazione, `46` §4).

- **Volumi attesi:**
- **Dato più critico da non perdere o corrompere:**

## §3 — Utenti e ruoli

- Chi accede, e come nascono gli account (auto-registrazione, invito, creazione da parte di un admin).
- Autenticazione: metodo, policy password, recupero password.
- Minori: i servizi sono aperti a under 14? Con quale consenso? (`46` §3)

## §4 — Permessi

| Risorsa / azione | Ruolo A | Ruolo B | Ruolo C |
|---|---|---|---|
| [es. vedere tutti i dati] | ✅ | solo i propri | ❌ |

Endpoint pubblici (senza autenticazione): elenco esplicito.

## §5 — Regole di dominio

- I «non si può fare» e i «quando succede X, allora Y».
- Calcoli: ogni formula esplicita (arrotondamenti, IVA, valute, fusi orari).
- Stati e transizioni: stato → evento → stato.

## §6 — Casi limite

Il cliente non li dirà mai spontaneamente. Decidili qui.

- Dato mancante, dato sporco o duplicato, sistema vuoto al primo accesso.
- Concorrenza: due utenti modificano lo stesso record, chi vince?
- Cancellazione: soft o definitiva, cosa succede ai dati collegati, tempi di conservazione e di cancellazione dai backup (`46` §9).
- Fusi orari, formati, limiti di upload e di paginazione.

## §7 — Multi-tenancy (solo se una istanza serve più clienti)

- Strategia di isolamento (colonna `tenant_id`, schema per tenant, istanza separata): decidila qui.
- Test obbligatorio: il tenant A non vede mai i dati del tenant B.

## §8 — Interfaccia (se c'è un frontend)

- Pagine o schermate, con cosa mostrano e dove portano.
- Schermata più usata. Flusso principale passo per passo.
- Lingue. Dispositivo prevalente. Target di accessibilità: WCAG 2.2 AA (`46` §8).

## §9 — Fuori scope

Ciò che NON è incluso, scritto esplicitamente.

## §10 — Domande aperte

Meglio una lista di domande che un buco riempito a caso.

## §11 — Deploy, operatività, continuità

- Hosting di produzione e chi ha le credenziali (hosting, dominio, servizi).
- Backup: cosa, quanto spesso, dove, chi verifica che siano ripristinabili.
- Monitoring: come si scopre che il sistema è giù prima del cliente, e chi riceve l'avviso.
- Rollback: come si torna indietro se un deploy va male.
- Servizi esterni critici: cosa succede se uno è irraggiungibile.
- Soglia di carico: utenti concorrenti attesi, e sopra quale soglia serve un load test (`30`, INFRASTRUTTURA).
- Obiettivi di servizio (SLO), runbook degli incidenti, manutenzione e aggiornamenti: `61`.
- Modello delle minacce: `60` (obbligatorio in FULL).

## §12 — Piani, quote, tenant (solo SAAS, vedi `32`)

Tenant, tabella piani e limiti, prova gratuita, superamento quote, cancellazione del tenant.

## §13 — Agente AI (solo AI-AGENT, vedi `35`)

Livello, strumenti (nome, scopo, rischio, ruoli, schema), azioni che richiedono approvazione e relative soglie, azioni vietate, memoria, fonti, budget, dataset di valutazione, kill switch (L3).

## §14 — Denaro (solo PAYMENT, vedi `34`)

Provider e modalità, Merchant of Record, modello di prezzo, politiche scritte (rimborsi, pagamenti falliti, cancellazione, prova), macchina a stati, esempi numerici confermati dal cliente, riconciliazione.

## §15 — E-commerce (solo ECOMMERCE, vedi `33`)

Cosa si vende, catalogo e varianti, giacenza, macchina a stati dell'ordine, spedizioni, resi, sconti, fiscalità (fuori dal codice).

## §16 — API e automazioni (solo API-AUTOMATION, vedi `36`)

Consumatori, autenticazione, versionamento, contratto (file OpenAPI), job e idempotenza, webhook in uscita.

## §17 — Dashboard (solo DASHBOARD, vedi `37`)

Per ogni KPI: nome, formula scritta, fonte, periodo, fuso, chi lo approva. Golden dataset. Accesso per ruolo. Esportazioni.

## §18 — Legale e design (sempre, con `46` e `47`)

- **Documenti:** privacy policy, cookie policy, termini e condizioni, condizioni di vendita se c'è vendita, recesso; chi li redige (un professionista, non l'AI).
- **Dati aziendali:** ragione sociale, P.IVA, sede, contatti, da mostrare in footer.
- **Consensi e tracciamento:** quali SDK e script di terzi esistono davvero, quali sono tecnici, quali richiedono consenso.
- **Tono visivo:** per il settore e il pubblico del cliente, scritto in una frase. Il design parte da qui, non dal gusto dello sviluppatore (`47`).
- **Licenze:** font e immagini previsti, con licenza e uso commerciale verificati (`46` §10).

---

## APPENDICE — Domande per la prima chiamata (30-60 minuti)

1. Quali decisioni prendi, o vorresti prendere, guardando questi dati o usando questo strumento?
2. Come fai oggi questa cosa? Fammi vedere (Excel, carta, WhatsApp…).
3. Chi altro lo userà? Tutti vedono tutto o ognuno la sua parte?
4. Cosa succede quando [caso limite plausibile per il suo settore]? Chiedine almeno tre.
5. Quanto spesso servono dati aggiornati? Fine giornata o tempo reale?
6. Cosa NON deve assolutamente succedere?
7. Cosa calcoli oggi a mano e ti ruba tempo?
8. Fra tre mesi, come capiamo che è stato un successo?
9. Chi si occupa di hosting, dominio e backup oggi, e dopo la consegna? Se il sito è giù domani, chi se ne accorge per primo?
10. Il sito o l'app raccoglie dati di persone? Usa strumenti di terzi (analytics, pubblicità, chat, video)? Vende online?
