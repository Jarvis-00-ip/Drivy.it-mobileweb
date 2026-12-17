"""Pubblica i post arrivati all'orario, su Facebook, Instagram e TikTok.

Uso:
    python3 strumenti/pubblica.py --stato percorso/stato.json [--prova] [--adesso 2027-01-05T13:05]

- Non pubblica nulla finché in config.json mancano 'nome' e 'inizio_campagna'.
- Un post esce una sola volta per canale: lo stato è salvato in --stato.
- Un post arretrato di più di 12 ore non esce: viene segnato "saltato".
- Con --prova, o se mancano le chiavi di un canale, scrive cosa farebbe e non chiama nessuna API.
- TikTok: il video arriva come bozza nell'app di TikTok (inbox). La didascalia si incolla a mano
  finché TikTok non approva l'app per la pubblicazione diretta.

Chiavi (segreti della repo, mai nei file):
    META_PAGE_ID, META_PAGE_TOKEN, IG_USER_ID
    TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

from comune import carica_config, tutti_i_post

GRAPH = "https://graph.facebook.com/" + os.environ.get("GRAPH_VERSION", "v24.0")
GRAPH_VIDEO = "https://graph-video.facebook.com/" + os.environ.get("GRAPH_VERSION", "v24.0")
RUPLOAD = "https://rupload.facebook.com/ig-api-upload/" + os.environ.get("GRAPH_VERSION", "v24.0")
TIKTOK = "https://open.tiktokapis.com/v2"
RITARDO_MAX = timedelta(hours=12)
TIMEOUT = 120


def controlla(r: requests.Response) -> dict:
    if r.status_code >= 400:
        raise RuntimeError(f"{r.request.method} {r.url.split('?')[0]} -> {r.status_code}: {r.text[:300]}")
    return r.json() if r.content else {}


def media_per_canale(post, canale):
    file = post.file_media()
    jpg = [f for f in file if f.suffix == ".jpg"]
    mp4 = [f for f in file if f.suffix == ".mp4"]
    if canale == "tiktok" or post.tipo == "video":
        return mp4[:1]
    return jpg


# ---------- Facebook ----------

def fb_foto_nascosta(percorso: Path) -> str:
    """Carica una foto sulla pagina senza pubblicarla; restituisce l'id."""
    with percorso.open("rb") as f:
        r = requests.post(f"{GRAPH}/{os.environ['META_PAGE_ID']}/photos",
                          data={"published": "false", "access_token": os.environ["META_PAGE_TOKEN"]},
                          files={"source": f}, timeout=TIMEOUT)
    return controlla(r)["id"]


def facebook(media, didascalia):
    pagina, token = os.environ["META_PAGE_ID"], os.environ["META_PAGE_TOKEN"]
    if media[0].suffix == ".mp4":
        with media[0].open("rb") as f:
            r = requests.post(f"{GRAPH_VIDEO}/{pagina}/videos",
                              data={"description": didascalia, "access_token": token},
                              files={"source": f}, timeout=600)
        return controlla(r)["id"]
    ids = [fb_foto_nascosta(m) for m in media]
    dati = {"message": didascalia, "access_token": token}
    for i, fid in enumerate(ids):
        dati[f"attached_media[{i}]"] = json.dumps({"media_fbid": fid})
    return controlla(requests.post(f"{GRAPH}/{pagina}/feed", data=dati, timeout=TIMEOUT))["id"]


# ---------- Instagram ----------

def url_pubblico(percorso: Path) -> str:
    """Instagram vuole le immagini a un indirizzo pubblico: le passiamo dalla pagina Facebook."""
    fid = fb_foto_nascosta(percorso)
    r = requests.get(f"{GRAPH}/{fid}", params={"fields": "images",
                                               "access_token": os.environ["META_PAGE_TOKEN"]},
                     timeout=TIMEOUT)
    return controlla(r)["images"][0]["source"]


def ig_aspetta(contenitore: str):
    for _ in range(60):
        r = requests.get(f"{GRAPH}/{contenitore}", params={
            "fields": "status_code", "access_token": os.environ["META_PAGE_TOKEN"]}, timeout=TIMEOUT)
        stato = controlla(r).get("status_code")
        if stato == "FINISHED":
            return
        if stato in {"ERROR", "EXPIRED"}:
            raise RuntimeError(f"Instagram: contenitore {contenitore} in stato {stato}")
        time.sleep(10)
    raise RuntimeError("Instagram: il video non è pronto dopo 10 minuti")


def instagram(media, didascalia):
    utente, token = os.environ["IG_USER_ID"], os.environ["META_PAGE_TOKEN"]
    url = f"{GRAPH}/{utente}/media"
    if media[0].suffix == ".mp4":
        r = controlla(requests.post(url, data={"media_type": "REELS", "upload_type": "resumable",
                                               "caption": didascalia, "access_token": token},
                                    timeout=TIMEOUT))
        contenitore = r["id"]
        dati = media[0].read_bytes()
        controlla(requests.post(f"{RUPLOAD}/{contenitore}", data=dati, timeout=600, headers={
            "Authorization": f"OAuth {token}", "offset": "0", "file_size": str(len(dati))}))
    elif len(media) == 1:
        contenitore = controlla(requests.post(url, data={
            "image_url": url_pubblico(media[0]), "caption": didascalia, "access_token": token},
            timeout=TIMEOUT))["id"]
    else:
        figli = [controlla(requests.post(url, data={
            "image_url": url_pubblico(m), "is_carousel_item": "true", "access_token": token},
            timeout=TIMEOUT))["id"] for m in media]
        contenitore = controlla(requests.post(url, data={
            "media_type": "CAROUSEL", "children": ",".join(figli), "caption": didascalia,
            "access_token": token}, timeout=TIMEOUT))["id"]
    ig_aspetta(contenitore)
    r = requests.post(f"{GRAPH}/{utente}/media_publish",
                      data={"creation_id": contenitore, "access_token": token}, timeout=TIMEOUT)
    return controlla(r)["id"]


# ---------- TikTok ----------

def tiktok_token() -> str:
    r = requests.post(f"{TIKTOK}/oauth/token/", timeout=TIMEOUT, data={
        "client_key": os.environ["TIKTOK_CLIENT_KEY"],
        "client_secret": os.environ["TIKTOK_CLIENT_SECRET"],
        "grant_type": "refresh_token",
        "refresh_token": os.environ["TIKTOK_REFRESH_TOKEN"]})
    return controlla(r)["access_token"]


def tiktok(media, didascalia):
    dati = media[0].read_bytes()
    intestazioni = {"Authorization": f"Bearer {tiktok_token()}",
                    "Content-Type": "application/json; charset=UTF-8"}
    r = controlla(requests.post(f"{TIKTOK}/post/publish/inbox/video/init/", headers=intestazioni,
                                timeout=TIMEOUT, json={"source_info": {
                                    "source": "FILE_UPLOAD", "video_size": len(dati),
                                    "chunk_size": len(dati), "total_chunk_count": 1}}))["data"]
    controlla(requests.put(r["upload_url"], data=dati, timeout=600, headers={
        "Content-Type": "video/mp4", "Content-Range": f"bytes 0-{len(dati) - 1}/{len(dati)}"}))
    return r["publish_id"]


CANALI = {
    "facebook": (facebook, ["META_PAGE_ID", "META_PAGE_TOKEN"]),
    "instagram": (instagram, ["META_PAGE_ID", "META_PAGE_TOKEN", "IG_USER_ID"]),
    "tiktok": (tiktok, ["TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET", "TIKTOK_REFRESH_TOKEN"]),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stato", required=True, type=Path)
    parser.add_argument("--prova", action="store_true", help="non chiama nessuna API")
    parser.add_argument("--adesso", help="data e ora finta per le prove, es. 2027-01-05T13:05")
    args = parser.parse_args()

    config = carica_config()
    tz = ZoneInfo(config.get("fuso_orario", "Europe/Rome"))
    adesso = datetime.fromisoformat(args.adesso).replace(tzinfo=tz) if args.adesso else datetime.now(tz)
    if not config.get("nome") or not config.get("inizio_campagna"):
        print("Campagna non attiva: in config.json mancano 'nome' o 'inizio_campagna'. Niente da fare.")
        return 0

    stato = json.loads(args.stato.read_text()) if args.stato.exists() else {}
    errori = 0
    for post in tutti_i_post():
        orario = post.orario(config)
        if orario is None or orario > adesso:
            continue
        for canale in post.canali:
            chiave = f"{post.id}/{canale}"
            if chiave in stato:
                continue
            if adesso - orario > RITARDO_MAX:
                stato[chiave] = {"esito": "saltato", "motivo": "arretrato di oltre 12 ore"}
                print(f"SALTATO {chiave}: doveva uscire {orario:%d/%m %H:%M}")
                continue
            media = media_per_canale(post, canale)
            if not media or not all(m.exists() for m in media):
                print(f"ATTESA  {chiave}: mancano i file ({post.nota or 'media non generati'})")
                errori += 1
                continue
            funzione, chiavi = CANALI[canale]
            didascalia = post.didascalia(config)
            if args.prova or not all(os.environ.get(k) for k in chiavi):
                print(f"PROVA   {chiave}: {len(media)} file, {len(didascalia)} caratteri")
                continue
            try:
                stato[chiave] = {"esito": "ok", "id": funzione(media, didascalia),
                                 "quando": adesso.isoformat(timespec="minutes")}
                print(f"OK      {chiave}")
            except Exception as e:  # un canale che fallisce non blocca gli altri
                print(f"ERRORE  {chiave}: {e}")
                errori += 1

    if not args.prova:
        args.stato.parent.mkdir(parents=True, exist_ok=True)
        args.stato.write_text(json.dumps(stato, indent=2, ensure_ascii=False) + "\n")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
