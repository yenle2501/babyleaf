"""Produkt-Ads mit Preis (Vorlage der Nutzerin vom 15.12.2026, Farben für nach Weihnachten).

Aufbau wie die Vorlage (quadratisch 1080×1080):
  links  Shopify-Hauptbild (ads/shopbilder/<handle>.jpg), Shoplogo oben links weggemalt, Preis-Plakette oben links
  rechts schmale Spalte: Logo senkrecht, Alter, Name, «x pieces · 100% cotton», Lieferwagen + Gratisversand
Kein «coming soon». Texte Englisch. Preis, Grössen, Material und Gratisversand (Schweiz ab CHF 50) aus Shopify.

    python3 tools/make_coming_soon_ads.py      → posts/coming-soon/ads/<handle>.jpg
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import make_coming_soon_reels as m

ROOT = m.ROOT
ADS = os.path.join(m.POSTS, 'coming-soon', 'ads')
QUELLE = os.path.join(ADS, 'shopbilder')
FONT = lambda w, g: ImageFont.truetype(os.path.join(ROOT, 'fonts', f'nunitosans-{w}.ttf'), int(g))

# Farben nach Weihnachten: kühles, ruhiges Januar-Grau-Blau statt Rot/Grün
SPALTE, TINTE, GRAU, LINIE, PLAKETTE = (236, 239, 241), (40, 49, 58), (92, 104, 114), (196, 204, 210), (44, 56, 68)
S, LB = 1080, 775                     # Kantenlänge, Breite der Bildfläche links
GRATIS = ['free shipping in', 'Switzerland from', 'CHF 50']

# handle: (Name, Teile/Material, Alter, Preis CHF) – Stand Shopify 15.12.2026
PRODUKTE = {
    'erstausstattung-set-best-family-teddy': ('Best Family Teddy Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-bauernhof': ('Farm Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-i-love-dogs': ('I love Dogs Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-wal-blau': ('Whale Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-i-love-dad-mom': ('I love Dad Mom Set', '6 pieces · 100% cotton', '0–6 months', 30.40),
    'erstausstattung-set-dino-cool-dude': ('Cool Dude Dino Set', '6 pieces · 100% cotton', '0–6 months', 30.40),
    'erstausstattung-set-born-in-2027-rosa': ('Born in 2027 Set', '6 pieces · 100% cotton', '0–6 months', 30.40),
    'erstausstattung-set-waldbaer-creme': ('Forest Bear Set', '5 pieces · 100% cotton', '0–6 months', 28.40),
    'erstausstattung-set-eisbaer-taupe': ('Polar Bear Set', '5 pieces · 100% cotton', '0–6 months', 28.40),
    'erstausstattung-set-smile-salbeigruen': ('Smile Set', '3 pieces · 100% cotton', '0–6 months', 22.90),
    'erstausstattung-set-weltall-3-teilig': ('Little One Space Set 3-piece', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'erstausstattung-set-blumenwiese-musselin': ('Flower Meadow Set', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'erstausstattung-set-beautiful-gaensebluemchen': ('Beautiful Daisy Set', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'erstausstattung-set-little-princess-krone': ('Little Princess Crown Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-hase-rosa': ('Pink Bunny Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-gaensebluemchen': ("It's a Baby Girl Daisy Set", '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-weltall-little-one': ('Little One Space Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-hase-lila': ('Little and Cute Bunny Set', '6 pieces · 100% cotton', '0–6 months', 30.40),
    'erstausstattung-set-born-in-2027-blau': ('Born in 2027 Set blue', '6 pieces · 100% cotton', '0–6 months', 30.40),
    'erstausstattung-set-little-bear-rosa': ('Little Bear Set pink', '5 pieces · 100% cotton', '0–6 months', 28.40),
    'erstausstattung-set-little-princess-wickelbody': ('Little Princess Set', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'erstausstattung-set-i-love-you-dad': ('I love you Dad Set', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'erstausstattung-set-gerippt-beige-baer': ('Little Bear Ribbed Set', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'erstausstattung-set-dream-big-heissluftballon': ('Dream Big Balloon Set', '3 pieces · 100% cotton', 'newborn–3 months', 18.90),
    'strampler-3er-set-little-princess': ('Little Princess Sleepsuits', 'set of 3 · 100% cotton', '0–9 months', 24.90),
    'strampler-3er-set-avocado': ('Avocado Sleepsuits', 'set of 3 · 100% cotton', '0–9 months', 24.90),
    'strampler-3er-set-kirschen': ('Cherry Sleepsuits', 'set of 3 · 100% cotton', '0–9 months', 24.90),
    'strampler-3er-set-naturtoene': ('Natural Tones Sleepsuits', 'set of 3 · 100% cotton', '0–9 months', 24.90),
    'strampler-3er-set-waldtiere': ('Woodland Sleepsuits', 'set of 3 · 100% cotton', '0–9 months', 24.90),
    'strampler-3er-set-segelboote': ('Sailing Boat Sleepsuits', 'set of 3 · 100% cotton', '0–9 months', 24.90),
    'strampler-set-blumen-hase': ('Flowers & Bunny Sleepsuits', '3 pieces · 100% cotton', '0–9 months', 20.90),
    'strampler-set-kaetzchen-tulpen': ('Kitten & Tulips Sleepsuits', '3 pieces · 100% cotton', '0–9 months', 20.90),
    'strampler-set-sweet-home': ('Sweet Home Sleepsuits', '3 pieces · 100% cotton', '0–9 months', 20.90),
    'strampler-velours-creme': ('Velours Sleepsuit', 'velour · puff sleeves', '0–9 months', 20.90),
    'baby-hosen-3er-set-baeren': ('Bear Trousers', 'set of 3 · 100% cotton', '0–9 months', 19.90),
    'baby-hosen-3er-set-herzen': ('Heart Trousers', 'set of 3 · 100% cotton', '0–9 months', 19.90),
    'baby-knotenmuetzen-3er-set-baer': ('Bear Knot Hats', 'set of 3 · 100% cotton', '0–6 months', 7.99),
    'baby-muetzen-3er-set-schleifen': ('Bow Hats', 'set of 3 · 100% cotton', '0–6 months', 7.99),
    'turban-muetzen-3er-set-schleife': ('Turban Hats', 'set of 3 · 100% cotton', '0–6 months', 7.99),
    # an Lager seit 20.12.2026 (Packliste)
    'erstausstattung-set-teddybaer': ('Teddy Bear Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-princess': ('Princess Set', '8 pieces · 100% cotton', '0–6 months', 34.90),
    'erstausstattung-set-hello-spitze': ('Hello Lace Set', '6 pieces · 100% cotton', '0–6 months', 30.40),
}


def shopbild(handle):
    """Shopify-Hauptbild ohne das kleine Shoplogo oben links: Fläche zeilenweise mit der Hintergrundfarbe vom linken Rand füllen."""
    im = Image.open(os.path.join(QUELLE, handle + '.jpg')).convert('RGB')
    w, h = im.size
    x1, y1 = int(w * 0.265), int(h * 0.09)
    rand = im.crop((0, 0, max(2, int(w * 0.01)), y1)).resize((1, y1), Image.BOX)
    maske = Image.new('L', (x1, y1), 0)
    ImageDraw.Draw(maske).rectangle((0, 0, x1 - 12, y1 - 6), fill=255)
    im.paste(rand.resize((x1, y1), Image.BILINEAR), (0, 0), maske.filter(ImageFilter.GaussianBlur(5)))
    return im


def bildflaeche(handle):
    """Quadratisches Bild in LB×S zeigen: ganz, oben/unten mit gestreckter, weicher Randfarbe verlängert."""
    im = shopbild(handle).resize((LB, LB), Image.LANCZOS)
    y0 = (S - LB) // 2
    c = Image.new('RGB', (LB, S))
    c.paste(im.crop((0, 0, LB, 6)).resize((LB, y0 + 120)).filter(ImageFilter.GaussianBlur(30)), (0, 0))
    c.paste(im.crop((0, LB - 6, LB, LB)).resize((LB, S - y0 - LB + 120)).filter(ImageFilter.GaussianBlur(30)), (0, y0 + LB - 120))
    maske = Image.new('L', (LB, LB), 255); d = ImageDraw.Draw(maske)
    for i in range(90):
        a = int(255 * i / 90); d.line((0, i, LB, i), fill=a); d.line((0, LB - 1 - i, LB, LB - 1 - i), fill=a)
    c.paste(im, (0, y0), maske)
    return c


def umbruch(d, txt, font, breite):
    zeilen, z = [], ''
    woerter = []
    for w in txt.split():   # lange Wörter mit Bindestrich dürfen nach dem Bindestrich umbrechen
        if '-' in w and d.textlength(w, font=font) > breite:
            teile = w.split('-')
            woerter += [t + '-' for t in teile[:-1]] + [teile[-1]]
        else:
            woerter.append(w)
    for w in woerter:
        t = (z + w if z.endswith('-') else z + ' ' + w).strip()
        if d.textlength(t, font=font) <= breite or not z:
            z = t
        else:
            zeilen.append(z); z = w
    return zeilen + [z]


def lieferwagen(d, x, y, f=1.0, farbe=TINTE):
    d.rounded_rectangle((x, y + 4 * f, x + 26 * f, y + 24 * f), radius=3, outline=farbe, width=2)
    d.line([(x + 26 * f, y + 9 * f), (x + 34 * f, y + 9 * f), (x + 39 * f, y + 16 * f), (x + 39 * f, y + 24 * f), (x + 26 * f, y + 24 * f)], fill=farbe, width=2)
    for cx in (9, 31):
        d.ellipse((x + (cx - 4) * f, y + 21 * f, x + (cx + 4) * f, y + 29 * f), fill=SPALTE, outline=farbe, width=2)


def ad(handle):
    name, teile, alter, chf = PRODUKTE[handle]
    c = Image.new('RGB', (S, S), SPALTE)
    c.paste(bildflaeche(handle), (0, 0))
    d = ImageDraw.Draw(c)
    d.line((LB, 0, LB, S), fill=LINIE, width=2)

    # Preis-Plakette oben links
    fo = FONT(800, 44); txt = f'CHF {chf:.2f}'
    b = d.textlength(txt, font=fo)
    d.rounded_rectangle((36, 40, 36 + b + 52, 40 + 78), radius=18, fill=PLAKETTE)
    d.text((36 + 26 + b / 2, 40 + 39), txt, font=fo, fill=(255, 255, 255), anchor='mm')

    # rechte Spalte
    mx, br = LB + (S - LB) / 2, S - LB - 44
    L = m.logo(500, TINTE).rotate(-90, expand=True)
    L = L.crop(L.getbbox())
    if L.height > 470:
        L = L.resize((round(L.width * 470 / L.height), 470), Image.LANCZOS)
    c.paste(L, (round(mx - L.width / 2), 80), L)
    y = 80 + L.height + 70
    ga = 30
    while d.textlength(alter, font=FONT(700, ga)) > br and ga > 20:
        ga -= 1
    d.text((mx, y), alter, font=FONT(700, ga), fill=TINTE, anchor='mm')
    y += 62
    g = 40; fn = FONT(800, g)
    zeilen = umbruch(d, name, fn, br)
    while (len(zeilen) > 2 or max(d.textlength(z, font=fn) for z in zeilen) > br) and g > 28:
        g -= 2; fn = FONT(800, g); zeilen = umbruch(d, name, fn, br)
    for z in zeilen:
        d.text((mx, y), z, font=fn, fill=TINTE, anchor='mm'); y += g + 6
    y += 6
    d.line((LB + 26, y, S - 26, y), fill=LINIE, width=2)
    y += 34
    d.text((mx, y), teile, font=FONT(400, 23), fill=GRAU, anchor='mm')
    y += 70
    lieferwagen(d, LB + 26, y - 14)
    fz = FONT(600, 19)
    for i, z in enumerate(GRATIS):
        d.text((LB + 78, y + i * 24), z, font=fz, fill=GRAU, anchor='lm')
    return c


if __name__ == '__main__':
    import sys
    auswahl = sys.argv[1:] or list(PRODUKTE)   # optional: nur bestimmte Handles
    for h in auswahl:
        ad(h).save(os.path.join(ADS, h + '.jpg'), quality=93)
    print(len(auswahl), 'Ads')
