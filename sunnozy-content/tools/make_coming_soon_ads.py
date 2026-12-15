"""Ads mit Preis für die Coming-soon-Produkte (Shopify-Entwürfe), Wunsch der Nutzerin vom 15.12.2026.

Pro Produkt zwei Formate:
  feed_4x5/<handle>.jpg     1080×1350 (Instagram/Facebook Feed)
  story_9x16/<handle>.jpg   1080×1920 (Story/Reels-Platzierung)

Bild: Shopify-Hauptbild (ads/shopbilder/<handle>.jpg), Shoplogo oben links weggemalt, unser Logo unten.
Preis: aus Shopify (Stand in PRODUKTE unten, CHF). Text Englisch, keine ungeprüften Aussagen.

    python3 tools/make_coming_soon_ads.py
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import make_coming_soon_reels as m

ROOT = m.ROOT
ADS = os.path.join(m.POSTS, 'coming-soon', 'ads')
QUELLE = os.path.join(ADS, 'shopbilder')
FONT = lambda w, g: ImageFont.truetype(os.path.join(ROOT, 'fonts', f'nunitosans-{w}.ttf'), int(g))
CREME, DUNKEL, GRAU, ROSE = (250, 246, 240), (62, 48, 40), (125, 110, 100), (214, 172, 166)

# handle: (Name, Zeile, Hook, Preis CHF aus Shopify am 15.12.2026)
PRODUKTE = {
    'erstausstattung-set-best-family-teddy': ('«Best Family» Teddy', 'newborn set · 8 pieces', 'made for the best family', 34.90),
    'erstausstattung-set-bauernhof': ('«Farm»', 'newborn set · 8 pieces', 'little farm friends for your little one', 34.90),
    'erstausstattung-set-i-love-dogs': ('«I love Dogs»', 'newborn set · 8 pieces', 'for the tiniest dog lover', 34.90),
    'erstausstattung-set-wal-blau': ('«Whale» light blue', 'newborn set · 8 pieces', 'just swimming into the world', 34.90),
    'erstausstattung-set-i-love-dad-mom': ('«I love Dad Mom»', 'newborn set · 6 pieces', 'the outfit that says it all', 30.40),
    'erstausstattung-set-dino-cool-dude': ('«Cool Dude» Dino', 'newborn set · 6 pieces', 'for your little cool dude', 30.40),
    'erstausstattung-set-born-in-2027-rosa': ('«Born in 2027» pink', 'newborn set · 6 pieces', 'for the little ones of 2027', 30.40),
    'erstausstattung-set-waldbaer-creme': ('«Forest Bear» cream', 'newborn set · 5 pieces', 'little bear, big adventures', 28.40),
    'erstausstattung-set-eisbaer-taupe': ('«Polar Bear» taupe', 'newborn set · 5 pieces', 'cosy layers for winter babies', 28.40),
    'erstausstattung-set-smile-salbeigruen': ('«Smile» sage green', 'newborn set · 3 pieces with hooded towel', 'a little smile in sage green', 22.90),
    'erstausstattung-set-weltall-3-teilig': ('«Little One» Space', 'newborn set · 3 pieces', 'to the moon and back', 18.90),
    'erstausstattung-set-blumenwiese-musselin': ('«Flower Meadow» muslin', 'newborn set · 3 pieces with headband', 'wildflowers for your little one', 18.90),
    'erstausstattung-set-beautiful-gaensebluemchen': ('«Beautiful» Daisy', 'newborn set · 3 pieces', 'as sweet as a daisy', 18.90),
    'strampler-3er-set-kirschen': ('«Cherries»', 'set of 3 sleepsuits', 'three sleepsuits, so many cherries', 24.90),
    'strampler-3er-set-naturtoene': ('«Natural Tones»', 'set of 3 sleepsuits', 'calm colours for calm days', 24.90),
    'strampler-3er-set-waldtiere': ('«Woodland Animals»', 'set of 3 sleepsuits', 'little woodland friends', 24.90),
    'strampler-3er-set-segelboote': ('«Sailing Boats»', 'set of 3 sleepsuits', 'ahoy, little one', 24.90),
    'strampler-set-blumen-hase': ('«Flowers & Bunny»', '2 sleepsuits with headband', 'flowers, bunnies and you', 20.90),
    'strampler-set-kaetzchen-tulpen': ('«Kitten & Tulips»', '2 sleepsuits with hat', 'purr-fectly sweet', 20.90),
    'strampler-set-sweet-home': ('«Sweet Home»', '2 sleepsuits with hat', 'welcome home, little one', 20.90),
    'strampler-velours-creme': ('«Velours» cream', 'sleepsuit with puff sleeves & ruffles', 'puff sleeves and tiny ruffles', 20.90),
    'baby-hosen-3er-set-baeren': ('«Bears»', 'set of 3 baby trousers', 'three little bear trousers', 19.90),
    'baby-hosen-3er-set-herzen': ('«Hearts»', 'set of 3 baby trousers', 'made with lots of hearts', 19.90),
    'baby-knotenmuetzen-3er-set-baer': ('«Bear» knot hats', 'set of 3 hats', 'first hats, tiny knots', 7.99),
    'baby-muetzen-3er-set-schleifen': ('«Bows» hats', 'set of 3 hats', 'tiny bows for tiny heads', 7.99),
    'turban-muetzen-3er-set-schleife': ('Turban hats with bow', 'set of 3 hats', 'little turbans, big bows', 7.99),
}


def preis(chf):
    return f'CHF {chf:.2f}'


def shopbild(handle):
    """Shopify-Hauptbild ohne das kleine Shoplogo oben links: Fläche zeilenweise mit der Hintergrundfarbe vom linken Rand füllen."""
    im = Image.open(os.path.join(QUELLE, handle + '.jpg')).convert('RGB')
    w, h = im.size
    x1, y1 = int(w * 0.265), int(h * 0.09)
    rand = im.crop((0, 0, max(2, int(w * 0.01)), y1)).resize((1, y1), Image.BOX)        # linke Kante = reiner Hintergrund
    flick = rand.resize((x1, y1), Image.BILINEAR)
    maske = Image.new('L', (x1, y1), 0)
    ImageDraw.Draw(maske).rectangle((0, 0, x1 - 12, y1 - 6), fill=255)
    im.paste(flick, (0, 0), maske.filter(ImageFilter.GaussianBlur(5)))
    return im


def mitte(d, y, txt, font, farbe, maxb=960):
    g = font.size
    while d.textlength(txt, font=font) > maxb and g > 24:
        g -= 2; font = font.font_variant(size=g)
    d.text((540, y), txt, font=font, fill=farbe, anchor='mm')


def pille(c, y, txt, g=34):
    d = ImageDraw.Draw(c); fo = FONT(800, g)
    b = d.textlength(txt, font=fo) + 56; h = g + 30
    d.rounded_rectangle((540 - b / 2, y - h / 2, 540 + b / 2, y + h / 2), radius=h / 2, fill=ROSE)
    d.text((540, y), txt, font=fo, fill=(255, 255, 255), anchor='mm')


def karte_bild(c, im, groesse, y):
    im = im.resize((groesse, groesse), Image.LANCZOS)
    x = (1080 - groesse) // 2
    sch = Image.new('L', (groesse + 80, groesse + 80), 0)
    ImageDraw.Draw(sch).rounded_rectangle((40, 40, groesse + 40, groesse + 40), radius=28, fill=70)
    c.paste(Image.new('RGB', sch.size, (205, 192, 178)), (x - 40, y - 24), sch.filter(ImageFilter.GaussianBlur(22)))
    maske = Image.new('L', im.size, 0); ImageDraw.Draw(maske).rounded_rectangle((0, 0, groesse, groesse), radius=28, fill=255)
    c.paste(im, (x, y), maske)


def ad(handle, hoehe):
    name, zeile, hook, chf = PRODUKTE[handle]
    c = Image.new('RGB', (1080, hoehe), CREME); d = ImageDraw.Draw(c)
    story = hoehe == 1920
    oben = 250 if story else 70
    pille(c, oben, 'coming soon')
    mitte(d, oben + 95, hook, FONT(800, 58 if story else 52), DUNKEL)
    g = 900 if story else 740
    y = oben + 160
    karte_bild(c, shopbild(handle), g, y)
    y += g + (70 if story else 52)
    mitte(d, y, name, FONT(800, 50 if story else 44), DUNKEL)
    y += 58 if story else 50
    mitte(d, y, zeile, FONT(600, 34 if story else 30), GRAU)
    y += 88 if story else 72
    mitte(d, y, preis(chf), FONT(800, 76 if story else 62), DUNKEL)
    y += 72 if story else 58
    mitte(d, y, "shipped from Switzerland · follow so you don't miss it", FONT(600, 28 if story else 26), GRAU)
    L = m.logo(200 if story else 170, (122, 108, 104))
    c.paste(L, ((1080 - L.width) // 2, hoehe - L.height - (250 if story else 40)), L)
    return c


if __name__ == '__main__':
    for ordner, hoehe in (('feed_4x5', 1350), ('story_9x16', 1920)):
        os.makedirs(os.path.join(ADS, ordner), exist_ok=True)
        for h in PRODUKTE:
            ad(h, hoehe).save(os.path.join(ADS, ordner, h + '.jpg'), quality=92)
    print(len(PRODUKTE), 'Produkte × 2 Formate')
