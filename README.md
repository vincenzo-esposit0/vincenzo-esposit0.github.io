<div align="center">

<img src="docs/assets/img/logo.svg" alt="Vincenzo Esposito" width="120">

# Vincenzo Esposito

**Software Engineer · Cybersecurity Specialist**

Sito personale con profilo, esperienze, progetti, collaborazioni e certificazioni. Disponibile in italiano e in inglese, con tema chiaro e scuro.

[**🌐 Vedi il sito live**](https://esposito-vincenzo.it/)

![HTML5](https://img.shields.io/badge/HTML5-e34f26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572b6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-f7df1e?logo=javascript&logoColor=black)
![GSAP](https://img.shields.io/badge/GSAP-3.13-0ae448?logo=greensock&logoColor=white)
![Lenis](https://img.shields.io/badge/Lenis-1.2-111111)
![Deploy](https://img.shields.io/badge/deploy-GitHub_Pages-222222?logo=github&logoColor=white)

</div>

---

## Il sito

Una sola pagina, organizzata in sezioni:

| Sezione | Contenuto |
|---|---|
| **Home** | Logo animato, presentazione e ritratto con anello a gradiente e inclinazione 3D |
| **Chi sono** | Ruolo attuale, formazione, specializzazione, certificazioni Google e interessi |
| **Esperienza** | Timeline del percorso professionale che si riempie con lo scroll |
| **Formazione** | Lauree e diploma, con tesi e progetto d'esame |
| **Progetti** | dryflash (emulatore Flipper Zero) e Firmware Hub in evidenza, con scena animata allo scroll, e card degli altri progetti generate da `data/progetti.json` |
| **Lavori** | Siti realizzati per clienti e collaborazioni, generati da `data/lavori.json` |
| **Competenze** | Stack tecnico per area e certificazioni |
| **Contatti** | Ritratto in pixel art con scena animata allo scroll e pillole in vetro per Gmail, LinkedIn e GitHub |

## Caratteristiche

- **Nessuna build**: HTML, CSS e JavaScript statici, pubblicati così come sono.
- **Bilingue IT/EN**: il testo italiano è nell'HTML, quello inglese in un dizionario in `docs/assets/js/script.js`. La lingua si sceglie con il selettore o con `?lang=en`, e la scelta viene ricordata.
- **Tema chiaro e scuro**: segue le impostazioni del sistema e si può cambiare con un pulsante. Il tema viene applicato prima del primo disegno della pagina, quindi non si vede nessun lampo bianco.
- **Design "liquid glass"**: card in vetro smerigliato con un riflesso che segue il puntatore.
- **Animazioni con GSAP**: intro della home, titoli che compaiono lettera per lettera, comparse a cascata e testo "fantasma" in parallasse. Le comparse partono subito anche quando il browser ripristina la posizione di scroll.
- **Scroll fluido con Lenis** su mouse e trackpad. Su touch resta lo scroll nativo.
- **Animazioni disattivabili**: un interruttore nel footer spegne animazioni, scroll fluido ed effetti, e la scelta viene ricordata. Se il visitatore non sceglie, il sito segue l'impostazione "riduci movimento" del sistema (`prefers-reduced-motion`). In entrambi i casi i contenuti sono subito visibili.
- **Responsive**, dagli smartphone da 320 px ai monitor desktop.
- **Card da file dati**: le card di Progetti e Lavori nascono da due file JSON e vengono scritte nell'HTML da uno script, quindi restano visibili anche ai motori di ricerca e senza JavaScript.
- **Pagina 404 personalizzata**, che corregge da sola i vecchi indirizzi e le sottocartelle scritte con maiuscole diverse.
- **Leggero**: immagini in WebP, librerie servite dal sito stesso (nessuna CDN esterna), circa 480 KB trasferiti al primo caricamento.

## Tecnologie

- HTML5, CSS3 (custom properties, `color-mix`, `backdrop-filter`, `@property`) e JavaScript senza framework
- [GSAP 3.13](https://gsap.com/) con ScrollTrigger e SplitText per le animazioni
- [Lenis 1.2](https://lenis.darkroom.engineering/) per lo scroll fluido
- [GitHub Pages](https://pages.github.com/) per la pubblicazione, con dominio personalizzato

## Avvio in locale

Non serve installare nulla: basta un qualsiasi server statico.

```bash
git clone https://github.com/vincenzo-esposit0/vincenzo-esposit0.github.io.git
cd vincenzo-esposit0.github.io
python3 -m http.server 8123 --directory docs
```

Il sito è disponibile su **http://localhost:8123/**.

## Struttura del progetto

```
vincenzo-esposit0.github.io/
├── docs/                       # Il sito pubblicato: GitHub Pages serve solo questa cartella
│   ├── index.html              # Contenuti della pagina (testi in italiano)
│   ├── 404.html                # Pagina "non trovata" e rinvio dei vecchi indirizzi
│   ├── robots.txt              # Regole per i motori di ricerca, valide per tutto il dominio
│   ├── sitemap.xml             # Elenco delle pagine da indicizzare, con le due lingue
│   ├── amalfi-off-season/      # Rinvio dal vecchio indirizzo di Amalfi Off Season
│   ├── assets/
│   │   ├── css/styles.css      # Stili, temi e layout responsive
│   │   ├── js/script.js        # Navigazione, traduzioni EN, tema, scene allo scroll
│   │   ├── js/motion.js        # Animazioni GSAP e scroll fluido Lenis
│   │   ├── img/                # Logo, Flipper, ritratto in pixel art e anteprima dei link
│   │   ├── logos/              # Loghi di aziende, università e progetti
│   │   ├── certificates/       # Certificati (PDF e immagini) collegati dal sito
│   │   └── vendor/             # GSAP e Lenis, serviti in locale
│   ├── CNAME                   # Dominio personalizzato per GitHub Pages
│   └── .nojekyll               # Disattiva Jekyll: i file sono serviti così come sono
├── data/                       # Unica fonte per le card (non pubblicata)
│   ├── progetti.json
│   └── lavori.json
├── scripts/                    # Strumenti da lanciare prima di pubblicare (non pubblicati)
│   ├── genera-schede.py        # Scrive in docs/index.html le card di Progetti e Lavori
│   ├── aggiorna-versioni.py    # Aggiorna le versioni ?v= di CSS, JS e immagini
│   └── genera-anteprima.py     # Rigenera l'immagine di anteprima dei link (solo su Mac)
├── originali/                  # Immagini sorgente e anteprima-social.html (non pubblicati)
├── .github/workflows/
│   └── schede.yml              # A ogni push rigenera le card e le versioni, se serve
├── README.md
└── LICENSE
```

## Personalizzazione

### Testi e traduzioni
I testi italiani si modificano direttamente in `docs/index.html`. Ogni elemento traducibile ha un attributo `data-i18n` con una chiave, e la versione inglese della stessa chiave si trova nell'oggetto `en` all'inizio di [`script.js`](docs/assets/js/script.js). Per aggiungere un testo tradotto:

1. aggiungi in `docs/index.html` l'elemento con `data-i18n="nuova.chiave"` e il testo italiano;
2. aggiungi nell'oggetto `en` di `docs/assets/js/script.js` la riga `'nuova.chiave': 'English text',`.

Se la chiave inglese manca, viene mostrato il testo italiano. Le card di Progetti e Lavori fanno eccezione: il testo inglese è nella card stessa, nell'attributo `data-en`, e arriva dai file in `data/` (vedi sotto).

### Progetti e lavori
Le card di "Altri progetti" e della sezione Lavori non si scrivono a mano: ogni progetto e ogni lavoro è una voce di [`data/progetti.json`](data/progetti.json) o [`data/lavori.json`](data/lavori.json), con nome, descrizione in italiano e inglese, link, logo e stato. Lo script

```bash
python3 scripts/genera-schede.py
```

le scrive in `docs/index.html` tra i commenti `<!-- schede:progetti inizio -->` / `<!-- schede:progetti fine -->` (e gli equivalenti per i lavori). Il sito resta HTML statico: le card sono visibili anche ai motori di ricerca, nelle anteprime dei link e senza JavaScript.

- **Aggiungere o modificare un progetto**: modificare il file dati, poi lanciare lo script e `scripts/aggiorna-versioni.py`. L'ordine delle voci nel file è l'ordine delle card.
- **Progetti in evidenza** (`"posizione": "evidenza"`, oggi dryflash e Flipper Zero Firmware Hub): hanno una scena fatta su misura in `docs/index.html`, che lo script non riscrive. Lo script controlla però che i loro link e la descrizione italiana coincidano con il file dati, e lo segnala se non è così.
- **Campi**: `pulsante` è `repo`, `sito` o `documento`; `etichetta.en` si può omettere se è uguale all'italiano; `logo.sfondo` è la classe CSS del riquadro (`media-…` in `docs/assets/css/styles.css`) e `logo.margine` aggiunge spazio intorno al logo. Per i lavori, `colori` sono i due toni del pannello e `logo.stile` può essere `pieno` o `zoom`. `stato` non compare sul sito: serve come promemoria.
- **Controllo**: `python3 scripts/genera-schede.py --check` non modifica nulla ed esce con un errore se `docs/index.html` non corrisponde ai file dati.

### Aggiornamento automatico
L'azione [`.github/workflows/schede.yml`](.github/workflows/schede.yml) parte a ogni push su `main`: lancia i due script e, se qualcosa cambia, salva il risultato con un commit di `github-actions[bot]` e chiede a GitHub Pages di ripubblicare il sito. Così il sito resta allineato ai file dati anche quando vengono modificati direttamente su GitHub. Dopo un push conviene fare `git pull` prima di lavorare in locale, perché l'azione può aver aggiunto un commit.

### Animazioni
Tutte le animazioni GSAP e lo scroll fluido sono in [`motion.js`](docs/assets/js/motion.js). Se GSAP non si carica, `script.js` usa un sistema di comparse più semplice, quindi il sito resta comunque utilizzabile. Le scene allo scroll del Flipper e dei Contatti sono in `script.js` e non dipendono da GSAP.

Quando le animazioni sono spente (interruttore nel footer o impostazione di sistema) l'elemento `html` ha la classe `no-motion`, messa nel `<head>` prima del primo disegno della pagina. Le regole CSS per questo caso stanno tutte sotto `html.no-motion`: per una nuova animazione basta aggiungere lì la sua eccezione, non serve una media query.

### Motori di ricerca e anteprime dei link
- **Lingue**: la versione italiana è `/?lang=it`, quella inglese `/?lang=en`; l'indirizzo senza parametro sceglie la lingua del visitatore ed è indicato come `x-default`. Ogni versione dichiara sé stessa come indirizzo canonico (lo imposta uno script nel `<head>`), così Google può indicizzarle entrambe.
- **`docs/sitemap.xml`** elenca le tre versioni della home e i progetti pubblicati sotto il dominio; **`docs/robots.txt`** consente l'accesso a tutto e indica la sitemap. Vale per l'intero dominio, quindi anche per i progetti nelle sottocartelle.
- **Anteprima dei link**: quando il sito viene condiviso (WhatsApp, LinkedIn, Telegram, X…) compare `docs/assets/img/anteprima-social.jpg` (1200×630). La grafica è una pagina web in `originali/anteprima-social.html`: dopo averla modificata, `python3 scripts/genera-anteprima.py` la fotografa con Chrome e la salva in JPEG. I social tengono in memoria l'anteprima per giorni: dopo un cambio si può forzare l'aggiornamento con gli strumenti di debug di Facebook o LinkedIn.

### Colori
I colori dei due temi sono variabili CSS definite in cima a [`styles.css`](docs/assets/css/styles.css) (`--accent`, `--grad`, `--glass-bg`, …). I colori dei pannelli della sezione Lavori sono nel campo `colori` di ogni voce di `data/lavori.json`.

### Cache del browser
CSS, JavaScript e alcune immagini sono collegati con un parametro di versione, ad esempio `assets/css/styles.css?v=59983353`. Il valore è un'impronta del contenuto del file: cambia solo quando il file cambia, così i visitatori ricevono subito la nuova versione e tengono in cache quella vecchia quando non serve scaricarla di nuovo.

Non va scritto a mano: prima di pubblicare basta lanciare

```bash
python3 scripts/aggiorna-versioni.py
```

Lo script controlla tutte le pagine HTML del sito, calcola l'impronta di ogni file locale collegato con `?v=` e aggiorna quelle cambiate. Con `--check` controlla soltanto, senza modificare nulla, ed esce con un errore se qualche versione non è aggiornata. Usa solo la libreria standard di Python.

Per mettere sotto versione un nuovo file basta collegarlo con `?v=` (anche vuoto, per esempio `nuovo.css?v=`): al primo lancio lo script inserisce l'impronta.

## Pubblicare una modifica

1. Modifica i file in `docs/` (pagine, CSS, JS) oppure i file dati in `data/`.
2. Rigenera card e versioni:
   ```bash
   python3 scripts/genera-schede.py
   python3 scripts/aggiorna-versioni.py
   ```
3. Controlla l'anteprima con `python3 -m http.server 8123 --directory docs` su http://localhost:8123/.
4. Fai commit e push su `main`. L'azione di GitHub ripete il punto 2 come rete di sicurezza e GitHub Pages pubblica in pochi minuti.

## Deploy

Il sito è pubblicato con **GitHub Pages** dal branch `main`, senza passaggi di build: a ogni push GitHub pubblica la nuova versione in pochi minuti.

| Impostazione | Valore |
|---|---|
| Sorgente | Branch `main`, cartella `/docs` |
| Dominio | `esposito-vincenzo.it` (file `docs/CNAME`) |
| HTTPS | Forzato, con certificato Let's Encrypt gestito da GitHub |
| DNS | Record A e AAAA verso GitHub Pages, `www` in CNAME verso `vincenzo-esposit0.github.io` |

Viene pubblicata solo la cartella `docs/`: file dati, script, immagini originali e README restano nel repository ma non finiscono sul sito. Il file `docs/.nojekyll` disattiva l'elaborazione Jekyll, quindi i file vengono serviti così come sono.

### Progetti sotto lo stesso dominio
I siti GitHub Pages degli altri repository ereditano il dominio di questo sito e sono raggiungibili come sottocartelle:

| Progetto | Indirizzo |
|---|---|
| Unisa-SpinOffs | [esposito-vincenzo.it/Unisa-SpinOffs/](https://esposito-vincenzo.it/Unisa-SpinOffs/) |
| flipper-zero-firmware-hub | [esposito-vincenzo.it/flipper-zero-firmware-hub/](https://esposito-vincenzo.it/flipper-zero-firmware-hub/) |
| AvatarMarket | [esposito-vincenzo.it/AvatarMarket/](https://esposito-vincenzo.it/AvatarMarket/) |
| AmalfiOffSeason.it | [esposito-vincenzo.it/AmalfiOffSeason.it/](https://esposito-vincenzo.it/AmalfiOffSeason.it/) |

Per questo il dominio deve restare configurato su questo repository: spostarlo altrove renderebbe irraggiungibili anche questi indirizzi.

### Progetti fuori dal dominio
Restano sugli indirizzi di Cloudflare i progetti che non sono pubblicati con GitHub Pages:

| Progetto | Indirizzo | Motivo |
|---|---|---|
| dryflash | [app.dryflash.workers.dev](https://app.dryflash.workers.dev/) | App su Cloudflare Workers |
| Il Mondo di Cate | [ilmondodicate-it.pages.dev](https://ilmondodicate-it.pages.dev/) | Sito di un cliente |
| Node of Cosmonauts | [nodeofcosmonauts.pages.dev](https://nodeofcosmonauts.pages.dev/) | Sito di un progetto condiviso |
| TapReview | [tapreview-it.pages.dev](https://tapreview-it.pages.dev/) | Prodotto con un marchio proprio |

### Regole per i nuovi progetti
- **Dove**: i progetti personali pubblicati con GitHub Pages stanno sotto `esposito-vincenzo.it`. I siti di clienti e i prodotti con un marchio proprio non vanno sotto il dominio personale: restano su `pages.dev` finché non hanno un dominio loro.
- **Nomi**: il nome del repository diventa il nome della sottocartella. Per i nuovi progetti si usa il minuscolo con i trattini (`nome-progetto`). I repository esistenti non vengono rinominati, perché ogni cambio rompe i link già in giro.
- **Rinomina**: se un repository viene rinominato, aggiungere il vecchio percorso in `docs/404.html` (elenco `moved`) e creare una pagina di rinvio nella cartella con il vecchio nome, come `amalfi-off-season/`.

### Pagina 404 e vecchi indirizzi
GitHub Pages non permette redirect 301, quindi i vecchi indirizzi sono gestiti così:

- `docs/amalfi-off-season/index.html` rimanda subito a `/AmalfiOffSeason.it/`, il nome del repository dal 14 novembre 2026. Il rinvio è immediato e la pagina indica a Google l'indirizzo giusto.
- `docs/404.html` porta i link più profondi del vecchio percorso (`/amalfi-off-season/…`) alla pagina corrispondente e corregge le sottocartelle scritte con maiuscole diverse (per esempio `/unisa-spinoffs/`). Per tutti gli altri indirizzi mostra una pagina "non trovata" nello stile del sito, in italiano o in inglese.

## Licenza

© 2026 Vincenzo Esposito. Tutti i diritti riservati. Codice, testi, design e immagini non possono essere copiati o riutilizzati senza autorizzazione. Vedi [LICENSE](LICENSE).

I nomi e i loghi di aziende, università ed enti appartengono ai rispettivi titolari. GSAP e Lenis sono distribuiti con le rispettive licenze.
