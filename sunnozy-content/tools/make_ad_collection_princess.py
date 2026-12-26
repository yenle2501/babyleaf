"""Video für ein Meta-Collection-Ad (Video oben, Katalog darunter, «Jetzt kaufen»). Wunsch der Nutzerin vom 26.12.2026.

Aufbau nach ihrer Referenz (Screenrecording): Detailaufnahme, Schreibmaschinen-Zeile oben, danach Vorteile als graue
Kästchen untereinander, am Schluss das ganze Baby und das Logo.
Produkt: Erstausstattung-Set «Princess» (Bestseller). Vorteile nur aus der Shopify-Beschreibung bzw. der Ankündigungsleiste:
100 % Baumwolle, 8 Teile, Druckknöpfe, verschickt aus Baden.
Clip: princess_rosa_a.mp4 (Baby wach, lacht, kein Kuscheltier). Musik: Standard-Track Alex Morgan.

    python3 tools/make_ad_collection_princess.py   → posts/coming-soon/ads/collection/ad_princess_{de,en}_9x16.mp4
"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m
import endfolie

ROOT = m.ROOT
CLIP = os.path.join(m.POSTS, 'baby-videos', 'princess_rosa_a.mp4')
OUT = os.path.join(m.POSTS, 'coming-soon', 'ads', 'collection')
W, H, FPS = 1080, 1920, 30
DETAIL, TOTAL = 7.0, 10.5
F = lambda g: ImageFont.truetype(os.path.join(ROOT, 'fonts', 'nunitosans-600.ttf'), g)

TEXTE = {
    'de': dict(zeile=['Weich vom', 'ersten Tag an …'], punkte=['100 % Baumwolle', '8 Teile in einem Set', 'Druckknöpfe', 'verschickt aus Baden']),
    'en': dict(zeile=['Soft from', 'day one …'], punkte=['100% cotton', '8 pieces in one set', 'easy press studs', 'shipped from Baden']),
}


def schrift_schatten(d, xy, text, f, anchor='ma'):
    x, y = xy
    d.text((x + 2, y + 3), text, font=f, fill=(0, 0, 0, 90), anchor=anchor)
    d.text((x, y), text, font=f, fill=(255, 255, 255, 255), anchor=anchor)


def frame(t, tx):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if t < DETAIL:
        if t < 2.9:  # Schreibmaschine
            ganz = '\n'.join(tx['zeile']); n = int(max(0, t - 0.3) * 16)
            teil = ganz[:n].split('\n')
            for i, z in enumerate(teil):
                schrift_schatten(d, (W // 2, 330 + i * 86), z, F(68))
        else:  # Kästchen
            f = F(50)
            for i, p in enumerate(tx['punkte']):
                if t < 3.1 + i * 0.7:
                    break
                b = d.textbbox((0, 0), p, font=f)
                tw = b[2] - b[0]; y = 300 + i * 104
                d.rounded_rectangle(((W - tw) / 2 - 26, y - 14, (W + tw) / 2 + 26, y + 70), radius=12, fill=(120, 112, 106, 200))
                d.text((W / 2, y + 28), p, font=f, fill='white', anchor='mm')
    elif t > TOTAL - 2.0:
        a = min(1, (t - (TOTAL - 2.0)) / 0.5)
        L = m.logo(520, (70, 52, 50))
        L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
        im.alpha_composite(L, ((W - L.width) // 2, 1180))
    return im


def ad(sprache):
    tx = TEXTE[sprache]
    os.makedirs(OUT, exist_ok=True)
    pfad = os.path.join(OUT, f'ad_princess_{sprache}_9x16.mp4')
    with tempfile.TemporaryDirectory() as td:
        for k in range(int(TOTAL * FPS)):
            frame(k / FPS, tx).save(os.path.join(td, f'o{k:04d}.png'), compress_level=1)
        # Detail: Body und Füsschen (ohne Gesicht), langsamer Zoom; dann das ganze Baby
        fc = (f'[0:v]trim=0:{DETAIL},setpts=PTS-STARTPTS,fps={FPS},crop=400:711:224:345,scale={W}:{H},'
              f"zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1[a];"
              f'[0:v]trim=6:{6 + TOTAL - DETAIL},setpts=PTS-STARTPTS,fps={FPS},scale=-2:{H},crop={W}:{H},setsar=1[b];'
              f'[a][b]concat=n=2:v=1:a=0,format=yuva420p[v];[v][1:v]overlay=0:0,format=yuv420p[o];'
              f'[2:a]atrim=0:{TOTAL},afade=t=in:d=0.3,afade=t=out:st={TOTAL - 1}:d=1,volume=1.4,alimiter=limit=0.89[au]')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', CLIP, '-framerate', str(FPS), '-i', os.path.join(td, 'o%04d.png'),
                        '-i', endfolie.MUSIK, '-filter_complex', fc, '-map', '[o]', '-map', '[au]', '-t', str(TOTAL),
                        '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                        '-movflags', '+faststart', pfad], check=True)
    print('ok', pfad)


if __name__ == '__main__':
    for s in (sys.argv[1:] or ['de', 'en']):
        ad(s)
