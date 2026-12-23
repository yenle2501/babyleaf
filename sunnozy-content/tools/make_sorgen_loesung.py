"""«Eure Sorgen / unsere Lösung» – Instagram-Post für werdende Eltern (Wunsch der Nutzerin vom 23.12.2026).

Design nach ihrer Referenz «your problems / our solution»: beiger Hintergrund, links Sprechblasen mit typischen
Sorgen, rechts das Produkt, dazwischen eine feine Linie. Text auf DEUTSCH (ausdrücklicher Wunsch).
Sorgen aus der Recherche (reports/Sorgen werdender Eltern Erstausstattung.md), Antworten nur mit belegten
Angaben aus der Shopify-Beschreibung von «Erstausstattung-Set «little and cute» Hase – Lila, 6-teilig».

    python3 tools/make_sorgen_loesung.py   → posts/sorgen-loesung/sorgen_<nr>_4x5.jpg + uebersicht.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m

ROOT = m.ROOT
OUT = os.path.join(m.POSTS, 'sorgen-loesung')
F = lambda n, g: ImageFont.truetype(os.path.join(ROOT, 'fonts', n), int(g))
W, H = 1080, 1350
BG, BLASE, TINTE, GRAU = (234, 228, 218), (217, 210, 199), (34, 26, 24), (70, 62, 58)
SERIF, KURSIV, SANS = 'fraunces-400.ttf', 'instrumentserif.ttf', 'nunitosans-400.ttf'
FOTO = os.path.join(OUT, 'quelle', 'set_hase_lila.jpg')

SORGEN = [
    'Wie viel brauchen wir wirklich?\nJede sagt etwas anderes.',
    '50, 56 oder 62? Wir wissen\nja nicht, wie gross es wird.',
    'Die Hälfte ist zu klein,\nbevor sie getragen wurde.',
    'Ist das weich genug für\ndie zarte Haut?',
    'Alles vorwaschen? Und wie?',
]
ANTWORTEN = [
    ('6 Teile, fertig abgestimmt', 'Strampler, Body, Fusshose, Mütze,\nKapuzentuch und Lätzchen in einem Set.'),
    ('Grösse nach Alter', '0–3 oder 3–6 Monate statt Rätseln\nzwischen 50, 56 und 62.'),
    ('Lieber eine Nummer grösser', 'Babys wachsen schneller als gedacht.\nIm Zweifel 3–6 Monate wählen.'),
    ('100 % Baumwolle', 'Weich und hautfreundlich, mit Druckknöpfen\nfür schnelles An- und Ausziehen.'),
    ('Einfache Pflege', 'Vor dem ersten Tragen waschen,\nbei 30 °C, nicht in den Trockner.'),
]


def kopf(c, d, klein, gross, x_mitte, oval=False):
    fk, fg = F(KURSIV, 50), F(SERIF, 70)
    while d.textlength(gross, font=fg) > (330 if oval else 420):
        fg = F(SERIF, fg.size - 2)
    wg = d.textlength(gross, font=fg)
    xg = x_mitte - wg / 2
    d.text((xg + 16, 110), klein, font=fk, fill=TINTE)
    d.text((xg, 152), gross, font=fg, fill=TINTE)
    if oval:
        b = d.textbbox((xg, 152), gross, font=fg)
        d.ellipse((b[0] - 24, b[1] - 16, b[2] + 24, b[3] + 14), outline=TINTE, width=2)
        d.line((b[2] - 20, b[1] - 22, b[2] + 40, b[1] - 22), fill=TINTE, width=2)


def blase(c, x, y, text):
    f = F(SANS, 29)
    d = ImageDraw.Draw(c)
    b = d.multiline_textbbox((0, 0), text, font=f, spacing=10)
    bw, bh = b[2] + 56, b[3] + 44
    d.rounded_rectangle((x, y, x + bw, y + bh), radius=30, fill=BLASE)
    d.polygon([(x + 26, y + bh - 2), (x + 54, y + bh - 2), (x + 30, y + bh + 22)], fill=BLASE)
    d.multiline_text((x + 28, y + 20), text, font=f, fill=GRAU, spacing=10)
    return bh


def foto(c, x, y, w):
    im = Image.open(FOTO).convert('RGB')
    h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), radius=26, fill=255)
    sch = Image.new('L', (w + 80, h + 80), 0)
    ImageDraw.Draw(sch).rounded_rectangle((40, 50, w + 40, h + 50), radius=26, fill=70)
    sch = sch.filter(ImageFilter.GaussianBlur(18))
    c.paste((150, 138, 124), (x - 40, y - 40), sch)
    c.paste(im, (x, y), mask)
    return h


def logo(c, y, breite=200):
    L = m.logo(breite, TINTE)
    c.paste(L, ((W - L.width) // 2, int(y)), L)


def folie1():
    c = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(c)
    d.line((W // 2, 110, W // 2, H - 110), fill=TINTE, width=2)
    kopf(c, d, 'eure', 'Sorgen', W * 0.25 + 10)
    kopf(c, d, 'unsere', 'Lösung', W * 0.75, oval=True)
    y = 330
    for s in SORGEN:
        y += blase(c, 56, y, s) + 66
    h = foto(c, 590, 330, 450)
    f = F(SANS, 24)
    t = 'Erstausstattung-Set «little and cute»'
    d.text((815 - d.textlength(t, font=f) / 2, 330 + h + 26), t, font=f, fill=GRAU)
    t2 = '6 Teile · 100 % Baumwolle'
    d.text((815 - d.textlength(t2, font=f) / 2, 330 + h + 60), t2, font=f, fill=GRAU)
    return c


def folie2():
    c = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(c)
    fk, fg = F(KURSIV, 50), F(SERIF, 70)
    t1, t2 = 'so hilft', 'unser Set'
    d.text(((W - d.textlength(t1, font=fk)) / 2, 96), t1, font=fk, fill=TINTE)
    d.text(((W - d.textlength(t2, font=fg)) / 2, 142), t2, font=fg, fill=TINTE)
    y = 330
    fn, ft, fz = F(KURSIV, 64), F(SERIF, 38), F(SANS, 28)
    for i, ((titel, text), sorge) in enumerate(zip(ANTWORTEN, SORGEN)):
        d.text((110, y - 8), str(i + 1), font=fn, fill=TINTE)
        d.text((190, y), titel, font=ft, fill=TINTE)
        d.multiline_text((190, y + 54), text, font=fz, fill=GRAU, spacing=8)
        y += 170
        if i < 4:
            d.line((190, y - 22, W - 110, y - 22), fill=(200, 192, 180), width=1)
    logo(c, H - 130)
    return c


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    bilder = [folie1(), folie2()]
    for i, b in enumerate(bilder, 1):
        b.save(os.path.join(OUT, f'sorgen_{i:02d}_4x5.jpg'), quality=94)
    u = Image.new('RGB', (W + 40, H // 2 + 20), 'white')
    for i, b in enumerate(bilder):
        u.paste(b.resize((W // 2, H // 2)), (10 + i * (W // 2 + 20), 10))
    u.save(os.path.join(OUT, 'uebersicht.jpg'), quality=90)
    print('ok', OUT)
