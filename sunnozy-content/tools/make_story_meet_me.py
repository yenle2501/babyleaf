"""Instagram-Story «Meet me» mit Gründer Alexander (Wunsch der Nutzerin vom 30.12.2026).

Design nach ihrer Pinterest-Referenz: helles Papier, Foto versetzt, Titel in gesperrten Serifen-Versalien über der
Fotokante, darunter zentrierter Fliesstext (Cormorant). 1080 × 1920, englisch.
Fotos: von der Nutzerin geschickt (quelle/). Aussagen nur aus marke.md (Gründer Alexander stellt die Sets persönlich
zusammen) und dem Shop (meist 100 % Baumwolle, verschickt aus Baden).

    python3 tools/make_story_meet_me.py   → posts/story-meet-me/story_<nr>_9x16.jpg + uebersicht.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m

ROOT = m.ROOT
OUT = os.path.join(m.POSTS, 'story-meet-me')
Q = os.path.join(OUT, 'quelle')
W, H = 1080, 1920
PAPIER, TINTE = (247, 244, 239), (32, 29, 27)
SERIF = os.path.join(ROOT, 'fonts', 'cormorantR.ttf')
F = lambda g: ImageFont.truetype(SERIF, g)

FOLIEN = [
    dict(foto='alexander_portrait.jpg', titel='MEET ME', rechts=True, fokus=(0.5, 0.25),
         text="Hi, I'm Alexander, the founder of sunnozy. I put together every set myself: soft baby clothes and newborn "
              "sets, mostly in 100% cotton, shipped from Baden."),
    dict(foto='alexander_berge.jpg', titel='MY WHY', rechts=False, fokus=(0.5, 0.55), oben=True,
         text="Because the little moments are the big ones. sunnozy is about the very first chapter: cosy outfits for "
              "your little one, and one thing less for you to think about."),
]


def umbruch(d, text, f, breite):
    zeilen, z = [], ''
    for w in text.split():
        t = (z + ' ' + w).strip()
        if d.textlength(t, font=f) <= breite:
            z = t
        else:
            zeilen.append(z); z = w
    return zeilen + [z]


def gesperrt(d, xy, text, f, sperr):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=TINTE)
        x += d.textlength(ch, font=f) + sperr
    return x


def folie(cfg):
    c = Image.new('RGB', (W, H), PAPIER)
    d = ImageDraw.Draw(c)
    bw, bh = 720, 1000
    x0 = W - 55 - bw if cfg['rechts'] else 55
    y0 = 230
    foto = ImageOps.fit(ImageOps.exif_transpose(Image.open(os.path.join(Q, cfg['foto']))).convert('RGB'), (bw, bh), Image.LANCZOS, centering=cfg['fokus'])
    c.paste(foto, (x0, y0))
    ft = F(92); sperr = 14
    tw = sum(d.textlength(ch, font=ft) + sperr for ch in cfg['titel']) - sperr
    if cfg.get('oben'):  # unruhiges Foto: Titel über dem Bild, rechtsbündig
        gesperrt(d, (x0 + bw + 160 - tw, y0 - 135), cfg['titel'], ft, sperr)
    else:
        tx = x0 - 230 if cfg['rechts'] else x0 + bw + 230 - tw
        gesperrt(d, (tx, y0 + 260), cfg['titel'], ft, sperr)
    f = F(50); y = y0 + bh + 90
    for z in umbruch(d, cfg['text'], f, W - 180):
        d.text((W / 2, y), z, font=f, fill=TINTE, anchor='ma'); y += 72
    L = m.logo(230, TINTE)
    c.paste(L, ((W - L.width) // 2, H - 210), L)
    return c


if __name__ == '__main__':
    bilder = [folie(f) for f in FOLIEN]
    for i, b in enumerate(bilder, 1):
        b.save(os.path.join(OUT, f'story_{i:02d}_9x16.jpg'), quality=94)
    u = Image.new('RGB', (W + 30, H // 2 + 20), 'white')
    for i, b in enumerate(bilder):
        u.paste(b.resize((W // 2, H // 2)), (10 + i * (W // 2 + 10), 10))
    u.save(os.path.join(OUT, 'uebersicht.jpg'), quality=90)
    print('ok')
