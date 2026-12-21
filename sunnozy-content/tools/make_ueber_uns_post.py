"""Über-uns-Karussell (2 Slides, 1440x1800): Karte auf Baumwolltuch auf farbigem Stoff.
Stoff stammt aus paket-6-soft/feed/08_baerchen_leinen.jpg; das Baby darin liegt ganz unter der Karte."""
import cv2, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[1]
F = R/'fonts'
SRC = R/'posts/coming-soon/allgemein/fotos/paket-6-soft/feed/08_baerchen_leinen.jpg'
OUT = R/'posts/coming-soon/allgemein/fotos/ueber-uns-karte'
W, H = 1440, 1800
CARD = (225, 215, 1215, 1585)
GRUEN, TERRA, TEXT = (35,48,41), (180,74,64), (74,70,64)

def fnt(n, s): return ImageFont.truetype(str(F/n), s)

def rand(seed, n, amp):
    r = np.random.default_rng(seed); t = np.linspace(0, 2*np.pi, n, endpoint=False)
    return amp*sum(r.normal()/k**.45*np.cos(k*t+r.uniform(0, 6.28)) for k in range(2, 26))/1.8

def grund(seed, flip):
    src = cv2.resize(cv2.imread(str(SRC)), (W, H), interpolation=cv2.INTER_CUBIC)
    tuch = cv2.flip(src, flip) if flip is not None else src
    # Tuch: aufhellen, leicht warm
    t = tuch.astype(np.float32)/255
    g = cv2.cvtColor(t, cv2.COLOR_BGR2GRAY)
    g = np.clip((g-.30)/.52, 0, 1)**.85
    creme = np.array([222,236,246], np.float32)/255; tief = np.array([112,132,150], np.float32)/255
    tuch = tief+(creme-tief)*g[..., None]
    # Untergrund: derselbe Stoff gedreht, ruhiger, terrakotta
    b = cv2.cvtColor(cv2.flip(src, 0 if flip is not None else -1), cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    fein = b-cv2.GaussianBlur(b, (0, 0), 5)
    b = cv2.GaussianBlur(b, (0, 0), 14)
    b = np.clip(.5+(b-b.mean())*.9+fein*1.3, 0, 1)
    unten = np.array([84,98,158], np.float32)/255*(.62+.62*b[..., None])
    # Umriss des Tuchs mit weichen Wellen
    n = 1600; a = np.linspace(0, 2*np.pi, n, endpoint=False)
    p = 26.; hx, hy = W/2-74, H/2-80
    rr = 1/((abs(np.cos(a)/hx)**p+abs(np.sin(a)/hy)**p)**(1/p))+rand(seed, n, 17)
    pts = np.stack([W/2+rr*np.cos(a), H/2+rr*np.sin(a)], 1)
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(pts*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    mf = cv2.GaussianBlur(m, (0, 0), 1.1).astype(np.float32)/255
    def schatten(maske, dx, dy, s, k):
        M = np.float32([[1,0,dx],[0,1,dy]])
        return 1-k*cv2.GaussianBlur(cv2.warpAffine(maske, M, (W, H)), (0, 0), s)[..., None]
    img = unten*schatten(mf, 9, 13, 14, .42)*schatten(mf, 2, 3, 3, .35)
    # Kante wölbt sich: innen heller Saum, rechts/unten dunkler
    d = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    kante = np.exp(-(d/7)**2)
    naht = np.exp(-((d-26)/2.2)**2)  # Saumnaht
    bl = cv2.GaussianBlur(mf, (0, 0), 5); gy, gx = np.gradient(bl)
    licht = (gx+gy); licht /= abs(licht).max()
    tuch = np.clip(tuch*(1+.12*(licht*kante)[..., None]-.10*naht[..., None]), 0, 1)
    img = img*(1-mf[..., None])+tuch*mf[..., None]
    # Karte
    x0, y0, x1, y1 = CARD
    k = np.zeros((H, W), np.float32); cv2.rectangle(k, (x0, y0), (x1, y1), 1, -1)
    img = img*schatten(k, 14, 20, 22, .42)*schatten(k, 3, 5, 5, .28)
    r = np.random.default_rng(3); korn = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2)
    papier = np.array([240,247,252], np.float32)/255*(1+.010*korn[..., None])
    papier = papier*np.linspace(1.012, .975, W, dtype=np.float32)[None, :, None]
    img = img*(1-k[..., None])+papier*k[..., None]
    return Image.fromarray(cv2.cvtColor((np.clip(img, 0, 1)*255).astype(np.uint8), cv2.COLOR_BGR2RGB))

def mitte(d, y, s, f, c): d.text((W/2, y), s, font=f, fill=c, anchor='mm')
def linie(d, y, b=95): d.line((W/2-b, y, W/2+b, y), fill=TERRA, width=3)

def logo(im, y, w):
    l = Image.open(R/'logo-sunnozy-gross.png').convert('RGBA'); l = l.resize((w, round(l.height*w/l.width)), Image.LANCZOS)
    im.paste(Image.new('RGB', l.size, GRUEN), ((W-w)//2, y), l.getchannel('A'))

def slide1():
    im = grund(11, None); d = ImageDraw.Draw(im)
    mitte(d, 330, 'Über uns', fnt('cormorant.ttf', 138), TERRA); linie(d, 432)
    f = fnt('fraunces-400.ttf', 41); y = 520
    for abs_ in (['Bevor unsere Tochter auf der Welt war,', 'hatte ich vor allem eine Frage:', 'Was zieht sie eigentlich an?'],
                 ['Online sah alles gleich aus.', 'Also habe ich selbst gesucht, Muster', 'bestellt, gewaschen und verglichen.'],
                 ['Geblieben ist nur, was ich meiner', 'eigenen Tochter anziehen würde.'],
                 ['So ist sunnozy.ch entstanden.']):
        for z in abs_: mitte(d, y, z, f, GRUEN); y += 62
        y += 40
    mitte(d, y+22, 'Alex, Gründer', fnt('cormorant.ttf', 58), TERRA)
    linie(d, 1405); logo(im, 1445, 270)
    return im

def slide2():
    im = grund(4, 1); d = ImageDraw.Draw(im)
    mitte(d, 330, 'Was uns wichtig ist', fnt('cormorant.ttf', 112), TERRA); linie(d, 432)
    y = 555
    for t, zz in (('Weich', ['100 % Baumwolle,', 'sanft zur Babyhaut.']),
                  ('Passend', ['Unsere Sets sind aufeinander', 'abgestimmt. Du musst nichts suchen.']),
                  ('Persönlich', ['Von Hand zusammengestellt und', 'aus der Schweiz verschickt.'])):
        mitte(d, y, t, fnt('fraunces-600.ttf', 56), GRUEN); y += 74
        for z in zz: mitte(d, y, z, fnt('fraunces-400.ttf', 41), TEXT); y += 60
        y += 72
    linie(d, 1405); mitte(d, 1475, 'sunnozy.ch', fnt('fraunces-600.ttf', 50), TERRA)
    return im

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    slide1().save(OUT/'01_ueber_uns.jpg', quality=95, subsampling=0)
    slide2().save(OUT/'02_was_uns_wichtig_ist.jpg', quality=95, subsampling=0)
