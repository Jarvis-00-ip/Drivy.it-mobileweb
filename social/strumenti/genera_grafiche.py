"""Genera le grafiche dei post 'quiz' e 'segnale' dai dati veri dell'app.

Uso (dalla cartella social/):
    python3 strumenti/genera_grafiche.py --app ../../app-scuola-guida [--solo ID]

Per ogni post crea in media/<id>/:
    1-domanda.jpg, 2-risposta.jpg   carosello 1080x1350 (Instagram, Facebook)
    reel.mp4                         video 1080x1920, 10 secondi (TikTok, Reels)
"""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from comune import SOCIAL, carica_config, tutti_i_post

FONT = SOCIAL / "font"


def font(peso: str, dimensione: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT / f"Inter-{peso}.otf"), dimensione)


def testo_a_capo(draw, xy, testo, carattere, colore, larghezza_max, interlinea=1.25):
    """Scrive il testo andando a capo sulla larghezza in pixel; restituisce la y finale."""
    x, y = xy
    for paragrafo in testo.split("\n"):
        riga = ""
        for parola in paragrafo.split():
            prova = f"{riga} {parola}".strip()
            if riga and carattere.getlength(prova) > larghezza_max:
                draw.text((x, y), riga, font=carattere, fill=colore)
                y += int(carattere.size * interlinea)
                riga = parola
            else:
                riga = prova
        if riga:
            draw.text((x, y), riga, font=carattere, fill=colore)
            y += int(carattere.size * interlinea)
    return y


def tela(w, h, config):
    c = config["colori"]
    img = Image.new("RGB", (w, h), c["antracite"])
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 14], fill=c["lime"])
    piede = config.get("handle") or config.get("nome")
    if piede:
        d.text((80, h - 110), piede, font=font("Bold", 40), fill=c["lime"])
    return img, d


def slide_domanda(domanda, figura, w, h, config):
    """Domanda centrata in verticale. Nel formato verticale (TikTok, Reels) lascia liberi
    il fondo e il lato destro, dove l'app mette didascalia e pulsanti."""
    c = config["colori"]
    img, d = tela(w, h, config)
    verticale = h > w * 1.5
    margine_dx = 240 if verticale else 80
    fondo_libero = 480 if verticale else 140
    lato = 460 if verticale else 420
    dimensione = 58 if len(domanda) < 110 else 48
    carattere = font("Bold", dimensione)

    prova = ImageDraw.Draw(Image.new("RGB", (w, h)))
    alto_testo = testo_a_capo(prova, (0, 0), domanda, carattere, "#000", w - 80 - margine_dx)
    alto = 100 + (lato + 40 + 60 if figura is not None else 0) + alto_testo + 50 + 40
    y = max(90, (h - fondo_libero - alto) // 2)

    d.text((80, y), "VERO O FALSO?", font=font("Black", 72), fill=c["lime"])
    y += 140
    if figura is not None:
        scala = lato / max(figura.width, figura.height)
        figura = figura.resize((round(figura.width * scala), round(figura.height * scala)),
                               Image.LANCZOS)
        sfondo = Image.new("RGB", (lato + 40, lato + 40), c["bianco"])
        sfondo.paste(figura, ((lato + 40 - figura.width) // 2, (lato + 40 - figura.height) // 2),
                     figura if figura.mode == "RGBA" else None)
        img.paste(sfondo, (80, y))
        y += sfondo.height + 60
    y = testo_a_capo(d, (80, y), domanda, carattere, c["bianco"], w - 80 - margine_dx)
    d.text((80, y + 40), "Rispondi nei commenti: V o F", font=font("Regular", 38), fill=c["lime"])
    return img


def slide_risposta(vero, spiegazione, w, h, config):
    c = config["colori"]
    img, d = tela(w, h, config)
    colore = c["lime"] if vero else c["rosso"]
    d.text((80, h // 2 - 260), "RISPOSTA", font=font("Bold", 48), fill=c["bianco"])
    d.text((80, h // 2 - 190), "VERO" if vero else "FALSO", font=font("Black", 200), fill=colore)
    testo_a_capo(d, (80, h // 2 + 80), spiegazione, font("Regular", 44), c["bianco"], w - 160)
    return img


def carica_figura(app: Path, codice: str):
    percorso = app / "app/src/main/assets/images_v2" / f"{codice}.webp"
    return Image.open(percorso).convert("RGBA") if percorso.exists() else None


def crea_reel(slide1: Path, slide2: Path, uscita: Path):
    comando = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-loop", "1", "-t", "6", "-i", str(slide1),
        "-loop", "1", "-t", "4", "-i", str(slide2),
        "-f", "lavfi", "-t", "10", "-i", "anullsrc=r=44100:cl=stereo",
        "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p,fps=30[v]",
        "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "medium",
        "-crf", "20", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(uscita),
    ]
    subprocess.run(comando, check=True, timeout=180)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--app", required=True, type=Path, help="cartella della repo app-scuola-guida")
    parser.add_argument("--solo", help="genera solo il post con questo id")
    args = parser.parse_args()

    config = carica_config()
    quiz = {q["id"]: q for q in json.loads(
        (args.app / "app/src/main/assets/quiz_data_v2.json").read_text(encoding="utf-8"))}

    for post in tutti_i_post():
        if post.tipo not in {"quiz", "segnale"} or (args.solo and post.id != args.solo):
            continue
        q = quiz[post.quiz]
        figura = carica_figura(args.app, q["figure"]) if q.get("figure") else None
        if post.tipo == "segnale" and figura is None:
            raise SystemExit(f"{post.id}: la domanda {post.quiz} non ha l'immagine del segnale")
        spiegazione = "Salva il post e ripassalo prima dell'esame."
        cartella = post.cartella_media()
        cartella.mkdir(parents=True, exist_ok=True)

        slide_domanda(q["question"], figura and figura.copy(), 1080, 1350, config).save(
            cartella / "1-domanda.jpg", quality=92)
        slide_risposta(q["answer"], spiegazione, 1080, 1350, config).save(
            cartella / "2-risposta.jpg", quality=92)

        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a.png", Path(tmp) / "b.png"
            slide_domanda(q["question"], figura and figura.copy(), 1080, 1920, config).save(a)
            slide_risposta(q["answer"], spiegazione, 1080, 1920, config).save(b)
            crea_reel(a, b, cartella / "reel.mp4")
        print(f"ok {post.id} ({post.quiz})")


if __name__ == "__main__":
    main()
