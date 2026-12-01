# Coming soon: nach Produkt geordnet (30.11.2026)

Alles in diesem Ordner liegt pro Produkt zusammen:

```
produkte/<produkt>/fotos/   Bilder (Shop, Marktplatz, Ads, Instagram, Präsentation …)
produkte/<produkt>/reels/   fertige Reels und ihre Titelbilder
produkte/<produkt>/videos/  Rohclips (z.B. «original»)
allgemein/                  ohne eindeutiges Produkt: Pakete, Kampagnen mit mehreren Produkten, Countdown, Follow-back, Musik
```

Innerhalb von `fotos/`, `reels/` und `videos/` bleibt der frühere Unterordner erhalten (z.B. `fotos/shopify-hauptbilder-klar/bilder/…`, `fotos/marktplatz/…`), damit man sieht, wofür ein Bild gemacht wurde.

- Zuordnung jeder Datei alt → neu: `umzug_2026-11-30.json`
- **Aufgeräumt 01.12.2026:** alle Ordner `marktplatz-galaxus-amazon` (Galaxus/Amazon-Bilder, Freisteller, Einzelteile) und `ohne_logo` gelöscht, dazu 312 doppelte Fotos/Videos (gleicher Inhalt, eine Kopie bleibt). Gelöschtes Duplikat → behaltene Kopie: `umzug_2026-12-01_duplikate.json`. Alles bleibt in der Git-Historie wiederherstellbar.
- Die Skripte in `tools/` finden alte Pfade weiterhin (`import umzug`)
- Standardmusik: `allgemein/musik/alex-morgan_no-copyright-music.mp3`
- Neu erzeugt: `python3 tools/umstrukturieren_coming_soon.py` (Probe ohne `--los`)

| Ordner | Produkt | Fotos | Reels | Videos |
|---|---|---:|---:|---:|
| `produkte/bauernhof/` | «Bauernhof» (Happy Baby) | 20 | 6 | 0 |
| `produkte/best-family/` | Erstausstattung «Best Family» Teddy | 26 | 12 | 2 |
| `produkte/blumenwiese-musselin/` | «Blumenwiese» Musselin | 18 | 8 | 2 |
| `produkte/body-dino/` | Body-Set «Dino» | 5 | 0 | 0 |
| `produkte/body-dinosaur/` | Body-Set «Dinosaur» | 5 | 0 | 0 |
| `produkte/body-growing-up-strong/` | Body-Set «Growing up strong» | 8 | 0 | 0 |
| `produkte/body-i-like-flying/` | Body-Set «I like flying» | 14 | 0 | 0 |
| `produkte/body-i-love-hugs/` | Body-Set «I love Hugs» | 10 | 0 | 0 |
| `produkte/body-i-love-my-mum/` | Body-Set «I love my Mum» | 11 | 0 | 0 |
| `produkte/body-i-love-my-mummy/` | Body-Set «I love my Mummy» | 22 | 3 | 0 |
| `produkte/body-little-love/` | Body-Set «Little Love» | 7 | 0 | 0 |
| `produkte/body-little-one/` | Body-Set «Little One» | 7 | 0 | 0 |
| `produkte/body-love-more/` | Body-Set «Love More» | 5 | 0 | 0 |
| `produkte/body-lovely-little-girl/` | Body-Set «Lovely Little Girl» | 14 | 0 | 0 |
| `produkte/body-mum-dad-me/` | Body-Set «Mum Dad Me» | 26 | 0 | 0 |
| `produkte/body-princess/` | Body 3er-Set «Princess» | 2 | 0 | 0 |
| `produkte/body-sweet-friends/` | Body-Set «Sweet Friends» | 4 | 0 | 0 |
| `produkte/born-in-2027/` | «Born in 2027» Rosa und Blau zusammen | 0 | 2 | 0 |
| `produkte/born-in-2027-blau/` | Erstausstattung «Born in 2027» Hellblau | 11 | 4 | 0 |
| `produkte/born-in-2027-rosa/` | Erstausstattung «Born in 2027» Rosa | 30 | 2 | 0 |
| `produkte/dino-cool-dude/` | «Cool Dude» Dino | 15 | 2 | 0 |
| `produkte/eisbaer-taupe/` | «Eisbär» Taupe | 29 | 4 | 0 |
| `produkte/gaensebluemchen/` | «It's a baby girl» Gänseblümchen, 8-teilig | 24 | 12 | 2 |
| `produkte/gaensebluemchen-beautiful/` | «Beautiful» Gänseblümchen, 3-teilig | 22 | 4 | 0 |
| `produkte/geschenkboxen/` | Weihnachts-Geschenkboxen (alle Boxen) | 404 | 12 | 3 |
| `produkte/geschenksets-laetzchen/` | Lätzchen-&-Söckchen-Geschenksets | 22 | 0 | 0 |
| `produkte/halstuecher/` | Halstücher (alle) | 39 | 6 | 0 |
| `produkte/hase-lila/` | «little and cute» Hase Lila | 16 | 2 | 0 |
| `produkte/hase-rosa/` | «Hase» Rosa | 20 | 2 | 0 |
| `produkte/heissluftballon-dream-big/` | «Dream big» Heissluftballon | 10 | 0 | 0 |
| `produkte/hello-little-bear/` | «Hello Little Bear» Creme | 32 | 13 | 2 |
| `produkte/hello-schmetterling/` | «Hello» Schmetterling | 21 | 0 | 0 |
| `produkte/hello-spitze/` | «Hello» Rosa mit Spitze | 19 | 5 | 3 |
| `produkte/hello-world/` | «Hello World» Blätter-Print | 45 | 0 | 0 |
| `produkte/hello-world-creme/` | «Hello World» Creme | 18 | 0 | 0 |
| `produkte/hosen-baeren/` | Hosen 3er-Set «Bären» | 12 | 0 | 0 |
| `produkte/hosen-herzen/` | Hosen 3er-Set «Herzen» | 12 | 0 | 0 |
| `produkte/i-love-dad-mom/` | «I ♥ Dad Mom» | 16 | 2 | 0 |
| `produkte/i-love-dogs/` | «I love Dogs» Creme | 36 | 2 | 0 |
| `produkte/i-love-you-dad/` | «I love you Dad» | 10 | 0 | 0 |
| `produkte/jogginghosen/` | Jogginghosen 5er-Set | 4 | 0 | 0 |
| `produkte/knotenmuetzen-baer/` | Knotenmützen «Bär» | 8 | 0 | 0 |
| `produkte/leggings/` | Leggings 5er-Set | 6 | 0 | 1 |
| `produkte/little-and-loved/` | «Little and Loved» | 40 | 7 | 1 |
| `produkte/little-bear-gerippt/` | «Little Bear» gerippt Hafer | 9 | 0 | 0 |
| `produkte/little-bear-rosa/` | «Little Bear» Rosa | 29 | 0 | 0 |
| `produkte/little-princess-krone/` | «Little Princess» Krone, 8-teilig | 21 | 24 | 5 |
| `produkte/little-princess-wickelbody/` | «Little Princess» 3-teilig (Wickelbody) | 11 | 4 | 0 |
| `produkte/muetzen-schleifen/` | Mützen «Schleifen» | 9 | 0 | 0 |
| `produkte/mulltuecher/` | Mulltücher (alle) | 21 | 0 | 0 |
| `produkte/princess/` | Erstausstattung «Princess» Rosa | 44 | 5 | 2 |
| `produkte/smile-salbeigruen/` | «Smile» Salbeigrün | 23 | 2 | 0 |
| `produkte/soeckchen/` | Söckchen (alle) | 26 | 0 | 0 |
| `produkte/sommer-sets/` | Sommer-Sets | 14 | 0 | 0 |
| `produkte/strampler-avocado/` | Strampler «Avocado» | 8 | 0 | 0 |
| `produkte/strampler-blumen-hase/` | Strampler-Set «Blumen & Hase» | 13 | 2 | 0 |
| `produkte/strampler-kaetzchen-tulpen/` | Strampler-Set «Kätzchen & Tulpen» | 13 | 2 | 0 |
| `produkte/strampler-kirschen/` | Strampler «Kirschen» (mit «Smile» Weinrot) | 14 | 4 | 0 |
| `produkte/strampler-little-princess/` | Strampler 3er-Set «Little Princess» | 13 | 2 | 0 |
| `produkte/strampler-naturtoene/` | Strampler «Naturtöne» | 4 | 0 | 0 |
| `produkte/strampler-segelboote/` | Strampler «Segelboote» | 14 | 2 | 0 |
| `produkte/strampler-sweet-home/` | Strampler-Set «Sweet Home» | 14 | 0 | 0 |
| `produkte/strampler-waldtiere/` | Strampler «Waldtiere» | 13 | 0 | 0 |
| `produkte/teddy-rosa-punkte/` | «Teddy» Rosa Punkte | 15 | 0 | 0 |
| `produkte/teddybaer/` | «Teddybär» Creme | 39 | 5 | 1 |
| `produkte/turban-muetzen/` | Turban-Mützen | 12 | 0 | 0 |
| `produkte/velours/` | Strampler «Velours» | 0 | 10 | 5 |
| `produkte/wal-blau/` | «Wal» Hellblau | 14 | 2 | 0 |
| `produkte/waldbaer-creme/` | «Waldbär» Creme | 34 | 0 | 0 |
| `produkte/weltall/` | «Little One» Weltall | 31 | 4 | 0 |
| `allgemein/` | ohne eindeutiges Produkt | 393 | 94 | 8 (+ Musik 6) |
