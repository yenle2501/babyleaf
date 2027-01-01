"""Instagram-Post «Happy New Year 2027» für sunnozy (Wunsch der Nutzerin vom 01.01.2027).

Stil nach ihrer Vorlage: Creme-Fläche, oben Feuerwerk, gesperrte Zeile «HAPPY NEW YEAR», riesige rote 2027 in einer
schmalen, fetten Schrift (Anton), kleine Funkelsterne, darunter ein Satz, Fusszeile mit Instagram-Name und Shop.
Schriften Anton und Montserrat: Google Fonts, OFL. 1080 × 1350, Englisch und Deutsch.

    python3 tools/make_neujahr_2027.py   → posts/neujahr-2027/neujahr_2027_{en,de}_4x5.jpg
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m

FONTS = os.path.join(m.ROOT, 'fonts')
OUT = os.path.join(m.POSTS, 'neujahr-2027')
W, H = 1080, 1350
CREME, ROT, SCHWARZ = (242, 236, 227), (152, 42, 42), (28, 26, 25)
FT = lambda n, g: ImageFont.truetype(os.path.join(FONTS, n), g)

TEXTE = {
    'en': dict(oben='HAPPY NEW YEAR', a='A new year,', b='a soft beginning!', tag='#HappyNewYear'),
    'de': dict(oben='FROHES NEUES JAHR', a='Ein neues Jahr,', b='ein weicher Anfang!', tag='#FrohesNeuesJahr'),
}


def feuerwerk(c, cx, cy):
    S = 2
    big = Image.new('RGBA', (W * S, 360 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    random.seed(27)
    farben = [(176, 86, 86), (205, 150, 150), (150, 60, 60), (225, 195, 190)]
    for (dx, dy, r, f) in [(-120, 40, 95, 0), (-20, -10, 80, 1), (40, 70, 100, 2), (140, 20, 85, 3), (130, 95, 60, 0)]:
        dx, dy, r = dx * 0.7, dy * 0.7, r * 0.62
        x0, y0 = (cx + dx) * S, (cy + dy) * S
        for i in range(140):
            w = random.uniform(0, 2 * math.pi); r1 = random.uniform(0.15, 0.4) * r; r2 = random.uniform(0.7, 1.0) * r
            col = farben[(f + i) % 4] + (random.randint(120, 230),)
            d.line((x0 + r1 * S * math.cos(w), y0 + r1 * S * math.sin(w), x0 + r2 * S * math.cos(w), y0 + r2 * S * math.sin(w)), fill=col, width=S)
            if random.random() < 0.3:
                px, py = x0 + (r2 + 6) * S * math.cos(w), y0 + (r2 + 6) * S * math.sin(w)
                d.ellipse((px - S, py - S, px + S, py + S), fill=col)
    for i in range(40):  # Schweif
        y = (cy + 75 + i * 2.2) * S
        d.ellipse((cx * S - S, y - S, cx * S + S, y + S), fill=(190, 130, 130, 200 - i * 4))
    klein = big.resize((W, 360), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4))
    c.paste(klein, (0, 0), klein)


def stern(d, x, y, r, col=ROT):
    k = r * 0.22
    d.polygon([(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k), (x, y + r), (x - k, y + k), (x - r, y), (x - k, y - k)], fill=col)


def gesperrt_mitte(d, y, text, f, sperr, fill):
    tw = sum(d.textlength(ch, font=f) + sperr for ch in text) - sperr
    x = (W - tw) / 2
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sperr


def post(tx):
    c = Image.new('RGB', (W, H), CREME)
    feuerwerk(c, W // 2 - 10, 130)
    d = ImageDraw.Draw(c)
    L = m.logo(190, SCHWARZ)
    c.paste(L, (100, 110), L)
    d.text((W - 100, 128), tx['tag'], font=FT('montserrat-500.ttf', 30), fill=SCHWARZ, anchor='ra')
    # Titelzeile
    f = FT('montserrat-700.ttf', 52)
    sperr = 26
    while sum(d.textlength(ch, font=f) + sperr for ch in tx['oben']) - sperr > W - 200:
        sperr -= 2
    gesperrt_mitte(d, 280, tx['oben'], f, sperr, SCHWARZ)
    # 2027 so breit wie möglich, leicht in die Höhe gestreckt
    fz = FT('anton.ttf', 600)
    b = d.textbbox((0, 0), '2027', font=fz)
    z = Image.new('L', (b[2] - b[0] + 20, b[3] - b[1] + 20), 0)
    ImageDraw.Draw(z).text((10 - b[0], 10 - b[1]), '2027', font=fz, fill=255)
    z = z.resize((W - 190, 690), Image.LANCZOS)
    c.paste(Image.new('RGB', z.size, ROT), (95, 370), z)
    # Funkelsterne
    for x, y, r in [(330, 250, 8), (810, 250, 13), (70, 580, 10), (70, 730, 9), (125, 700, 3), (1010, 650, 3),
                    (1015, 720, 14), (990, 790, 3), (1020, 815, 3), (140, 1105, 14), (195, 1130, 4), (940, 1115, 14)]:
        stern(d, x, y, r)
    # Satz
    fa, fb = FT('montserrat-500.ttf', 40), FT('montserrat-700.ttf', 40)
    y = 1110
    gesperrt_mitte(d, y, tx['a'], fa, 5, SCHWARZ)
    gesperrt_mitte(d, y + 55, tx['b'], fb, 5, ROT)
    ff = FT('montserrat-500.ttf', 26)
    d.text((100, 1262), '@sunnozy.ch', font=ff, fill=SCHWARZ)
    d.text((W - 100, 1262), 'www.sunnozy.ch', font=ff, fill=SCHWARZ, anchor='ra')
    return c


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for sp, tx in TEXTE.items():
        post(tx).save(os.path.join(OUT, f'neujahr_2027_{sp}_4x5.jpg'), quality=94)
    print('ok')
