"""Instagram-Post «Danke» zum Jahresende 2026 (Wunsch der Nutzerin vom 30.12.2026).

Stil nach ihrer Referenz: helles, leicht zerknittertes Papier, dicke rotbraune Schlaufenlinien an den Rändern,
«Danke» in Schreibschrift (Great Vibes), Brieftext in Nunito Sans, Unterschrift in Schreibschrift. 1080 × 1350, Deutsch.
Kein Gewinnspiel und keine Zahlen, die nicht belegt sind.

    python3 tools/make_danke_2026.py   → posts/danke-2026/danke_2026_4x5.jpg
"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m

FONTS = os.path.join(m.ROOT, 'fonts')
OUT = os.path.join(m.POSTS, 'danke-2026')
W, H = 1080, 1350
ROT = (152, 52, 42)
S = 2  # Supersampling für glatte Linien

ABSAETZE = [
    "2026 neigt sich dem Ende zu, und ich möchte kurz innehalten und Danke sagen: für jede Bestellung, "
    "jede liebe Nachricht und jede Bewertung, die uns auf diesem Weg begleitet hat.",
    "Was als kleine Idee begann, ist zu etwas geworden, das uns unglaublich viel bedeutet. Und das verdanken "
    "wir dir.",
    "Danke, dass du uns die ersten Outfits deines Babys anvertraust, dass du kleine Unternehmen unterstützt "
    "und Teil unserer Community bist.",
    "Wir freuen uns riesig auf 2027 mit dir!",
]


def papier():
    random.seed(7)
    g = Image.effect_noise((W // 6, H // 6), 40).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18))
    base = Image.new('RGB', (W, H), (246, 243, 238))
    falten = Image.merge('RGB', [g.point(lambda v: 238 + (v - 128) * 0.15)] * 3)
    korn = Image.effect_noise((W, H), 10).convert('RGB')
    return Image.blend(Image.blend(base, falten, 0.6), korn, 0.04)


def spline(p, n=60):
    """Catmull-Rom durch alle Punkte: so entstehen echte Schlaufen."""
    p = [p[0]] + p + [p[-1]]
    pts = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            pts.append(tuple(S * 0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                        + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return pts


def linien(c):
    big = Image.new('L', (W * S, H * S), 0)
    d = ImageDraw.Draw(big)
    kurven = [
        # oben: Linie über den Rand, Schlaufe oben rechts, dann rechts hinunter
        [(-30, -10), (200, 40), (430, 70), (640, 40), (730, 0), (700, -25), (660, 10), (700, 55), (800, 70),
         (930, 120), (990, 230), (1010, 360), (1060, 460), (1110, 500)],
        # links unten: Schlaufe am Rand, dann nach unten
        [(-30, 880), (25, 900), (30, 950), (-10, 970), (-5, 1000), (70, 1060), (130, 1170), (150, 1290), (140, 1380)],
        # unten: Schlaufe
        [(370, 1390), (420, 1260), (540, 1200), (650, 1230), (690, 1300), (630, 1330), (600, 1290), (680, 1250),
         (800, 1280), (900, 1340), (1000, 1300), (1110, 1320)],
    ]
    r = 7.5 * S
    for k in kurven:
        pts = spline(k)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            steps = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 2))
            for i in range(steps + 1):
                x = x0 + (x1 - x0) * i / steps; y = y0 + (y1 - y0) * i / steps
                d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    maske = big.resize((W, H), Image.LANCZOS)
    c.paste(Image.new('RGB', (W, H), ROT), (0, 0), maske)


def umbruch(d, text, f, breite):
    zeilen, z = [], ''
    for w in text.split():
        t = (z + ' ' + w).strip()
        if d.textlength(t, font=f) <= breite:
            z = t
        else:
            zeilen.append(z); z = w
    return zeilen + [z]


def post():
    c = papier()
    linien(c)
    d = ImageDraw.Draw(c)
    d.text((W - 210, 140), 'SUNNOZY.CH', font=ImageFont.truetype(os.path.join(FONTS, 'nunitosans-600.ttf'), 22), fill=ROT, anchor='ra')
    L = m.logo(150, ROT)
    c.paste(L, (55, 120), L)
    d.text((130, 400), 'Danke', font=ImageFont.truetype(os.path.join(FONTS, 'greatvibes.ttf'), 230), fill=ROT, anchor='ls')
    f = ImageFont.truetype(os.path.join(FONTS, 'nunitosans-400.ttf'), 33)
    y = 455
    for a in ABSAETZE:
        for z in umbruch(d, a, f, W - 280):
            d.text((140, y), z, font=f, fill=ROT); y += 44
        y += 30
    d.text((150, y + 70), 'Alexander', font=ImageFont.truetype(os.path.join(FONTS, 'greatvibes.ttf'), 80), fill=ROT, anchor='ls')
    return c


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    post().save(os.path.join(OUT, 'danke_2026_4x5.jpg'), quality=94)
    print('ok')
