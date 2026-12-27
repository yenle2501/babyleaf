"""Video für ein Meta-Collection-Ad (Video oben, Katalog darunter, «Jetzt kaufen»). Wunsch der Nutzerin vom 26.12.2026.

Aufbau nach ihrer Referenz (Screenrecording): Detailaufnahme, Schreibmaschinen-Zeile oben, danach Vorteile als graue
Kästchen untereinander, am Schluss das ganze Baby und das Logo.
Produkte: Princess, Teddybär, Little Princess Krone (Bestseller). Vorteile nur aus der Shopify-Beschreibung bzw. der
Ankündigungsleiste. Schlussbild: das Baby, wenn es im Clip wach ist, sonst das Set-Foto (Little Princess Krone: in allen
Clips schläft das Baby, darum nur Detail ohne Gesicht + Set-Foto). Musik: Standard-Track Alex Morgan.

    python3 tools/make_ad_collection.py [princess teddybaer krone]   → posts/coming-soon/ads/collection/ad_<set>_{de,en}_9x16.mp4
"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_coming_soon_reels as m
import endfolie

ROOT = m.ROOT
BV = os.path.join(m.POSTS, 'baby-videos')
SHOP = os.path.join(m.POSTS, 'coming-soon', 'ads', 'shopbilder')
OUT = os.path.join(m.POSTS, 'coming-soon', 'ads', 'collection')
W, H, FPS = 1080, 1920, 30
DETAIL, TOTAL = 7.0, 10.5
F = lambda g: ImageFont.truetype(os.path.join(ROOT, 'fonts', 'nunitosans-600.ttf'), g)

SETS = {
    'princess': dict(clip='princess_rosa_a.mp4', crop=(224, 345), ende=('clip', 6.0),
        de=dict(zeile=['Weich vom', 'ersten Tag an …'], punkte=['100 % Baumwolle', '8 Teile in einem Set', 'Druckknöpfe', 'verschickt aus Baden']),
        en=dict(zeile=['Soft from', 'day one …'], punkte=['100% cotton', '8 pieces in one set', 'easy press studs', 'shipped from Baden'])),
    'teddybaer': dict(clip='teddy_creme_a.mp4', crop=(300, 330), ende=('clip', 6.0),
        de=dict(zeile=['Kuschelig wie', 'ein Teddy …'], punkte=['100 % Baumwolle', '8 Teile in einem Set', 'für Jungen und Mädchen', 'verschickt aus Baden']),
        en=dict(zeile=['Cosy like', 'a teddy …'], punkte=['100% cotton', '8 pieces in one set', 'for boys and girls', 'shipped from Baden'])),
    'krone': dict(clip='w47_set_prinzessin_krone_baby_body.mp4', crop=(180, 400), ende=('bild', 'erstausstattung-set-little-princess-krone.jpg'),
        de=dict(zeile=['Für deine kleine', 'Prinzessin …'], punkte=['100 % Baumwolle', '8 Teile in einem Set', 'Druckknöpfe', 'Versand in 1–2 Werktagen']),
        en=dict(zeile=['For your little', 'princess …'], punkte=['100% cotton', '8 pieces in one set', 'easy press studs', 'ships in 1–2 working days'])),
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
            f = F(64)
            for i, z in enumerate(teil):
                if not z:
                    continue
                b = d.textbbox((0, 0), z, font=f); tw = b[2] - b[0]; y = 320 + i * 100
                d.rounded_rectangle(((W - tw) / 2 - 26, y - 14, (W + tw) / 2 + 26, y + 84), radius=12, fill=(120, 112, 106, 200))
                d.text((W / 2, y + 34), z, font=f, fill='white', anchor='mm')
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


def schlussbild(datei, pfad):
    im = endfolie.bild_laden((os.path.join(SHOP, datei), 'ohne_logo'))
    c = Image.new('RGB', (W, H), (246, 240, 232))
    im.thumbnail((880, 800))
    c.paste(im, ((W - im.width) // 2, 1120 - im.height))
    c.save(pfad)


def ad(key, sprache):
    cfg = SETS[key]; tx = cfg[sprache]
    os.makedirs(OUT, exist_ok=True)
    pfad = os.path.join(OUT, f'ad_{key}_{sprache}_9x16.mp4')
    x, y = cfg['crop']
    with tempfile.TemporaryDirectory() as td:
        for k in range(int(TOTAL * FPS)):
            frame(k / FPS, tx).save(os.path.join(td, f'o{k:04d}.png'), compress_level=1)
        rest = TOTAL - DETAIL
        if cfg['ende'][0] == 'clip':
            st = cfg['ende'][1]
            zweit = f'[0:v]trim={st}:{st + rest},setpts=PTS-STARTPTS,fps={FPS},scale=-2:{H},crop={W}:{H},setsar=1[b];'
            extra = []
        else:
            sb = os.path.join(td, 'schluss.png'); schlussbild(cfg['ende'][1], sb)
            zweit = (f"[3:v]scale={W}:{H},zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(rest * FPS)}:s={W}x{H}:fps={FPS},"
                     f'trim=0:{rest},setpts=PTS-STARTPTS,setsar=1[b];')
            extra = ['-loop', '1', '-t', str(rest), '-i', sb]
        # Detail: Body und Füsschen (ohne Gesicht), langsamer Zoom; dann das ganze Baby bzw. das Set-Foto
        fc = (f'[0:v]trim=0:{DETAIL},setpts=PTS-STARTPTS,fps={FPS},crop=400:711:{x}:{y},scale={W}:{H},'
              f"zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1[a];"
              + zweit +
              f'[a][b]concat=n=2:v=1:a=0,format=yuva420p[v];[v][1:v]overlay=0:0,format=yuv420p[o];'
              f'[2:a]atrim=0:{TOTAL},afade=t=in:d=0.3,afade=t=out:st={TOTAL - 1}:d=1,volume=1.4,alimiter=limit=0.89[au]')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(BV, cfg['clip']), '-framerate', str(FPS), '-i', os.path.join(td, 'o%04d.png'),
                        '-i', endfolie.MUSIK] + extra + ['-filter_complex', fc, '-map', '[o]', '-map', '[au]', '-t', str(TOTAL),
                        '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                        '-movflags', '+faststart', pfad], check=True)
    print('ok', pfad)


if __name__ == '__main__':
    for key in (sys.argv[1:] or list(SETS)):
        for sprache in ('de', 'en'):
            ad(key, sprache)
