"""Funzioni condivise: lettura della configurazione e dei post."""

import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

SOCIAL = Path(__file__).resolve().parent.parent
CANALI = {"facebook", "instagram", "tiktok"}
TIPI = {"quiz", "segnale", "video", "immagine"}


def carica_config() -> dict:
    return json.loads((SOCIAL / "config.json").read_text(encoding="utf-8"))


@dataclass
class Post:
    id: str
    quando: str
    tipo: str
    canali: list
    testo: str
    file: Path
    quiz: str | None = None
    media: list = field(default_factory=list)
    nota: str | None = None
    voce: bool = False

    def orario(self, config: dict) -> datetime | None:
        """Data e ora di uscita. "G3 13:00" = terzo giorno della campagna alle 13."""
        if not config.get("inizio_campagna"):
            return None
        m = re.fullmatch(r"G(\d+) (\d{1,2}):(\d{2})", self.quando)
        if not m:
            raise ValueError(f"{self.file}: 'quando' deve essere tipo \"G3 13:00\"")
        giorno, ore, minuti = map(int, m.groups())
        tz = ZoneInfo(config.get("fuso_orario", "Europe/Rome"))
        inizio = datetime.fromisoformat(config["inizio_campagna"]).replace(tzinfo=tz)
        return inizio + timedelta(days=giorno - 1, hours=ore, minutes=minuti)

    def cartella_media(self) -> Path:
        return SOCIAL / "media" / self.id

    def file_media(self) -> list[Path]:
        """I file da pubblicare: quelli indicati in 'media', o quelli generati."""
        if self.media:
            return [SOCIAL / m for m in self.media]
        cartella = self.cartella_media()
        if not cartella.exists():
            return []
        return sorted(p for p in cartella.iterdir() if p.suffix in {".jpg", ".mp4"})

    def didascalia(self, config: dict) -> str:
        testo = self.testo.replace("{chiusura}", config.get("chiusura", ""))
        for chiave in ("nome", "handle", "link_bio"):
            valore = config.get(chiave) or ""
            testo = testo.replace("{" + chiave + "}", valore)
        if self.voce and (self.cartella_media() / "sorgenti" / "voce-1.mp3").exists():
            testo = testo.rstrip() + "\n\nVoce generata con IA."
        hashtag = " ".join(config.get("hashtag_base", []))
        return f"{testo.strip()}\n\n{hashtag}".strip()


def leggi_post(percorso: Path) -> Post:
    grezzo = percorso.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", grezzo, re.S)
    if not m:
        raise ValueError(f"{percorso}: manca l'intestazione tra ---")
    dati = yaml.safe_load(m.group(1))
    post = Post(testo=m.group(2), file=percorso, **dati)
    if post.tipo not in TIPI:
        raise ValueError(f"{percorso}: tipo '{post.tipo}' sconosciuto")
    if not set(post.canali) <= CANALI:
        raise ValueError(f"{percorso}: canali ammessi {sorted(CANALI)}")
    if post.tipo in {"quiz", "segnale"} and not post.quiz:
        raise ValueError(f"{percorso}: un post '{post.tipo}' vuole il codice 'quiz'")
    return post


def tutti_i_post() -> list[Post]:
    return [leggi_post(p) for p in sorted((SOCIAL / "post").glob("*/*.md"))]
