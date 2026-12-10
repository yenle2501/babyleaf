"""Alte Pfade nach den Umzügen automatisch finden (09.11.2026 und 30.11.2026: coming-soon nach Produkt).

Wird von den Skripten importiert (`import umzug`). Danach finden Bild-, Datei- und ffmpeg-Aufrufe Dateien auch unter
ihrem alten Pfad: Image.open, open, os.path.exists/isfile/isdir, os.listdir, os.makedirs, glob.glob und die Argumente
von subprocess (ffmpeg). Ganze alte Ordner, die komplett an einen neuen Ort gezogen sind, werden ebenfalls umgeleitet
(auch für neue Ausgabedateien). Pfade, die es gibt, bleiben unverändert.
"""
import os, json, glob as _glob, builtins, subprocess
from PIL import Image

_EXISTS = os.path.exists                     # Originale, bevor sie unten umgeleitet werden
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))           # sunnozy-content
POSTS = os.path.join(ROOT, 'posts')
_DATEI, _ORDNER = {}, {}


def _laden():
    karten = []
    alt09 = os.path.join(POSTS, 'umzug_2026-11-09.json')
    if _EXISTS(alt09):
        karten.append({os.path.join(POSTS, a): os.path.join(POSTS, z) for a, z in json.load(open(alt09)).items()})
    neu30 = os.path.join(POSTS, 'coming-soon', 'umzug_2026-11-30.json')
    if _EXISTS(neu30):
        karten.append({os.path.join(ROOT, a): os.path.join(ROOT, z) for a, z in json.load(open(neu30)).items()})
    dup = os.path.join(POSTS, 'coming-soon', 'umzug_2026-12-01_duplikate.json')     # gelöschte Duplikate → behaltene Kopie
    if _EXISTS(dup):
        karten.append({os.path.join(ROOT, a): os.path.join(ROOT, z) for a, z in json.load(open(dup)).items()})
    # Ketten auflösen: alt → zwischen → neu
    alle = {}
    for k in karten:
        alle.update(k)
    for a in list(alle):
        z, n = alle[a], 0
        while z in alle and n < 5:
            z, n = alle[z], n + 1
        alle[a] = z
    _DATEI.update(alle)
    # Ordner, deren Dateien alle am selben neuen Ort liegen
    gruppen = {}
    for a, z in alle.items():
        da, dz = os.path.dirname(a), os.path.dirname(z)
        if os.path.basename(a) == os.path.basename(z):
            gruppen.setdefault(da, set()).add(dz)
    for da, ziele in gruppen.items():
        if len(ziele) == 1 and not _EXISTS(da):      # nur Ordner, die es nicht mehr gibt (sonst landen neue Ausgaben falsch)
            _ORDNER[da] = next(iter(ziele))


_laden()
_ORDNER_SORT = sorted(_ORDNER, key=len, reverse=True)


def neu(p):
    """Alter Pfad → neuer Pfad (oder unverändert)."""
    if not isinstance(p, (str, os.PathLike)):
        return p
    s = os.fspath(p)
    if not s or _EXISTS(s):
        return p
    a = os.path.abspath(s)
    if a in _DATEI:
        return _DATEI[a]
    if a in _ORDNER:
        return _ORDNER[a]
    for d in _ORDNER_SORT:
        if a.startswith(d + os.sep):
            return _ORDNER[d] + a[len(d):]
    return p


# ---- Umleitungen ----
_open, _img_open = builtins.open, Image.open
_exists, _isfile, _isdir, _listdir, _makedirs, _glob_glob = os.path.exists, os.path.isfile, os.path.isdir, os.listdir, os.makedirs, _glob.glob
_Popen_init = subprocess.Popen.__init__


def _mk(f):
    def w(p, *a, **k):
        return f(neu(p), *a, **k)
    return w


builtins.open = _mk(_open)
Image.open = _mk(_img_open)
os.listdir = lambda p='.': _listdir(neu(p))
os.makedirs = lambda p, *a, **k: _makedirs(neu(p), *a, **k)


def _ex(f):
    def w(p):
        return f(p) or (neu(p) != p and f(neu(p)))
    return w


os.path.exists, os.path.isfile, os.path.isdir = _ex(_exists), _ex(_isfile), _ex(_isdir)


def _glob_neu(muster, *a, **k):
    r = _glob_glob(muster, *a, **k)
    if r:
        return r
    d = os.path.dirname(os.path.abspath(muster))
    n = neu(d)
    return _glob_glob(os.path.join(os.fspath(n), os.path.basename(muster)), *a, **k) if n != d else r


_glob.glob = _glob_neu


def _popen(self, args, *a, **k):
    if isinstance(args, (list, tuple)):
        args = [neu(x) if isinstance(x, str) and os.sep in x else x for x in args]
    return _Popen_init(self, args, *a, **k)


subprocess.Popen.__init__ = _popen
