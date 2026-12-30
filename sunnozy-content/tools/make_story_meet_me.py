"""Instagram-Story «Meet me» mit Gründer Alexander (Wunsch der Nutzerin vom 30.12.2026).

Design nach ihrer Pinterest-Referenz: helles Papier, Foto versetzt, Titel in gesperrten Serifen-Versalien über der
Fotokante, darunter zentrierter Fliesstext (Cormorant). 1080 × 1920, auf Deutsch (Wunsch der Nutzerin). Alexander ist nicht Gründer, sondern eines der Gesichter hinter sunnozy Schweiz.
Fotos: von der Nutzerin geschickt (quelle/). Aussagen nur aus dem Shop (meist 100 % Baumwolle, verschickt aus Baden).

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
    dict(foto='alexander_portrait.jpg', titel=['MEET ME'], rechts=True, fokus=(0.5, 0.25),
         text="Hallo, ich bin Alexander: Software Engineer, Ehemann und Papa. Als wir selbst Eltern wurden, haben "
              "wir gemerkt, wie viel Zeit die Suche nach schönen, weichen Babykleidern kostet. So ist sunnozy Schweiz "
              "entstanden: liebevolle Sets, verschickt aus Baden."),
    dict(foto='alexander_berge.jpg', titel=['UNSERE MISSION'], rechts=False, fokus=(0.5, 0.55),
         text="Die kleinen Momente sind die grossen. Wir möchten, dass sich dein Baby vom ersten Tag an wohlfühlt "
              "und du dir um eine Sache weniger Gedanken machen musst."),
    dict(foto=('shop', 'erstausstattung-set-teddybaer.jpg'), titel=['UNSERE VISION'], rechts=True, fokus=(0.5, 0.5),
         text="Eltern in der ganzen Schweiz sollen entspannt in die erste Zeit mit ihrem Baby starten: mit Kleidern, "
              "die weich sind, schön aussehen und einfach passen."),
]
SHOP = os.path.join(m.POSTS, 'coming-soon', 'ads', 'shopbilder')
SLOGAN = 'Weich vom ersten Tag an.'
SCHLUSS_FOTO = 'erstausstattung-set-princess.jpg'


def foto_laden(spez):
    if isinstance(spez, tuple):  # Shop-Bild: Shop-Logo oben links wegschneiden
        import endfolie
        return endfolie.bild_laden((os.path.join(SHOP, spez[1]), 'ohne_logo'))
    return ImageOps.exif_transpose(Image.open(os.path.join(Q, spez))).convert('RGB')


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


def titel(d, zeilen, y_unten, max_b=940):
    g = 92
    while True:
        ft = F(g); sperr = max(6, g // 7)
        breiten = [sum(d.textlength(ch, font=ft) + sperr for ch in z) - sperr for z in zeilen]
        if max(breiten) <= max_b:
            break
        g -= 2
    zh = int(g * 1.15)
    y = y_unten - zh * len(zeilen)
    for z, tw in zip(zeilen, breiten):
        gesperrt(d, ((W - tw) / 2, y), z, ft, sperr); y += zh


def folie(cfg):
    c = Image.new('RGB', (W, H), PAPIER)
    d = ImageDraw.Draw(c)
    bw, bh = 720, 920
    x0 = W - 55 - bw if cfg['rechts'] else 55
    y0 = 360
    foto = ImageOps.fit(foto_laden(cfg['foto']), (bw, bh), Image.LANCZOS, centering=cfg['fokus'])
    c.paste(foto, (x0, y0))
    titel(d, cfg['titel'], y0 - 40)
    f = F(46); y = y0 + bh + 70
    for z in umbruch(d, cfg['text'], f, W - 160):
        d.text((W / 2, y), z, font=f, fill=TINTE, anchor='ma'); y += 64
    return c  # Logo kommt auf die Schlussfolie


def schluss():
    """Foto oben, darunter grosses Logo, «SCHWEIZ» und Slogan."""
    c = Image.new('RGB', (W, H), PAPIER)
    d = ImageDraw.Draw(c)
    foto = ImageOps.fit(foto_laden(('shop', SCHLUSS_FOTO)), (W - 110, 1050), Image.LANCZOS)
    c.paste(foto, (55, 110))
    L = m.logo(560, TINTE)
    y = 1240
    c.paste(L, ((W - L.width) // 2, y), L)
    y += L.height + 40
    ft = F(50); sperr = 20
    tw = sum(d.textlength(ch, font=ft) + sperr for ch in 'SCHWEIZ') - sperr
    gesperrt(d, ((W - tw) / 2, y), 'SCHWEIZ', ft, sperr)
    y += 110
    d.line((W / 2 - 60, y, W / 2 + 60, y), fill=TINTE, width=2)
    d.text((W / 2, y + 40), SLOGAN, font=ImageFont.truetype(os.path.join(ROOT, 'fonts', 'cormorantI.ttf'), 62)
           if os.path.exists(os.path.join(ROOT, 'fonts', 'cormorantI.ttf')) else F(62), fill=TINTE, anchor='ma')
    d.text((W / 2, y + 140), 'sunnozy.ch', font=F(44), fill=TINTE, anchor='ma')
    return c


if __name__ == '__main__':
    bilder = [folie(f) for f in FOLIEN] + [schluss()]
    for i, b in enumerate(bilder, 1):
        b.save(os.path.join(OUT, f'story_{i:02d}_9x16.jpg'), quality=94)
    u = Image.new('RGB', (len(bilder) * (W // 2 + 10) + 10, H // 2 + 20), 'white')
    for i, b in enumerate(bilder):
        u.paste(b.resize((W // 2, H // 2)), (10 + i * (W // 2 + 10), 10))
    u.save(os.path.join(OUT, 'uebersicht.jpg'), quality=90)
    print('ok')
