# Sito di LoganGameStudios

Sito statico per GitHub Pages: nessuna compilazione, basta caricare i file.

## Come pubblicarlo
1. Su GitHub, con l'account **LoganGameStudios**, crea un repository pubblico chiamato esattamente
   `LoganGameStudios.github.io`.
2. Carica **il contenuto** di questa cartella (non la cartella stessa) nella radice del repository:
   `index.html`, `.nojekyll`, `assets/`, `privacy/`.
   - Dal sito: *Add file > Upload files*, trascina tutto, poi *Commit changes*.
   - Oppure da terminale, dentro questa cartella:
     ```
     git init
     git add .
     git commit -m "Primo sito"
     git branch -M main
     git remote add origin https://github.com/LoganGameStudios/LoganGameStudios.github.io.git
     git push -u origin main
     ```
3. In *Settings > Pages* controlla che la sorgente sia *Deploy from a branch*, ramo `main`, cartella `/ (root)`.
4. Dopo un paio di minuti il sito è su **https://logangamestudios.github.io/**

## Indirizzi utili
- Informativa privacy di Robin the Hound (da mettere nella Play Console):
  `https://logangamestudios.github.io/privacy/robin-the-hound.html`
- Pagina di Robin sul Play Store, usata dal pulsante "Google Play":
  `https://play.google.com/store/apps/details?id=it.logangames.RobinTheHound`
- Pagina dello studio su itch.io (pulsante nei contatti) e di Robin (pulsante nella sua scheda):
  `https://logangamestudios.itch.io/` e `https://logangamestudios.itch.io/robin-the-hound`

## Cosa c'è
- `index.html`: pagina principale in italiano e inglese (pulsante IT/EN in alto; la prima volta usa la lingua del browser).
- `privacy/robin-the-hound.html`: l'informativa di `ClaudeHood/PRIVACY.md`. Se cambi quella, aggiorna anche questa.
- `privacy/sito.html`: privacy e cookie del sito (niente cookie, niente risorse di terzi: anche il trailer è ospitato sul sito. Se aggiungi servizi esterni, come un video incorporato da YouTube, aggiorna la pagina).
- `assets/style.css`: colori e stile (carta chiara con i toni ruggine e ambra dell'Albero antico in autunno).
  Le immagini del logo vengono da `LoganGameStudios-kit` (variante "Ruggine più chiaro", creata con `autunno-logo.js`).
- `assets/fonts.css` e `assets/fonts/`: caratteri ospitati sul sito (licenze OFL incluse), al posto di Google Fonts.
- `assets/slider.js`: slider delle schermate (frecce, puntini, dito, tastiera). Una voce `<div class="video" data-video="file.mp4">` mostra l'anteprima e scarica il video solo quando si preme play.
- `assets/hero-1600.jpg` e `hero-960.jpg`: illustrazione in testa alla pagina (Robin e Jusy con l'albero antico del logo), fatta con ComfyUI
  in locale (`comfy-hero.js`, scena H5-albero-sinistra seed 7; originale in `LoganGameStudios-hero/H5-albero-sinistra-7.png`). Sul telefono viene tagliata più alta, centrata sui personaggi.
- `assets/`: logo, avatar, anteprima per i link (`og.jpg`, 1200x630: testata ritagliata col nome, da `../LoganGameStudios-hero/og.html`), icona del sito (`favicon.png`).
- `assets/games/`: icone e schermate dei giochi.
  - `robin/`: slider di Robin; la prima voce è il trailer `trailer.mp4` (lo stesso caricato su YouTube, `LculJZsMR4U`, a cui porta il link "Guarda su YouTube"), con anteprima `00_trailer.jpg`, copiato da `ClaudeHood/ArtSource/video/robin_trailer_en_upload.mp4`. Resto dello slider (da `ClaudeHood/Screenshots/sito`, ridotte a 1560x720 JPEG).
  - `jusy/it/` e `jusy/en/`: slider di Jusy, una serie per lingua (da
    `JusiThornWoodAdventure/ArtSource/screenshots_sito` e `.../en`, ridotte a 1600x900 JPEG).
    Il sito mostra la serie della lingua scelta.
    In tutti e due gli slider la prima voce è il trailer `jusy/trailer.mp4` (solo in italiano), con anteprima `jusy/00_trailer.jpg`,
    copiato da `JusiThornWoodAdventure/ArtSource/video/jusy_trailer_it_youtube.mp4`. Quando ci sarà il trailer in inglese,
    mettilo come `jusy/trailer-en.mp4` e cambia `data-video` nello slider inglese.

  - `willy/`: slider di Willy the (Malti)Poo (gioco verticale: trailer e schermate composti in 16:9, gioco al centro e lati sfocati). Trailer `willy/trailer.mp4` (senza testi, uguale per IT/EN) e schermate da `Willy/ArtSource/tools/promo_video.py`, fotogrammi registrati in gioco con `Willy/Tools/UnityEval/promo_rec.cs`. Icona `willy-icon.png` da `Willy/ArtSource/icona/C9_1024.png`.

**Cache:** GitHub Pages fa tenere i file in cache per 10 minuti. Quando cambi CSS o script, alza il numero `?v=` nei
collegamenti di tutte le pagine (es. `style.css?v=2` → `?v=3`), così i visitatori scaricano subito la versione nuova.

## Da aggiungere più avanti
- Quando Jusy Thornwood's Adventure esce: nella sua scheda cambia "In arrivo" in "Disponibile", aggiungi il pulsante
  Google Play (`it.logangames.JusyThornWoodAdventure`) e la sua pagina in `privacy/`.

## Sfondo, donazioni e social (2026-12-14)
- `assets/leaves.svg`: tessera 640x640 di foglie d'acero marroni sullo sfondo di `body` e `.about`; la genera `tools/foglie.py` (argomento = seme, poi copiare `leaves.svg` in `assets/`).
- Donazioni (`#dona`, in fondo ai contatti, e tasto "Dona" nella barra): PayPal.me `logangamestuudios` come sul sito Dopamine, 1/2/5 EUR e importo libero.
- Social nel piè di pagina (icone tonde, SVG nel codice): YouTube, Instagram `logangames2026`, Facebook (pagina 1388704701000506), TikTok `@logangamestudios`.

## Lingue (2026-12-14)
- `index.html` in italiano, inglese, francese e spagnolo: `<html data-langs="it en fr es">`, ogni testo ha uno `<span lang="xx">` per lingua; menu `.lang-menu` nella barra. Le pagine privacy restano IT/EN (senza `data-langs` = it en; chi ha scelto FR/ES le vede in inglese). `assets/lang.js` sceglie la lingua (salvata, poi quella del browser, poi inglese).
- Elementi che valgono per più lingue: `data-langs="en fr es"` (slider inglese di Jusy, perché le schermate di Jusy esistono solo IT/EN).
- Badge ufficiali di Google Play in `assets/badges/google-play-<lingua>.png` (scaricati da Google, ritagliati senza margini, non modificati).
- Testata con Willy (2026-12-14, scelta A dell'utente): `LoganGameStudios-hero/H6-willy-7.png` = H5-albero-sinistra-7 con Willy aggiunto da Qwen (`comfy-willy-hero.sh`, riferimento `Willy/Assets/Resources/Art/storia/intro3.jpg`, montaggio `LoganGameStudios-hero/willy/monta.py`). Sul telefono il taglio 4:3 è a `object-position: 80%` per far vedere Willy. Vecchie in `LoganGameStudios-hero/backup_20261214/`.
