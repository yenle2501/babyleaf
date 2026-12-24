"""Reel «Die Liste für deine Erstausstattung» mit Baby-Videos der Sets Princess, Lila Hase und Hello Spitze (Wunsch der Nutzerin vom 24.12.2026).

Stil nach ihrer Referenz (Screenrecording): Baby-Video im Vollbild, mittig weisse Schrift auf rosa Balken.
1) «Wir haben die Liste …»  2) «Dein Neugeborenes braucht nicht viel ..»  3) Liste Zeile für Zeile, dann der Grössen-Tipp.
Liste nach swissmom (Stand 27.07.2025): 6 Bodys, 6 Strampler, 3 Pyjama-Strampler, 2 Jäckchen, 2 Mützen, 2 Paar Socken,
2 Paar Strumpfhosen. Tipp nach swissmom/familienleben.ch: wenig in Grösse 50.
Clips: nur die, in denen das Baby wach ist und kein Kuscheltier daneben liegt (Safe Sleep).
Musik und Endfolie über tools/endfolie.py (Standard-Track Alex Morgan, ohne Preis).

    python3 tools/make_reel_liste_erstausstattung.py      → posts/reels/liste-erstausstattung/reel_liste_erstausstattung_{en,de}_9x16.mp4
"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m
import endfolie

ROOT = m.ROOT
BV = os.path.join(m.POSTS, 'baby-videos')
OUT = os.path.join(m.POSTS, 'reels', 'liste-erstausstattung')
SET = os.path.join(m.POSTS, 'coming-soon', 'ads', 'shopbilder', 'erstausstattung-set-princess.jpg')
HS = os.path.join(m.POSTS, 'coming-soon', 'produkte', 'hello-spitze', 'videos', 'original')
W, H, FPS = 1080, 1920, 30
BALKEN, WEISS = (190, 132, 142, 215), (255, 255, 255, 255)
FONT = os.path.join(ROOT, 'fonts', 'nunitosans-600.ttf')

CLIPS = [  # Datei, Start, Dauer – nur Princess, Lila Hase, Hello Spitze; Babys wach, kein Kuscheltier
    ('princess_rosa_a.mp4', 0.0, 3.2),                                   # Princess
    ('dez_25a_set_S6326_lila-hase_weit-nah-weit.mp4', 0.5, 3.2),         # Lila Hase
    (HS + '/clip_aufwachen.mp4', 3.4, 1.3),                              # Hello Spitze, Augen offen
    (HS + '/clip_details.mp4', 7.0, 2.5),                                # Hello Spitze, Detail
    ('princess_rosa_a.mp4', 6.0, 3.0),                                   # Princess
    ('dez_25a_set_S6326_lila-hase_mimik-weit-nah-weit.mp4', 4.0, 3.0),   # Lila Hase
]
TEXTE = {
    'en': dict(
        a=['We made the list', 'for your baby essentials'],
        b=['Your newborn', "doesn't need much .."],
        kopf='The list:',
        liste=['6 bodysuits', '6 rompers', '3 sleepsuits', '2 cardigans', '2 hats', '2 pairs of socks', '2 pairs of tights'],
        tipp=['Mostly size 56,', 'only a few in 50'],
        zeile='shipped from Baden', aufruf='link in bio · sunnozy.ch'),
    'de': dict(
        a=['Wir haben die Liste', 'für deine Erstausstattung'],
        b=['Dein Neugeborenes', 'braucht nicht viel ..'],
        kopf='Die Liste:',
        liste=['6 Bodys', '6 Strampler', '3 Pyjamas', '2 Jäckchen', '2 Mützen', '2 Paar Socken', '2 Paar Strumpfhosen'],
        tipp=['Meist Grösse 56,', 'nur wenig in 50'],
        zeile='verschickt aus Baden', aufruf='Link in der Bio · sunnozy.ch'),
}


def balken(d, text, y, g=62):
    f = ImageFont.truetype(FONT, g)
    b = d.textbbox((0, 0), text, font=f)
    tw, th = b[2] - b[0], b[3] - b[1]
    x = (W - tw) / 2
    d.rounded_rectangle((x - 22, y - 12, x + tw + 22, y + th + 22), radius=14, fill=BALKEN)
    d.text((x - b[0], y - b[1] + 2), text, font=f, fill=WEISS)


def ebene(zeilen, y0=820, schritt=96, g=62):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, z in enumerate(zeilen):
        balken(d, z, y0 + i * schritt, g)
    return im


def liste_ebene(t, n, tipp):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    balken(d, t['kopf'], 330, 70)
    for i, z in enumerate(t['liste'][:n]):
        balken(d, z, 470 + i * 104, 58)
    if tipp:
        for i, z in enumerate(t['tipp']):
            balken(d, z, 1250 + i * 88, 52)
    return im


def reel(sprache):
    t = TEXTE[sprache]
    os.makedirs(OUT, exist_ok=True)
    pfad = os.path.join(OUT, f'reel_liste_erstausstattung_{sprache}_9x16.mp4')
    with tempfile.TemporaryDirectory() as td:
        # Ebenen mit Zeitfenstern
        a = CLIPS[0][2]; b = a + CLIPS[1][2]; ende = sum(c[2] for c in CLIPS)
        ebenen = [(ebene(t['a']), 0.25, a), (ebene(t['b']), a + 0.2, b)]
        n = len(t['liste'])
        for i in range(n + 1):
            von = b + 0.3 + i * 0.55
            bis = b + 0.3 + (i + 1) * 0.55 if i < n else ende
            ebenen.append((liste_ebene(t, i, False) if i < n else liste_ebene(t, n, False), von, bis))
        # letzte Ebene: volle Liste, danach mit Tipp
        tipp_ab = b + 0.3 + n * 0.55 + 0.8
        ebenen[-1] = (ebenen[-1][0], ebenen[-1][1], tipp_ab)
        ebenen.append((liste_ebene(t, n, True), tipp_ab, ende))

        args = ['ffmpeg', '-y', '-v', 'error']
        for datei, start, dauer in CLIPS:
            args += ['-ss', str(start), '-t', str(dauer), '-i', os.path.join(BV, datei)]
        for k, (im, _, _) in enumerate(ebenen):
            p = os.path.join(td, f'e{k}.png'); im.save(p); args += ['-i', p]
        fc = ''
        for k in range(len(CLIPS)):
            fc += f'[{k}:v]fps={FPS},scale=-2:{H},crop={W}:{H},setsar=1,format=yuv420p[c{k}];'
        fc += ''.join(f'[c{k}]' for k in range(len(CLIPS))) + f'concat=n={len(CLIPS)}:v=1:a=0[v0];'
        last = 'v0'
        for k, (_, von, bis) in enumerate(ebenen):
            idx = len(CLIPS) + k
            fc += f"[{last}][{idx}:v]overlay=0:0:enable='between(t,{von:.2f},{bis - 0.01:.2f})'[v{k + 1}];"
            last = f'v{k + 1}'
        fc = fc.rstrip(';')
        args += ['-filter_complex', fc, '-map', f'[{last}]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
                 '-pix_fmt', 'yuv420p', pfad]
        subprocess.run(args, check=True)
    endfolie.anhaengen(pfad, (SET, 'ohne_logo'), 'Newborn sets' if sprache == 'en' else 'Erstausstattung', t['zeile'], t['aufruf'])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '11', '-i', pfad, '-frames:v', '1', '-q:v', '3',
                    pfad.replace('.mp4', '_titelbild.jpg')], check=True)
    print('ok', pfad)


if __name__ == '__main__':
    for s in (sys.argv[1:] or ['en', 'de']):
        reel(s)
