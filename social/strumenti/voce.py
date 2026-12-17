"""Aggiunge la voce (ElevenLabs) ai video dei post con `voce: true`.

Uso (dalla cartella social/, con la chiave nella variabile ELEVENLABS_API_KEY):
    python3 strumenti/voce.py            # crea le voci mancanti e rifà i video
    python3 strumenti/voce.py --elenco   # elenca le voci disponibili sull'account

Serve aver lanciato prima genera_grafiche.py, che salva in media/<id>/sorgenti/ le slide
verticali e i testi da leggere (parlato.json). Se in config.json manca voce.voce_id,
lo script elenca le voci e si ferma.

La chiave sta solo nei segreti di GitHub: dal container dei thread ElevenLabs non si raggiunge,
quindi lo script gira nella Action "Social - voci".
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import requests

from comune import carica_config, tutti_i_post
from genera_grafiche import crea_reel

API = "https://api.elevenlabs.io/v1"


def intestazioni():
    return {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}


def elenca_voci():
    r = requests.get(f"{API}/voices", headers=intestazioni(), timeout=60)
    r.raise_for_status()
    print("| Nome | voce_id | Lingua / accento | Descrizione |\n| --- | --- | --- | --- |")
    for v in r.json()["voices"]:
        et = v.get("labels") or {}
        lingua = " ".join(x for x in (et.get("language"), et.get("accent")) if x)
        descr = " ".join(x for x in (et.get("gender"), et.get("age"), et.get("description")) if x)
        print(f"| {v['name']} | `{v['voice_id']}` | {lingua} | {descr} |")


FRASE_CAMPIONE = ("Vero o falso? Le strade extraurbane principali possono essere ad un'unica "
                  "carreggiata. La risposta è: falso! Salva il post e ripassalo prima dell'esame.")


def campioni(cfg: dict):
    """Legge la stessa frase con le voci elencate in config.json (voce.campioni, per nome),
    per sceglierla a orecchio: media/_campioni/<nome>.mp3. Senza elenco usa le prime 8."""
    r = requests.get(f"{API}/voices", headers=intestazioni(), timeout=60)
    r.raise_for_status()
    voci = r.json()["voices"]
    voluti = [n.lower() for n in cfg.get("campioni") or []]
    if voluti:
        voci = [v for v in voci if v["name"].split(" - ")[0].lower() in voluti]
    else:
        voci = voci[:8]
    cartella = Path(__file__).resolve().parent.parent / "media" / "_campioni"
    cartella.mkdir(parents=True, exist_ok=True)
    for v in voci:
        nome = v["name"].split(" - ")[0].lower()
        prova = {k: x for k, x in cfg.items() if k != "campioni"} | {"voce_id": v["voice_id"]}
        nuovo = parla(FRASE_CAMPIONE, cartella / f"{nome}.mp3", prova)
        (cartella / f"{nome}.txt").write_text(f"{v['name']}\n{v['voice_id']}\n", encoding="utf-8")
        print(f"- campione `{nome}.mp3`: {v['name']}{' (nuovo)' if nuovo else ''}")


def parla(testo: str, uscita: Path, cfg: dict):
    """Crea l'mp3 se manca o se il testo o la voce sono cambiati."""
    impronta = hashlib.sha1(json.dumps([testo, cfg], sort_keys=True).encode()).hexdigest()[:12]
    segno = uscita.with_suffix(".impronta")
    if uscita.exists() and segno.exists() and segno.read_text().strip() == impronta:
        return False
    r = requests.post(f"{API}/text-to-speech/{cfg['voce_id']}", headers=intestazioni(), timeout=120,
                      params={"output_format": "mp3_44100_128"},
                      json={"text": testo, "model_id": cfg["modello"],
                            "voice_settings": {"stability": cfg["stabilita"],
                                               "similarity_boost": cfg["somiglianza"]}})
    if r.status_code >= 400:
        raise RuntimeError(f"ElevenLabs {r.status_code}: {r.text[:300]}")
    uscita.write_bytes(r.content)
    segno.write_text(impronta + "\n")
    return True


def durata(mp3: Path) -> float:
    uscita = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", str(mp3)], capture_output=True, text=True,
                            check=True, timeout=60)
    return float(uscita.stdout.strip())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--elenco", action="store_true")
    args = parser.parse_args()
    if not os.environ.get("ELEVENLABS_API_KEY"):
        print("Manca ELEVENLABS_API_KEY: niente da fare.")
        return 0

    cfg = carica_config().get("voce") or {}
    if args.elenco or not cfg.get("voce_id"):
        if not cfg.get("voce_id"):
            print("In config.json manca voce.voce_id: scegline una da questo elenco.\n")
        elenca_voci()
        return 0
    campioni(cfg)

    for post in tutti_i_post():
        if not post.voce:
            continue
        sorgenti = post.cartella_media() / "sorgenti"
        parlato = sorgenti / "parlato.json"
        if not parlato.exists():
            print(f"SALTO {post.id}: manca {parlato} (lancia prima genera_grafiche.py)")
            continue
        testi = json.loads(parlato.read_text(encoding="utf-8"))
        v1, v2 = sorgenti / "voce-1.mp3", sorgenti / "voce-2.mp3"
        voce_cfg = {k: x for k, x in cfg.items() if k != "campioni"}
        nuove = parla(testi["domanda"], v1, voce_cfg) | parla(testi["risposta"], v2, voce_cfg)
        reel = post.cartella_media() / "reel.mp4"
        if not nuove and reel.with_suffix(".con-voce").exists():
            print(f"uguale {post.id}")
            continue
        durate = (max(6.0, round(durata(v1) + 1.0, 2)), max(4.0, round(durata(v2) + 1.2, 2)))
        crea_reel(sorgenti / "verticale-1.png", sorgenti / "verticale-2.png", reel, durate, (v1, v2))
        reel.with_suffix(".con-voce").write_text(f"{cfg['voce_id']}\n")
        print(f"ok {post.id}: {durate[0] + durate[1]:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
