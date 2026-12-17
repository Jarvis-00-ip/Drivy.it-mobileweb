# Campagna social automatizzata

Post per Facebook, Instagram e TikTok, scritti come file e pubblicati da una GitHub Action.
Piano della campagna: vedi il Claude Doc "Piano campagna social Drivy" nel progetto.

## Come funziona

1. Un thread di Claude scrive i post della settimana in `post/settimana-NN/*.md` e genera le grafiche
   in `media/<id>/` con `strumenti/genera_grafiche.py`.
2. Apre una PR e pubblica l'anteprima (`strumenti/anteprima.py`): ogni post dentro un finto telefono
   Instagram, TikTok e Facebook.
3. Pietro guarda l'anteprima e **unisce la PR: questo è l'ok alla pubblicazione**.
4. Su `main`, l'Action `Social - pubblica i post` gira ogni 30 minuti e pubblica i post arrivati
   all'orario. Lo stato di cosa è già uscito sta nel branch `social-stato`.

Finché in `config.json` mancano `nome` e `inizio_campagna`, l'Action non pubblica niente.

## Un post

```markdown
---
id: 02-vero-falso-carreggiata
quando: "G2 13:00"          # giorno 2 della campagna, ore 13 (ora di Roma)
tipo: quiz                  # quiz | segnale | video | immagine
canali: [instagram, tiktok, facebook]
quiz: AB_18360              # codice della domanda in quiz_data_v2.json dell'app
media: [media/x/video.mp4]  # solo per video e immagini non generati
nota: "cosa girare"         # promemoria per i video da registrare
---
Testo della didascalia. {chiusura} mette la frase finale di config.json.
```

Cosa esce su ogni canale:

| Tipo | Instagram e Facebook | TikTok |
| --- | --- | --- |
| quiz, segnale | carosello: domanda, poi risposta | video di 10 s (`reel.mp4`) |
| video | il video | il video |

## Comandi (dalla cartella `social/`)

```bash
pip install pillow pyyaml requests            # più ffmpeg installato
python3 strumenti/genera_grafiche.py --app ../../app-scuola-guida
python3 strumenti/anteprima.py --uscita /tmp/anteprima
python3 strumenti/pubblica.py --stato /tmp/stato.json --prova --adesso 2027-01-05T13:05
```

## Voce (ElevenLabs)

I post con `voce: true` hanno il video letto da una voce IA. La Action `Social - voci` gira su ogni PR
che tocca `social/`, crea le voci con la chiave `ELEVENLABS_API_KEY` (segreto della repo), rifà i
`reel.mp4` e li rimette nel branch. La voce si sceglie in `config.json` → `voce.voce_id`: se manca,
la Action scrive l'elenco delle voci dell'account nel riepilogo della run. Quando la voce c'è,
la didascalia aggiunge "Voce generata con IA.". Per clonare una voce vera serve il consenso scritto
di chi la presta.

## Regole

- Le chiavi (`META_PAGE_ID`, `META_PAGE_TOKEN`, `IG_USER_ID`, `TIKTOK_CLIENT_KEY`,
  `TIKTOK_CLIENT_SECRET`, `TIKTOK_REFRESH_TOKEN`) stanno solo nei segreti della repo su GitHub.
- Nessun numero inventato: percentuali e statistiche solo se vengono dai dati veri.
- Teoria e grafica solo dai testi di Andrea; le domande ministeriali si possono usare.
- Nei video del gestionale solo dati di prova dell'emulatore, mai dati veri.
- TikTok: finché l'app non passa la revisione di TikTok, i video arrivano come bozze
  nell'app di TikTok e la didascalia si incolla a mano.
- Un post arretrato di oltre 12 ore non esce più (viene segnato "saltato").

Font: Inter (licenza SIL OFL, vedi `font/LICENZA-Inter.txt`).
