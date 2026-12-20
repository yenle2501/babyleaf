"""Deutsche Fassung der Produkt-Ads (Wunsch der Nutzerin vom 20.12.2026), gleicher Stil wie make_coming_soon_ads.py.

Preise, Teile und Alter kommen aus PRODUKTE dort; hier nur die deutschen Namen und Übersetzungen.

    python3 tools/make_ads_deutsch.py [handle …]   → posts/coming-soon/ads/deutsch/<handle>.jpg
"""
import os, sys
import make_coming_soon_ads as a

NAMEN = {
    'erstausstattung-set-best-family-teddy': 'Best Family Teddy Set',
    'erstausstattung-set-bauernhof': 'Bauernhof-Set',
    'erstausstattung-set-i-love-dogs': 'I love Dogs Set',
    'erstausstattung-set-wal-blau': 'Wal-Set',
    'erstausstattung-set-i-love-dad-mom': 'I love Dad Mom Set',
    'erstausstattung-set-dino-cool-dude': 'Cool Dude Dino-Set',
    'erstausstattung-set-born-in-2027-rosa': 'Born in 2027 Set',
    'erstausstattung-set-waldbaer-creme': 'Waldbär-Set',
    'erstausstattung-set-eisbaer-taupe': 'Eisbär-Set',
    'erstausstattung-set-smile-salbeigruen': 'Smile-Set',
    'erstausstattung-set-weltall-3-teilig': 'Little One Weltall-Set',
    'erstausstattung-set-blumenwiese-musselin': 'Blumenwiese-Set',
    'erstausstattung-set-beautiful-gaensebluemchen': 'Beautiful Gänseblümchen-Set',
    'erstausstattung-set-little-princess-krone': 'Little Princess Krone-Set',
    'erstausstattung-set-hase-rosa': 'Hasen-Set rosa',
    'erstausstattung-set-gaensebluemchen': 'Gänseblümchen-Set',
    'erstausstattung-set-weltall-little-one': 'Little One Weltall-Set',
    'erstausstattung-set-hase-lila': 'Little and Cute Hasen-Set',
    'erstausstattung-set-born-in-2027-blau': 'Born in 2027 Set blau',
    'erstausstattung-set-little-bear-rosa': 'Little Bear Set rosa',
    'erstausstattung-set-little-princess-wickelbody': 'Little Princess Set',
    'erstausstattung-set-i-love-you-dad': 'I love you Dad Set',
    'erstausstattung-set-gerippt-beige-baer': 'Little Bear Set gerippt',
    'erstausstattung-set-dream-big-heissluftballon': 'Dream Big Ballon-Set',
    'strampler-3er-set-little-princess': 'Little Princess Strampler',
    'strampler-3er-set-avocado': 'Avocado-Strampler',
    'strampler-3er-set-kirschen': 'Kirschen-Strampler',
    'strampler-3er-set-naturtoene': 'Strampler Naturtöne',
    'strampler-3er-set-waldtiere': 'Waldtier-Strampler',
    'strampler-3er-set-segelboote': 'Segelboot-Strampler',
    'strampler-set-blumen-hase': 'Strampler Blumen & Hase',
    'strampler-set-kaetzchen-tulpen': 'Strampler Kätzchen & Tulpen',
    'strampler-set-sweet-home': 'Sweet Home Strampler',
    'strampler-velours-creme': 'Velours-Strampler',
    'baby-hosen-3er-set-baeren': 'Bären-Hosen',
    'baby-hosen-3er-set-herzen': 'Herzchen-Hosen',
    'baby-knotenmuetzen-3er-set-baer': 'Knotenmützen Bär',
    'baby-muetzen-3er-set-schleifen': 'Mützen mit Schleife',
    'turban-muetzen-3er-set-schleife': 'Turban-Mützen',
    'erstausstattung-set-teddybaer': 'Teddybär-Set',
    'erstausstattung-set-princess': 'Princess-Set',
    'erstausstattung-set-hello-spitze': 'Hello Spitzen-Set',
}


def teile_de(t):
    t = t.replace('100% cotton', '100 % Baumwolle').replace('velour · puff sleeves', 'Velours · Puffärmel')
    if t.startswith('set of 3'):
        return t.replace('set of 3', '3er-Set')
    return t.replace(' pieces', '-teilig')


def alter_de(t):
    return t.replace('newborn', 'Neugeboren').replace(' months', ' Monate')


a.GRATIS = ['Gratisversand in', 'der Schweiz ab', 'CHF 50']
a.PRODUKTE = {h: (NAMEN[h], teile_de(t), alter_de(al), p) for h, (_, t, al, p) in a.PRODUKTE.items()}

if __name__ == '__main__':
    ziel = os.path.join(a.ADS, 'deutsch'); os.makedirs(ziel, exist_ok=True)
    auswahl = sys.argv[1:] or list(a.PRODUKTE)
    for h in auswahl:
        a.ad(h).save(os.path.join(ziel, h + '.jpg'), quality=93)
    print(len(auswahl), 'Ads')
