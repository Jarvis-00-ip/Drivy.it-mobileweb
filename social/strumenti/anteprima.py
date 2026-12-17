"""Crea la pagina di anteprima dei post: ogni post come apparirà su Instagram, TikTok e Facebook.

Uso (dalla cartella social/):
    python3 strumenti/anteprima.py --uscita /tmp/anteprima [--settimana settimana-01]

Scrive index.html e copia accanto i media. La pagina si pubblica come artifact e si guarda
dal telefono prima di unire la PR dei post.
"""

import argparse
import html
import shutil
from pathlib import Path

from comune import carica_config, tutti_i_post

GIORNI = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]

ICONE = {
    "cuore": '<path d="M12 21s-7-4.4-9.3-9A5 5 0 0 1 12 6a5 5 0 0 1 9.3 6C19 16.6 12 21 12 21z"/>',
    "commento": '<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.1A8.5 8.5 0 1 1 21 12z"/>',
    "invia": '<path d="M22 3 11 13M22 3l-7 18-4-8-8-4z"/>',
    "salva": '<path d="M19 21l-7-5-7 5V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1z"/>',
    "condividi": '<path d="M14 5l7 7-7 7v-4c-6 0-9 2-11 5 1-6 4-10 11-11z"/>',
    "musica": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
}


def icona(nome, cls=""):
    return (f'<svg class="ic {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">{ICONE[nome]}</svg>')


def e(t):
    return html.escape(t or "")


def testo_html(t):
    return "<br>".join(e(r) for r in t.split("\n"))


def mancante(post, alto):
    nota = post.nota or "File non ancora generati"
    return f'<div class="manca" style="aspect-ratio:{alto}"><b>Da girare</b><span>{e(nota)}</span></div>'


def media_quadrati(post, file, nome_post):
    jpg = [f for f in file if f.suffix == ".jpg"]
    mp4 = [f for f in file if f.suffix == ".mp4"]
    if post.tipo == "video":
        if not mp4 or not mp4[0].exists():
            return mancante(post, "4/5")
        return f'<video src="{nome_post}/{mp4[0].name}" muted loop playsinline autoplay></video>'
    slide = "".join(f'<img src="{nome_post}/{f.name}" alt="">' for f in jpg)
    punti = "".join("<i></i>" for _ in jpg) if len(jpg) > 1 else ""
    return f'<div class="giro">{slide}</div><div class="punti">{punti}</div>'


def instagram(post, file, nome_post, config, didascalia):
    handle = config["_handle"]
    return f"""<article class="tel ig"><p class="rete">Instagram</p>
<header><span class="av">{e(config['_iniziale'])}</span><b>{e(handle)}</b></header>
<div class="foto">{media_quadrati(post, file, nome_post)}</div>
<div class="azioni">{icona('cuore')}{icona('commento')}{icona('invia')}<span></span>{icona('salva')}</div>
<p class="cap"><b>{e(handle)}</b> {testo_html(didascalia)}</p></article>"""


def tiktok(post, file, nome_post, config, didascalia):
    mp4 = [f for f in file if f.suffix == ".mp4"]
    if mp4 and mp4[0].exists():
        schermo = f'<video src="{nome_post}/{mp4[0].name}" muted loop playsinline autoplay></video>'
    else:
        schermo = mancante(post, "9/16")
    breve = didascalia.split("\n")[0]
    return f"""<article class="tel tt"><p class="rete">TikTok</p>
<div class="verticale">{schermo}
<div class="lato"><span class="av">{e(config['_iniziale'])}</span>{icona('cuore')}{icona('commento')}{icona('salva')}{icona('condividi')}</div>
<div class="sotto"><b>@{e(config['_handle'])}</b><p>{e(breve)}</p><p class="suono">{icona('musica')} suono originale</p></div></div>
<p class="avviso">Arriva come bozza nell'app TikTok: incolla la didascalia e premi Pubblica.</p></article>"""


def facebook(post, file, nome_post, config, didascalia):
    return f"""<article class="tel fb"><p class="rete">Facebook</p>
<header><span class="av">{e(config['_iniziale'])}</span><div><b>{e(config['_nome'])}</b><small>Adesso</small></div></header>
<p class="cap">{testo_html(didascalia)}</p>
<div class="foto">{media_quadrati(post, file, nome_post)}</div>
<div class="barra"><span>{icona('cuore')} Mi piace</span><span>{icona('commento')} Commenta</span><span>{icona('condividi')} Condividi</span></div></article>"""


RETI = {"instagram": instagram, "tiktok": tiktok, "facebook": facebook}

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#eef0ea,#16181C);--ink:light-dark(#16181C,#F5F7FA);--mut:light-dark(#5b6068,#a3a8b0);--lime:#C6F432;--card:light-dark(#fff,#20232a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}
.testa{background:#16181C;color:#F5F7FA;padding:28px 20px 22px;border-bottom:6px solid var(--lime)}
.testa div,main{max-width:1240px;margin:auto}
h1{font-size:clamp(30px,5vw,48px);line-height:1.05;margin:0 0 8px;font-weight:800}
.testa p{margin:0;color:#c9ccd2;max-width:70ch}
nav{display:flex;gap:8px;overflow-x:auto;padding:14px 20px;max-width:1240px;margin:auto}
nav a{flex:none;color:var(--ink);text-decoration:none;border:1px solid var(--mut);border-radius:99px;padding:8px 14px;font-size:14px}
main{padding:0 16px 60px}
section{padding:28px 0;border-top:1px solid color-mix(in srgb,var(--mut) 35%,transparent)}
h2{font-size:24px;margin:0 0 4px;line-height:1.2}
.meta{color:var(--mut);margin:0 0 18px;font-size:14px}
.fila{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:22px;align-items:start}
.tel{background:#fff;color:#111;border-radius:26px;padding:10px 0 14px;box-shadow:0 10px 30px rgb(0 0 0/.18);overflow:hidden;max-width:360px;width:100%;margin:auto}
.rete{margin:0 14px 8px;font-size:13px;font-weight:700;color:#777}
.av{width:32px;height:32px;border-radius:50%;background:#16181C;color:var(--lime);display:grid;place-items:center;font-weight:800;flex:none}
.tel header{display:flex;gap:10px;align-items:center;padding:0 12px 8px;font-size:14px}
.tel header small{display:block;color:#777;font-size:12px}
.foto{position:relative}
.giro{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.giro img{flex:none;width:100%;aspect-ratio:4/5;object-fit:cover;scroll-snap-align:start;display:block}
.punti{display:flex;gap:4px;justify-content:center;padding-top:8px}.punti i{width:6px;height:6px;border-radius:50%;background:#bbb}.punti i:first-child{background:#0095f6}
.foto video{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#000}
.ic{width:24px;height:24px}
.azioni{display:flex;gap:14px;padding:10px 12px 4px}.azioni span{flex:1}
.cap{margin:6px 12px 0;font-size:14px;line-height:1.4}
.fb .cap{margin:0 12px 10px}
.barra{display:flex;justify-content:space-around;border-top:1px solid #e4e6eb;margin-top:10px;padding-top:8px;font-size:13px;color:#65676b}
.barra span{display:flex;gap:6px;align-items:center}.barra .ic{width:18px;height:18px}
.tt{background:#000;color:#fff}.tt .rete{color:#aaa}
.verticale{position:relative;aspect-ratio:9/16;background:#000}
.verticale video{width:100%;height:100%;object-fit:cover;display:block}
.lato{position:absolute;right:8px;bottom:90px;display:flex;flex-direction:column;gap:18px;align-items:center;filter:drop-shadow(0 1px 2px #000)}
.lato .ic{width:30px;height:30px}
.sotto{position:absolute;left:12px;right:60px;bottom:12px;font-size:14px;text-shadow:0 1px 2px #000}
.sotto p{margin:4px 0 0}.suono{display:flex;gap:6px;align-items:center}.suono .ic{width:14px;height:14px}
.avviso{margin:10px 14px 0;font-size:12px;color:#bbb}
.manca{display:grid;place-content:center;gap:6px;text-align:center;padding:20px;background:repeating-linear-gradient(45deg,#f2f2f2 0 12px,#e8e8e8 12px 24px);color:#333;width:100%}
.tt .manca{height:100%}
.manca b{font-size:18px}
.voci{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px}
.voci li{background:var(--card);border-radius:14px;padding:12px 14px;display:grid;gap:8px}
.voci audio{width:100%}
.scelta{background:var(--lime);color:#16181C;border-radius:99px;padding:2px 8px;font-size:12px;font-weight:700;margin-left:6px}
@media (prefers-reduced-motion:reduce){video{display:none}}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--uscita", required=True, type=Path)
    parser.add_argument("--settimana", help="solo i post di questa cartella, es. settimana-01")
    args = parser.parse_args()

    config = carica_config()
    nome = config.get("nome") or "Nome da scegliere"
    config["_nome"] = nome
    config["_handle"] = (config.get("handle") or "nome.da.scegliere").lstrip("@")
    config["_iniziale"] = nome[0].upper() if config.get("nome") else "?"

    args.uscita.mkdir(parents=True, exist_ok=True)
    sezioni, indice = [], []
    for post in tutti_i_post():
        if args.settimana and post.file.parent.name != args.settimana:
            continue
        file = post.file_media()
        cartella = args.uscita / post.id
        cartella.mkdir(exist_ok=True)
        for f in file:
            if f.exists():
                shutil.copy2(f, cartella / f.name)
        didascalia = post.didascalia(config)
        orario = post.orario(config)
        giorno = post.quando.split()[0][1:]
        quando = (f"{GIORNI[orario.weekday()]} {orario:%d/%m} alle {orario:%H:%M}" if orario
                  else f"giorno {giorno} della campagna, alle {post.quando.split()[1]}")
        titolo = post.testo.strip().split("\n")[0]
        reti = "".join(RETI[c](post, file, post.id, config, didascalia)
                       for c in ("instagram", "tiktok", "facebook") if c in post.canali)
        sezioni.append(f'<section id="{e(post.id)}"><h2>{e(titolo)}</h2>'
                       f'<p class="meta">{e(quando)} · {e(post.tipo)}'
                       f'{" · domanda " + e(post.quiz) if post.quiz else ""}</p>'
                       f'<div class="fila">{reti}</div></section>')
        indice.append(f'<a href="#{e(post.id)}">G{e(giorno)} · {e(titolo[:28])}</a>')

    # Voci da ascoltare (media/_campioni, create da strumenti/voce.py)
    voci_html = ""
    camp = Path(__file__).resolve().parent.parent / "media" / "_campioni"
    scelta = (config.get("voce") or {}).get("voce_id")
    righe = []
    for mp3 in sorted(camp.glob("*.mp3")) if camp.exists() else []:
        (args.uscita / "_campioni").mkdir(exist_ok=True)
        shutil.copy2(mp3, args.uscita / "_campioni" / mp3.name)
        info = mp3.with_suffix(".txt")
        nome, vid = (info.read_text(encoding="utf-8").split("\n")[:2] if info.exists()
                     else (mp3.stem, ""))
        attuale = ' <span class="scelta">in uso</span>' if vid and vid == scelta else ""
        righe.append(f'<li><b>{e(nome)}</b>{attuale}<audio controls preload="none" '
                     f'src="_campioni/{e(mp3.name)}"></audio></li>')
    if righe:
        voci_html = ('<section id="voci"><h2>Voci da ascoltare</h2><p class="meta">Stessa frase, '
                     'voci diverse. Dimmi quale preferisci e rifaccio i video.</p>'
                     f'<ul class="voci">{"".join(righe)}</ul></section>')
        indice.insert(0, '<a href="#voci">Voci</a>')

    pagina = f"""<!DOCTYPE html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Anteprima post social</title>
<meta name="claude:search" content="Anteprima dei post social della settimana, mostrati come appariranno su Instagram, TikTok e Facebook dentro finti telefoni. Si scorre post per post per approvarli prima della pubblicazione. Pagina scura con accento lime.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="testa"><div><h1>Post da approvare: {len(sezioni)}</h1>
<p>Ogni post come apparirà sui social. Se va bene, unisci la PR dei post; se no, commenta la PR o scrivi nel thread cosa cambiare. Tocca un video per sentire la voce. I numeri di like non ci sono: escono solo quelli veri.</p></div></div>
<nav>{''.join(indice)}</nav><main>{voci_html}{''.join(sezioni)}</main>
<script>{{for(const v of document.querySelectorAll('video'))v.addEventListener('click',()=>{{v.muted=!v.muted;v.play()}});for(const g of document.querySelectorAll('.giro')){{const p=g.parentElement.parentElement.querySelectorAll('.punti i');g.addEventListener('scroll',()=>{{const i=Math.round(g.scrollLeft/g.clientWidth);p.forEach((x,j)=>x.style.background=j===i?'#0095f6':'#bbb')}})}}}}</script>
</body></html>"""
    (args.uscita / "index.html").write_text(pagina, encoding="utf-8")
    print(f"ok: {len(sezioni)} post in {args.uscita / 'index.html'}")


if __name__ == "__main__":
    main()
