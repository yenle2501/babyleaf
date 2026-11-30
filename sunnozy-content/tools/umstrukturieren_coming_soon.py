"""posts/coming-soon nach Produkt ordnen (Wunsch der Nutzerin 30.11.2026).

Neue Struktur:
    posts/coming-soon/produkte/<produkt>/fotos/…    Bilder (Shop, Marktplatz, Ads, Instagram, Präsentation …)
    posts/coming-soon/produkte/<produkt>/reels/…    fertige Reels (+ Titelbilder)
    posts/coming-soon/produkte/<produkt>/videos/…   Rohvideos / Clips (Ordner «original», Produktvideos)
    posts/coming-soon/allgemein/{fotos,reels,videos}/…   ohne eindeutiges Produkt (Countdown, Musik, Kampagnen mit mehreren Produkten …)
Der Rest des alten Pfads bleibt erhalten (z.B. fotos/shopify-hauptbilder-klar/bilder/…), damit nichts überschrieben wird.
Alle Verschiebungen stehen in posts/coming-soon/umzug_2026-11-30.json (alt → neu); tools/umzug.py findet damit alte Pfade.

    python3 tools/umstrukturieren_coming_soon.py            # Probe: zeigt Zählung und Beispiele, verschiebt nichts
    python3 tools/umstrukturieren_coming_soon.py --los      # verschieben (git mv) und Zuordnung speichern
"""
import os, re, sys, json, subprocess
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # sunnozy-content
CS = os.path.join(ROOT, 'posts', 'coming-soon')
MAP = os.path.join(CS, 'umzug_2026-11-30.json')

# Reihenfolge zählt: genauere Muster zuerst. Muster laufen über den Pfad in Kleinbuchstaben, «-» und Leerzeichen → «_».
PRODUKTE = [
    ('geschenkboxen', r'weihnachtsbox|geschenkbox|rote_box|(^|[/_])box(_|$|/)|stopmotion_|kampagne_alles_drin_box'),
    ('halstuecher', r'halstuecher|halstuch'),
    ('mulltuecher', r'mulltuecher|mulltuch|swaddle'),
    ('soeckchen', r'soeckchen|socken_set'),
    ('geschenksets-laetzchen', r'geschenkset|laetzchen_und_socken'),
    ('sommer-sets', r'sommer_set|be_brave|krokodil'),
    ('body-princess', r'body_3er_set_princess|princess_rosa_mit_herzen'),
    ('born-in-2027-rosa', r'born_in_2027_rosa|born_2027_rosa|born_in_2027_rosa'),
    ('born-in-2027-blau', r'born_in_2027_blau|born_2027_blau'),
    ('born-in-2027', r'born_in_2027|born_2027'),
    ('blumenwiese-musselin', r'blumen_musselin|blumenwiese'),
    ('gaensebluemchen-beautiful', r'gaensebluemchen_beautiful|beautiful_sofa|_beautiful'),
    ('gaensebluemchen', r'gaensebluemchen|baby_girl'),
    ('eisbaer-taupe', r'eisbaer'),
    ('waldbaer-creme', r'waldbaer'),
    ('little-bear-rosa', r'little_bear_rosa'),
    ('little-bear-gerippt', r'gerippt_beige_baer'),
    ('hello-little-bear', r'hello_little_bear|set_little_bear|little_bear'),
    ('weltall', r'weltall|astronaut'),
    ('dino-cool-dude', r'dino_cool_dude|cool_dude'),
    ('heissluftballon-dream-big', r'heissluftballon'),
    ('i-love-you-dad', r'i_love_you_dad'),
    ('i-love-dad-mom', r'love_dad_mom|dad_mom'),
    ('hosen-baeren', r'hosen_baeren'),
    ('hosen-herzen', r'hosen_herzen'),
    ('knotenmuetzen-baer', r'knotenmuetzen'),
    ('muetzen-schleifen', r'muetzen_schleifen'),
    ('turban-muetzen', r'turban'),
    ('little-princess-wickelbody', r'wickelbody'),
    ('strampler-little-princess', r'strampler_rosa_little_princess|rosa_little_princess|strampler_3er_set_little_princess'),
    ('little-princess-krone', r'prinzessin_krone|little_princess|krone'),
    ('strampler-avocado', r'avocado'),
    ('strampler-blumen-hase', r'blumen_hase'),
    ('strampler-kaetzchen-tulpen', r'kaetzchen'),
    ('strampler-kirschen', r'kirschen|smile_weinrot'),
    ('strampler-naturtoene', r'strampler_neutral|naturtoene'),
    ('strampler-segelboote', r'segelboote'),
    ('strampler-sweet-home', r'sweet_home'),
    ('strampler-waldtiere', r'waldtiere'),
    ('smile-salbeigruen', r'smile_gruen|smile_salbeigruen|salbeigruen'),
    ('velours', r'velours'),
    ('i-love-dogs', r'hund_creme|i_love_dogs'),
    ('hello-schmetterling', r'schmetterling'),
    ('hello-world-creme', r'hello_world_creme'),
    ('hello-world', r'hello_world'),
    ('hello-spitze', r'hello_spitze|hello_rosa'),
    ('little-and-loved', r'little_and_loved'),
    ('teddy-rosa-punkte', r'teddy_rosa_punkte'),
    ('best-family', r'best_family'),
    ('teddybaer', r'teddybaer|teddy_creme'),
    ('bauernhof', r'bauernhof|happy_baby'),
    ('hase-lila', r'lila_hase|little_and_cute|hase_lila'),
    ('hase-rosa', r'hase_rosa'),
    ('wal-blau', r'wal_blau|_wal_|(^|/)wal(_|\.)'),
    ('princess', r'princess|set_rosa'),
    # Produkte, die schon im Shop sind (Body-Sets, Zubehör)
    ('body-mum-dad-me', r'mum_dad_me|mumdadme'),
    ('body-lovely-little-girl', r'lovely'),
    ('body-growing-up-strong', r'growing_up_strong'),
    ('body-i-love-my-mummy', r'mummy'),
    ('body-i-love-my-mum', r'i_love_my_mum'),
    ('body-dinosaur', r'dinosaur'),
    ('body-dino', r'(^|[/_])dino(_|\.)'),
    ('body-i-like-flying', r'flying'),
    ('body-little-one', r'little_one'),
    ('body-little-love', r'little_love'),
    ('body-love-more', r'love_more'),
    ('body-sweet-friends', r'sweet_friends'),
    ('body-i-love-hugs', r'i_love_hugs'),
    ('leggings', r'leggings'),
    ('jogginghosen', r'jogginghose'),
]
MUSTER = [(slug, re.compile(rx)) for slug, rx in PRODUKTE]
BILD = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.pdf', '.psd', '.svg', '.heic'}
VIDEO = {'.mp4', '.mov', '.m4v', '.webm'}


def produkt(rel):
    s = rel.lower().replace('-', '_').replace(' ', '_')
    for slug, rx in MUSTER:
        if rx.search(s):
            return slug
    return None


def ordner_produkt(teile):
    """Ein ganzer Produktordner (z.B. photos/born-in-2027-rosa) gehört komplett zu seinem Produkt."""
    return produkt(teile[1] + '/') if len(teile) > 2 else None


def ziel(rel):
    teile = rel.split('/')
    oben = teile[0]                                   # photos | reels | README.md …
    if oben not in ('photos', 'reels'):
        return None                                    # README.md, EINZELTEILE_OFFEN.md bleiben
    ext = os.path.splitext(rel)[1].lower()
    slug = ordner_produkt(teile) or produkt(rel)
    # Unterpfad ohne den Produktordner selbst
    if ordner_produkt(teile):
        rest = teile[2:]
    else:
        rest = teile[1:]
    if oben == 'reels':
        art = 'videos' if ('original' in teile or 'flow-roh' in teile or 'teile' in teile) and ext in VIDEO else ('reels' if ext in VIDEO or ext in BILD else 'reels')
        if teile[1] == 'musik':
            slug, art, rest = None, 'musik', teile[2:]
    else:
        art = 'videos' if ext in VIDEO else 'fotos'
    basis = ['produkte', slug] if slug else ['allgemein']
    return '/'.join(basis + [art] + rest)


def alle():
    out = subprocess.run(['git', 'ls-files', '-z', '.'], cwd=CS, capture_output=True, text=True, check=True).stdout
    return [p for p in out.split('\0') if p]


def main():
    los = '--los' in sys.argv
    dateien = alle(); plan = {}
    for rel in dateien:
        z = ziel(rel)
        if z and z != rel:
            plan[rel] = z
    zielzahl = Counter(z.split('/')[1] if z.startswith('produkte/') else 'allgemein' for z in plan.values())
    doppelt = [z for z, n in Counter(plan.values()).items() if n > 1]
    print(f'{len(dateien)} Dateien, {len(plan)} werden verschoben, {len(doppelt)} Zielkonflikte')
    for k, n in sorted(zielzahl.items()):
        print(f'  {k:28s} {n}')
    if not los:
        bsp = defaultdict(list)
        for a, z in plan.items():
            if z.startswith('allgemein'):
                bsp[a.split('/')[0] + '/' + a.split('/')[1]].append(a)
        print('\nallgemein (Ordner → Anzahl):')
        for k, v in sorted(bsp.items()):
            print(f'  {k}: {len(v)}  z.B. {os.path.basename(v[0])}')
        return
    if doppelt:
        sys.exit('Zielkonflikte, abgebrochen: ' + ', '.join(doppelt[:5]))
    for a, z in plan.items():
        os.makedirs(os.path.join(CS, os.path.dirname(z)), exist_ok=True)
    # git mv in Blöcken
    paare = list(plan.items())
    for i in range(0, len(paare), 200):
        for a, z in paare[i:i + 200]:
            subprocess.run(['git', 'mv', '-k', a, z], cwd=CS, check=True)
    # leere alte Ordner aufräumen (nur leere)
    for top in ('photos', 'reels'):
        for d, _, _ in sorted(os.walk(os.path.join(CS, top)), key=lambda x: -len(x[0])):
            if not os.listdir(d):
                os.rmdir(d)
    alt = {'posts/coming-soon/' + a: 'posts/coming-soon/' + z for a, z in plan.items()}
    json.dump(alt, open(MAP, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    print('verschoben, Zuordnung:', MAP)


if __name__ == '__main__':
    main()
