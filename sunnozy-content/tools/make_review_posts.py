"""Instagram-Posts mit echten Kundenbewertungen (Wunsch der Nutzerin vom 21.12.2026).

Stil nach ihrer Pinterest-Referenz «What They Said», Titel «What our Lovely Clients Said»: weichgezeichnetes Foto als Hintergrund, grosser Titel
(Serifenschrift + Schreibschrift), helle Karten in Schreibmaschinenschrift mit fünf Sternen und Büroklammer.
Kein «Mit KI erstellt» im Bild (Wunsch der Nutzerin); beim Posten den KI-Schalter in Instagram einschalten.

Bewertungen: echt, von den Produktseiten auf sunnozy.ch (Judge.me), alle 5 Sterne. Deutsche und französische
Texte sind ins Englische übersetzt und auf der Karte als «translated from …» markiert.

    python3 tools/make_review_posts.py          → posts/review/review_<nr>_4x5.jpg und review_reel_9x16.mp4
"""
import os, sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m

ROOT = m.ROOT
OUT = os.path.join(m.POSTS, 'review')
Q = os.path.join(OUT, 'quelle')
F = lambda n, g: ImageFont.truetype(os.path.join(ROOT, 'fonts', n), int(g))
SERIF, SCRIPT, TYPE = 'instrumentserif.ttf', 'greatvibes.ttf', 'courierprime.ttf'
KARTE, TINTE, GRAU, WEISS = (252, 250, 245), (38, 36, 34), (120, 114, 108), (255, 255, 255)
ANZAHL = 19   # «5,0 von 5 · 19 Bewertungen» auf sunnozy.ch, Stand 20.12.2026

# Bewertungen: (Text englisch, Name, Produkt kurz, Hinweis zur Übersetzung)
R = {
    'kathrin': ('Super fast processing. Very good quality. It was passed on as a gift and was very well received. '
                'I can only recommend it. Thank you!', 'Kathrin', 'Teddy Bear Set', 'translated from German'),
    'najoua': ('I love the quality of the product, flawless finish, a great idea for a useful gift, fast delivery. Thank you',
               'Najoua O.', 'Princess Set', 'translated from French'),
    'anonym': ("I'm simply pleasantly shocked: the quality is excellent, the delivery is fast, and the price is simply "
               'unbelievable. Thank you.', 'Anonymous', 'Hello World Set', None),
    'eff': ('Very kind seller with really cute products.', 'eff_g8mf', 'Teddy Bear Set', 'translated from German'),
    'mariolyg': ('Super fast shipping, everything went really well. Happy to order again. Merci',
                 'MariolyG', 'Hello Set', 'translated from German'),
    'jessica': ('Super, would buy again and again', 'Jessica', 'Hello Set', 'translated from German'),
    'monica': ('Super fast shipping and a very kind seller with really cute products.',
               'Monica', 'Hello Little Bear Set', 'translated from German'),
    'alissa': ('All great, would buy again and again', 'Alissa', 'Little and Loved Set', 'translated from German'),
}

# Feed-Posts 4:5: (Datei, Hintergrundbild, Bewertungen)
POSTS = [
    ('review_01_what_they_said', 'erstausstattung-set-teddybaer', ['anonym', 'eff', 'alissa']),
    ('review_02_teddy', 'erstausstattung-set-teddybaer', ['kathrin', 'eff']),
    ('review_03_princess', 'erstausstattung-set-princess', ['najoua']),
    ('review_04_hello', 'erstausstattung-set-hello-spitze', ['mariolyg', 'jessica']),
    ('review_05_little_sets', 'erstausstattung-set-hello-little-bear', ['monica', 'alissa']),
]


def hintergrund(name, w, h, blur=7, zoom=1.0):
    im = Image.open(os.path.join(Q, name + '.jpg')).convert('RGB')
    im = im.crop((0, int(im.height * 0.09), im.width, im.height))           # Shoplogo-Zeile oben weg
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im = im.crop((x, y, x + w, y + h)).filter(ImageFilter.GaussianBlur(blur))
    schleier = Image.new('RGB', (w, h), (236, 230, 224))
    im = Image.blend(im, schleier, 0.18)
    # oben leicht abdunkeln, damit der weisse Titel lesbar ist
    v = Image.new('L', (w, h), 0); d = ImageDraw.Draw(v)
    for i in range(int(h * 0.42)):
        d.line((0, i, w, i), fill=int(95 * (1 - i / (h * 0.42)) ** 1.6))
    return Image.composite(Image.new('RGB', (w, h), (70, 60, 52)), im, v)


def titel(c, cx, y, g=150):
    """«What our / Lovely Clients / Said»: Serifenschrift weiss, «Lovely Clients» in Schreibschrift, mit weichem Schatten
    (seit 21.12.2026 statt «What They Said», Wunsch der Nutzerin)."""
    lay = Image.new('RGBA', c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fs, fk = F(SERIF, g * 0.8), F(SCRIPT, g * 0.95)
    while d.textlength('Lovely Clients', font=fk) > c.width - 120:
        g *= 0.95; fs, fk = F(SERIF, g * 0.8), F(SCRIPT, g * 0.95)
    d.text((cx, y), 'What our', font=fs, fill=WEISS, anchor='mt')
    y2 = y + g * 0.62
    bk = d.textlength('Lovely Clients', font=fk)
    d.text((cx, y2), 'Lovely Clients', font=fk, fill=WEISS, anchor='mt')
    y3 = y2 + g * 0.78
    d.text((cx + bk / 2 - g * 0.1, y3), 'Said', font=fs, fill=WEISS, anchor='rt')
    maske = lay.split()[3].point(lambda a: int(a * 0.45)).filter(ImageFilter.GaussianBlur(10))
    c.paste(Image.new('RGB', c.size, (40, 30, 24)), (0, 4), maske)
    c.alpha_composite(lay)
    return y3 + g * 0.85


def umbruch(d, text, font, breite):
    zeilen, z = [], ''
    for w in text.split():
        t = (z + ' ' + w).strip()
        if d.textlength(t, font=font) <= breite or not z:
            z = t
        else:
            zeilen.append(z); z = w
    return zeilen + [z]


def sterne(d, x, y, r=15, ab=38, farbe=TINTE):
    for i in range(5):
        x0 = x + i * ab + r
        pts = [(x0 + (r if k % 2 == 0 else r * 0.45) * math.sin(k * math.pi / 5),
                y - (r if k % 2 == 0 else r * 0.45) * math.cos(k * math.pi / 5)) for k in range(10)]
        d.polygon(pts, fill=farbe)


def klammer(h=150):
    """Büroklammer aus Draht (RGBA, senkrecht)."""
    s = 4
    im = Image.new('RGBA', (60 * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    farbe, b = (150, 150, 152, 255), 4 * s
    d.rounded_rectangle((6 * s, 4 * s, 54 * s, (h - 4) * s), radius=24 * s, outline=farbe, width=b)
    d.rounded_rectangle((16 * s, 18 * s, 44 * s, (h - 40) * s), radius=14 * s, outline=farbe, width=b)
    d.rectangle((40 * s, (h - 60) * s, 58 * s, h * s), fill=(0, 0, 0, 0))   # inneren Bogen öffnen
    d.line((44 * s, 60 * s, 44 * s, (h - 60) * s), fill=farbe, width=b)
    return im.resize((60, h), Image.LANCZOS)


def karte(key, breite, g=34):
    text, name, produkt, hinweis = R[key]
    probe = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    ft = F(TYPE, g)
    zeilen = umbruch(probe, text, ft, breite - 110)
    hoehe = 70 + len(zeilen) * int(g * 1.32) + 150 + (34 if hinweis else 0)
    k = Image.new('RGBA', (breite, hoehe), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, breite - 1, hoehe - 1), radius=16, fill=KARTE + (255,))
    y = 60
    for z in zeilen:
        d.text((55, y), z, font=ft, fill=TINTE); y += int(g * 1.32)
    y += 40
    sterne(d, 75, y + 4)
    y += 44
    d.text((75, y), f'— {name} · {produkt}', font=F(TYPE, g * 0.78), fill=TINTE)
    if hinweis:
        d.text((75, y + 40), f'({hinweis})', font=F(TYPE, g * 0.6), fill=GRAU)
    return k


def setzen(c, k, x, y, winkel, mit_klammer=None):
    """Karte mit weichem Schatten gedreht einsetzen; optional Büroklammer oben ('l' oder 'r')."""
    k = k.copy()
    if mit_klammer:
        kl = klammer(int(k.height * 0.42) if k.height < 330 else 140)
        kx = 70 if mit_klammer == 'l' else k.width - 140
        rand = Image.new('RGBA', (k.width, k.height + 60), (0, 0, 0, 0)); rand.paste(k, (0, 60), k)
        rand.paste(kl, (kx, 0), kl); k = rand; y -= 60
    r = k.rotate(winkel, resample=Image.BICUBIC, expand=True)
    pad = 50
    maske = Image.new('L', (r.width + 2 * pad, r.height + 2 * pad), 0)
    maske.paste(r.split()[3].point(lambda a: int(a * 0.30)), (pad, pad))
    maske = maske.filter(ImageFilter.GaussianBlur(14))
    c.paste(Image.new('RGB', maske.size, (30, 22, 16)), (x + 6 - pad, y + 14 - pad), maske)
    c.alpha_composite(r, (max(0, x), max(0, y)))
    return y + r.height


def fusszeile(c, y, farbe=WEISS):
    d = ImageDraw.Draw(c)
    txt = f'5.0 / 5 · {ANZAHL} reviews on sunnozy.ch'
    f = F(TYPE, 28)
    b = d.textlength(txt, font=f)
    d.rounded_rectangle((c.width / 2 - b / 2 - 26, y - 26, c.width / 2 + b / 2 + 26, y + 26), radius=26, fill=KARTE)
    d.text((c.width / 2, y), txt, font=f, fill=TINTE, anchor='mm')


def post(datei, bild, keys, W=1080, H=1350):
    c = hintergrund(bild, W, H).convert('RGBA')
    y = titel(c, W / 2, 30, 150 if len(keys) > 2 else 170) + 10
    platz = H - 150 - y
    g = 32 if len(keys) > 2 else 36
    while True:
        karten = [karte(k, 840 if len(keys) > 2 else (760 if len(keys) > 1 else 820), g) for k in keys]
        summe = sum(k.height for k in karten)
        if summe + 60 * len(karten) - 45 * (len(karten) - 1) <= platz or g <= 24:
            break
        g -= 1
    luecke = max(-45, min(40, (platz - summe) // max(1, len(karten))))
    if len(keys) == 1:
        y += (platz - summe) // 2 - 40
    xs = [70, 150, 100] if len(keys) > 2 else [120, 200]
    wi = [2.2, -1.6, 1.2]
    kl = ['r', None, 'l']
    for i, k in enumerate(karten):
        x = (W - k.width) // 2 if len(keys) == 1 else xs[i]
        unten = setzen(c, k, x, int(y), wi[i] if len(keys) > 1 else 1.4, kl[i] if len(keys) > 1 else 'r')
        y = unten + luecke
    fusszeile(c, H - 50)
    return c.convert('RGB')


# ---------- Reel 9:16 ----------

def reel(pfad, bild='erstausstattung-set-teddybaer', keys=('kathrin', 'najoua', 'anonym'), dauer=9.0, fps=30):
    W, H = 1080, 1920
    karten = [karte(k, 860, 32) for k in keys]
    einsatz = [1.0, 2.9, 4.8]
    xs, wi, kl = [100, 170, 120], [2.2, -1.6, 1.2], ['r', None, 'l']
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps),
                           '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', pfad],
                          stdin=subprocess.PIPE)
    basis = Image.open(os.path.join(Q, bild + '.jpg')).convert('RGB')
    n = int(dauer * fps)
    for i in range(n):
        t = i / fps
        zoom = 1.0 + 0.06 * t / dauer
        c = hintergrund(bild, W, H, blur=8, zoom=zoom).convert('RGBA')
        # Titel blendet in der ersten Sekunde ein
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        y = titel(lay, W / 2, 110, 170) + 30
        a = min(1, t / 0.6)
        lay.putalpha(lay.split()[3].point(lambda v: v * a))
        c.paste(lay, (0, 0), lay)
        for j, k in enumerate(karten):
            p = (t - einsatz[j]) / 0.45
            if p <= 0:
                y += k.height - 10; continue
            p = min(1, p); e = 1 - (1 - p) ** 3
            yy = int(y - 120 * (1 - e))
            kk = k.copy(); kk.putalpha(kk.split()[3].point(lambda v: v * e))
            unten = setzen(c, kk, xs[j], yy, wi[j], kl[j])
            y = unten - int(120 * (1 - e)) - 10
        if t > 6.2:
            fusszeile(c, H - 80)
        ff.stdin.write(c.convert('RGB').tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    nur = sys.argv[1:]
    for datei, bild, keys in POSTS:
        if not nur or datei in nur:
            post(datei, bild, keys).save(os.path.join(OUT, datei + '_4x5.jpg'), quality=93)
            print(datei)
    if not nur or 'reel' in nur:
        from endfolie import anhaengen
        p = os.path.join(OUT, 'review_reel_9x16.mp4')
        if os.path.exists(p):
            os.remove(p)
        reel(p)
        anhaengen(p, (os.path.join(Q, 'erstausstattung-set-teddybaer.jpg'), 'ohne_logo'), 'Our lovely clients', f'5.0 / 5 · {ANZAHL} reviews')
        print('reel')
