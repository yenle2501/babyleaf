"""«About us»-Karussell für Instagram (Wunsch der Nutzerin vom 21.12.2026).

Design nach ihrer Pinterest-Referenz «Who Are We?»: dunkelroter Hintergrund, cremefarbener Papierzettel mit gerollten
Ecken, oben eine rote Pinnadel, Text in roter Serifenschrift. 1080 × 1350 (4:5), Texte englisch.
Nur belegte Aussagen: Bewertungen (sunnozy.ch), Versand/Rückgabe (Ankündigungsleiste im Shop), verschickt aus Baden.

    python3 tools/make_about_us.py      → posts/about-us/about_<nr>_4x5.jpg + uebersicht.jpg
"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m

ROOT = m.ROOT
OUT = os.path.join(m.POSTS, 'about-us')
F = lambda n, g: ImageFont.truetype(os.path.join(ROOT, 'fonts', n), int(g))
W, H = 1080, 1350
ROT, ROT_D, PAPIER, TINTE = (112, 26, 36), (86, 18, 27), (246, 240, 230), (122, 30, 40)
TITEL, TEXT = 'fraunces-600.ttf', 'fraunces-400.ttf'


def hintergrund():
    c = Image.new('RGB', (W, H), ROT)
    # leichte Vignette
    v = Image.new('L', (W, H), 0); d = ImageDraw.Draw(v)
    d.ellipse((-W * 0.3, -H * 0.25, W * 1.3, H * 1.25), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(c, Image.new('RGB', (W, H), ROT_D), v)


def zettel(bw, bh, rolle=70):
    """Papierzettel (RGBA) mit gerollter Ecke oben rechts und unten links."""
    s = 2
    w, h, r = bw * s, bh * s, rolle * s
    maske = Image.new('L', (w, h), 0); d = ImageDraw.Draw(maske)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=14 * s, fill=255)
    # Ecken weg, wo sich das Papier rollt
    d.pieslice((w - 2 * r, -r * 0.2, w + r * 0.2, 2 * r - r * 0.2), 0, 360, fill=255)
    ecke = Image.new('L', (w, h), 0); de = ImageDraw.Draw(ecke)
    de.polygon([(w - r, 0), (w, 0), (w, r)], fill=255)
    de.polygon([(0, h - r), (0, h), (r, h)], fill=255)
    maske = ImageChops.subtract(maske, ecke)
    # Papier mit feiner Körnung
    random.seed(7)
    papier = Image.new('RGB', (w, h), PAPIER)
    korn = Image.effect_noise((w, h), 10).filter(ImageFilter.GaussianBlur(1.2))
    papier = Image.blend(papier, Image.merge('RGB', [korn] * 3).point(lambda v: v), 0.035)
    # sanfter Verlauf (oben heller, unten etwas dunkler)
    verl = Image.new('L', (w, h)); dv = ImageDraw.Draw(verl)
    for y in range(h):
        dv.line((0, y, w, y), fill=int(22 * y / h))
    papier = Image.composite(Image.new('RGB', (w, h), (222, 212, 198)), papier, verl)
    z = papier.convert('RGBA'); z.putalpha(maske)
    dz = ImageDraw.Draw(z)
    # gerollte Ecken: umgeklapptes Eselsohr mit Verlauf und weichem Schatten darunter
    for ohr, kante in ((([w - r, 0], [w, r], [w - r * 1.05, r * 1.05]), 'or'),
                       (([0, h - r], [r, h], [r * 1.05, h - r * 1.05]), 'ul')):
        schatten = Image.new('L', (w, h), 0)
        ImageDraw.Draw(schatten).polygon([tuple(p) for p in ohr], fill=150)
        schatten = schatten.filter(ImageFilter.GaussianBlur(9 * s))
        z = Image.composite(Image.new('RGBA', (w, h), (110, 92, 80, 255)), z, ImageChops.multiply(schatten, maske))
        lappen = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dl = ImageDraw.Draw(lappen)
        dl.polygon([tuple(p) for p in ohr], fill=(255, 255, 255, 255))
        verlauf = Image.new('RGB', (w, h), (236, 228, 216)); dv = ImageDraw.Draw(verlauf)
        x0, y0 = ohr[2]
        for i in range(0, int(r * 1.1), 2):
            t = i / (r * 1.1)
            farbe = tuple(int(a + (b - a) * t) for a, b in zip((214, 204, 190), (252, 248, 242)))
            if kante == 'or':
                dv.line((x0 + i, y0 - i - r, x0 + i + r, y0 - i), fill=farbe, width=3)
            else:
                dv.line((x0 - i - r, y0 + i, x0 - i, y0 + i + r), fill=farbe, width=3)
        lappen = Image.composite(verlauf.convert('RGBA'), lappen, lappen.split()[3])
        z.alpha_composite(lappen)
    return z.resize((bw, bh), Image.LANCZOS)


def nadel(g=70):
    """Rote Pinnadel von vorne (RGBA)."""
    s = 4; w, h = g * s, int(g * 1.5) * s
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = w // 2
    d.rounded_rectangle((cx - w * 0.16, h * 0.34, cx + w * 0.16, h * 0.78), radius=w * 0.08, fill=(118, 22, 32))
    d.ellipse((cx - w * 0.36, h * 0.64, cx + w * 0.36, h * 0.92), fill=(104, 18, 28))
    d.ellipse((cx - w * 0.42, h * 0.02, cx + w * 0.42, h * 0.5), fill=(132, 28, 40))
    d.ellipse((cx - w * 0.26, h * 0.08, cx - w * 0.02, h * 0.24), fill=(176, 70, 80))
    return im.resize((g, int(g * 1.5)), Image.LANCZOS)


def blatt(c, bw=880, bh=1060):
    x, y = (W - bw) // 2, (H - bh) // 2 + 20
    z = zettel(bw, bh)
    maske = Image.new('L', (W, H), 0); maske.paste(z.split()[3].point(lambda a: int(a * 0.55)), (x + 10, y + 24))
    c.paste(Image.new('RGB', (W, H), (40, 6, 10)), (0, 0), maske.filter(ImageFilter.GaussianBlur(22)))
    c.paste(z, (x, y), z)
    n = nadel(78)
    sch = Image.new('L', (W, H), 0); sch.paste(n.split()[3].point(lambda a: int(a * 0.5)), (W // 2 - 39 + 10, y + 34 + 14))
    c.paste(Image.new('RGB', (W, H), (60, 20, 20)), (0, 0), sch.filter(ImageFilter.GaussianBlur(6)))
    c.paste(n, (W // 2 - 39, y + 34), n)
    return x, y, bw, bh


def zeilen(d, text, font, breite):
    out = []
    for absatz in text.split('\n'):
        z = ''
        for w in absatz.split():
            t = (z + ' ' + w).strip()
            if d.textlength(t, font=font) <= breite or not z:
                z = t
            else:
                out.append(z); z = w
        out.append(z)
    return out


def logo(c, y):
    L = m.logo(240, TINTE)
    c.paste(L, ((W - L.width) // 2, int(y)), L)


def folie_titel():
    c = hintergrund(); x, y, bw, bh = blatt(c); d = ImageDraw.Draw(c)
    gr, kl, fr = F(TITEL, 165), F(TITEL, 104), F(TITEL, 300)
    cy = y + bh * 0.47
    bw1, bw2 = d.textlength('Who', font=gr), d.textlength('Are', font=kl)
    breite = bw1 + 20 + bw2 + 30 + d.textlength('?', font=fr)
    x0 = W / 2 - breite / 2
    d.text((x0, cy), 'Who', font=gr, fill=TINTE, anchor='ls')
    d.text((x0 + bw1 + 20, cy), 'Are', font=kl, fill=TINTE, anchor='ls')
    d.text((x0 + bw1 + 20 + bw2 - 10, cy + 170), 'We', font=gr, fill=TINTE, anchor='rs')
    d.text((x0 + bw1 + 20 + bw2 + 30, cy + 170), '?', font=fr, fill=TINTE, anchor='ls')
    logo(c, y + bh - 120)
    return c


def folie_text(kopf, text, liste=None, fuss=None):
    c = hintergrund(); x, y, bw, bh = blatt(c); d = ImageDraw.Draw(c)
    fk = F(TITEL, 92)
    ft = F(TEXT, 46)
    hoehe = len(zeilen(d, kopf, fk, bw - 160)) * 106 + 120 + (len(zeilen(d, text, ft, bw - 180)) * 62 + 30 if text else 0) \
        + sum(len(zeilen(d, p_, ft, bw - 240)) * 60 + 24 for p_ in (liste or [])) + (80 if fuss else 0)
    yy = max(y + 150, y + 120 + (bh - 260 - hoehe) / 2)
    for z in zeilen(d, kopf, fk, bw - 160):
        d.text((W / 2, yy), z, font=fk, fill=TINTE, anchor='mt'); yy += 106
    yy += 30
    d.line((W / 2 - 60, yy, W / 2 + 60, yy), fill=TINTE, width=3); yy += 60
    if text:
        for z in zeilen(d, text, ft, bw - 180):
            d.text((W / 2, yy), z, font=ft, fill=TINTE, anchor='mt'); yy += 62
        yy += 30
    for punkt in liste or []:
        for i, z in enumerate(zeilen(d, punkt, ft, bw - 240)):
            if i == 0:
                d.ellipse((x + 112, yy + 23, x + 128, yy + 39), fill=TINTE)
            d.text((x + 156, yy), z, font=ft, fill=TINTE); yy += 60
        yy += 24
    if fuss:
        d.text((W / 2, yy + 20), fuss, font=F(TEXT, 38), fill=(150, 90, 90), anchor='mt')
    logo(c, y + bh - 120)
    return c


FOLIEN = [
    ('about_01_who_are_we', folie_titel, ()),
    ('about_02_hi', folie_text, ("Hi, we're sunnozy 🤍".replace(' 🤍', ''),
                                 'A small online shop for soft baby clothes and newborn sets, made for the very first months.\n'
                                 'Every set is put together with love, so you can gift it or keep it.')),
    ('about_03_what_we_make', folie_text, ('What we make', None,
                                           ['Newborn sets from 3 to 8 pieces', 'Sleepsuits, bodysuits and trousers',
                                            'Hats, socks and muslin cloths', 'Mostly 100% cotton: soft on tiny skin'])),
    ('about_04_why_parents', folie_text, ('Why parents order', None,
                                          ['5.0 / 5 from 19 reviews', 'Shipped from Baden in 1–2 working days',
                                           'Free shipping in Switzerland from CHF 50',
                                           '14-day returns'])),
    ('about_05_say_hi', folie_text, ('Come say hi', 'Follow along for new sets, little details and first moments.\n'
                                                    'Shop at sunnozy.ch · link in bio', None, '@sunnozy')),
]

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    bilder = []
    for datei, fn, args in FOLIEN:
        im = fn(*args); im.save(os.path.join(OUT, datei + '_4x5.jpg'), quality=93); bilder.append(im); print(datei)
    u = Image.new('RGB', (len(bilder) * 432, 540))
    for i, im in enumerate(bilder):
        u.paste(im.resize((432, 540)), (i * 432, 0))
    u.save(os.path.join(OUT, 'uebersicht.jpg'), quality=88)
