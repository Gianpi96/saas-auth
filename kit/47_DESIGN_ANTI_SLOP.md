# DESIGN — scelte su misura e pattern vietati [v3.0]

> Si attiva con il router (siti, landing, e-commerce, dashboard, SaaS) o con `--design`. Complementa la skill `frontend-design` già presente
> nell'ambiente (non modificata): quella dà il metodo, questo dà la lista di ciò che non si fa e le verifiche. Il brief e la SPEC §18 vincono
> su tutto: se chiedono esplicitamente uno di questi elementi, lo si usa.

## §1 — Metodo

1. **Brief → piano.** Prima di codificare: palette (4-6 colori con nome e valore esadecimale), tipografia (una o due famiglie con ruolo), layout (una frase più un wireframe testuale), tre o quattro principi.
2. **Piano → revisione.** Se il piano somiglia al default che useresti per qualsiasi progetto simile, cambialo e dichiara cosa e perché.
3. **Un solo punto memorabile** per pagina. Il resto è disciplinato. Se tutto è enfatizzato, niente lo è.
4. **Specchio di Chanel:** prima di consegnare, rimuovi un elemento decorativo.

Il vincolo non è «mai questi elementi», è «mai come default». Un elemento è ammesso solo se il brief o la SPEC lo chiedono, o se serve a capire qualcosa.

## §2 — Pattern vietati come default

**Tipografia e testo**
- Una sola parola in corsivo, grassetto o colore nel titolo.
- Etichette in maiuscolo spaziato sopra ogni titolo («eyebrow»). Etichette in più senza funzione.
- Numerazione 01 / 02 / 03 su sezioni o card, se il contenuto non è una sequenza.
- Metadati separati da punti («A · B · C»). Etichette nel formato «PAROLA — frammento».
- Freccia `→` in fondo a ogni link e bottone.
- Font di default o di moda: Instrument Serif, Inter o Roboto usati senza motivo. La scelta del font parte dal settore del cliente.
- Parole riempitive: «quiet», «real», «seamless», «effortless», «elevate», «unlock» quando non aggiungono informazione.
- Frasi di due parole in serie, come ritmo di default.

**Colore e superfici**
- Sfondo crema (vicino a `#F4F1EA`) con titoli serif e accento terracotta (vicino a `#D97757`).
- Nero tinto (`#0B0B0B`, `#111`) al posto del nero, o nero più verde acido o vermiglione come unico accento.
- Bordo laterale colorato su card o citazioni.
- Glow sfocati dietro l'hero, sfumature decorative, texture di rumore o dithering.

**Layout**
- Tutto dentro card con lo stesso raggio, la stessa ombra grigia e lo stesso padding, indipendentemente dal peso del contenuto.
- Tre card icona in fila con titolo e due righe di testo.
- Pillola («badge») sopra il titolo principale.
- Colonne stile giornale con filetti sottili e nessun raggio.

**Dati e contenuto**
- Statistiche inventate, arrotondate o senza fonte. Un numero senza fonte non va in pagina (vedi `46` §7).
- Testimonianze, recensioni, loghi di clienti non reali.
- Lorem ipsum o testo generico in consegna.

**Movimento**
- Sezioni che sfumano o salgono allo scroll, uguali per tutta la pagina.
- Animazione di ingresso su ogni card, hover animato su tutto.
- Dot verdi pulsanti come indicatore di «live» o «online» senza che lo stato sia reale.

## §3 — Qualità minima (sempre, anche senza design particolare)

- Responsive a 360, 768 e 1280 px, senza scroll orizzontale.
- Contrasto WCAG AA, focus da tastiera visibile, `prefers-reduced-motion` rispettato (`46` §8).
- Un solo H1 per pagina, titoli in ordine logico.
- Colori e misure solo dai token (un file). Nessun esadecimale sparso nei componenti.
- Stati progettati: caricamento, vuoto (con invito all'azione), errore (con cosa fare), successo, disabilitato.
- Font: massimo due famiglie, con licenza verificata (`46` §10).

## §4 — Scrittura dell'interfaccia

- Dal punto di vista dell'utente: «Gestisci notifiche», non «Configurazione webhook».
- Verbo attivo e preciso: «Salva modifiche», non «Invia».
- Lo stesso nome dal pulsante al messaggio: il pulsante «Pubblica» produce «Pubblicato».
- Errori: dicono cosa è successo e cosa fare, senza scusarsi in modo generico e senza gergo.
- Stati vuoti: spiegano cosa comparirà qui e come iniziare.
- Tono coerente con il settore del cliente (SPEC §18), frasi semplici, sentence case.

## §5 — Verifiche

1. **Ricerca nel codice** dei pattern vietati, come controllo di partenza (è un'euristica, non un giudice):
   ```
   grep -RniE "quiet|\breal\b|instrument serif|eyebrow|dither|animate-pulse|border-left|letter-spacing: *0\.[1-9]" src/
   ```
   Ogni occorrenza va giustificata nel report o rimossa.
2. **Screenshot** a 360, 768 e 1280 px, da controllare a occhio: qualunque pagina che sembra un template va rivista.
3. **Piano confrontato** con il brief: il piano è stato revisionato? Quali scelte sono specifiche per questo cliente?
4. **Numeri:** ogni cifra ha una fonte in SPEC o nel registro, o non compare.
5. **Stati:** caricamento, vuoto, errore e successo mostrati almeno una volta.

## §6 — Collaudo umano

Giudizio estetico, adeguatezza al settore e al pubblico, leggibilità dei testi a voce alta, prova su un telefono vero. Un'AI non auto-certifica che il design «funziona».
