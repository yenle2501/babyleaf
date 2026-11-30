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
- Die Skripte in `tools/` finden alte Pfade weiterhin (`import umzug`)
- Standardmusik: `allgemein/musik/alex-morgan_no-copyright-music.mp3`
- Neu erzeugt: `python3 tools/umstrukturieren_coming_soon.py` (Probe ohne `--los`)

| Ordner | Produkt | Fotos | Reels | Videos |
|---|---|---:|---:|---:|
| `produkte/bauernhof/` | «Bauernhof» (Happy Baby) | 44 | 6 | 0 |
| `produkte/best-family/` | Erstausstattung «Best Family» Teddy | 50 | 12 | 2 |
| `produkte/blumenwiese-musselin/` | «Blumenwiese» Musselin | 20 | 8 | 2 |
| `produkte/body-dino/` | Body-Set «Dino» | 6 | 0 | 0 |
| `produkte/body-dinosaur/` | Body-Set «Dinosaur» | 5 | 0 | 0 |
| `produkte/body-growing-up-strong/` | Body-Set «Growing up strong» | 9 | 0 | 0 |
| `produkte/body-i-like-flying/` | Body-Set «I like flying» | 14 | 0 | 0 |
| `produkte/body-i-love-hugs/` | Body-Set «I love Hugs» | 10 | 0 | 0 |
| `produkte/body-i-love-my-mum/` | Body-Set «I love my Mum» | 11 | 0 | 0 |
| `produkte/body-i-love-my-mummy/` | Body-Set «I love my Mummy» | 22 | 3 | 0 |
| `produkte/body-little-love/` | Body-Set «Little Love» | 7 | 0 | 0 |
| `produkte/body-little-one/` | Body-Set «Little One» | 7 | 0 | 0 |
| `produkte/body-love-more/` | Body-Set «Love More» | 5 | 0 | 0 |
| `produkte/body-lovely-little-girl/` | Body-Set «Lovely Little Girl» | 15 | 0 | 0 |
| `produkte/body-mum-dad-me/` | Body-Set «Mum Dad Me» | 27 | 0 | 0 |
| `produkte/body-princess/` | Body 3er-Set «Princess» | 2 | 0 | 0 |
| `produkte/body-sweet-friends/` | Body-Set «Sweet Friends» | 4 | 0 | 0 |
| `produkte/born-in-2027/` | «Born in 2027» Rosa und Blau zusammen | 0 | 2 | 0 |
| `produkte/born-in-2027-blau/` | Erstausstattung «Born in 2027» Hellblau | 13 | 4 | 0 |
| `produkte/born-in-2027-rosa/` | Erstausstattung «Born in 2027» Rosa | 30 | 2 | 0 |
| `produkte/dino-cool-dude/` | «Cool Dude» Dino | 17 | 2 | 0 |
| `produkte/eisbaer-taupe/` | «Eisbär» Taupe | 29 | 4 | 0 |
| `produkte/gaensebluemchen/` | «It's a baby girl» Gänseblümchen, 8-teilig | 49 | 16 | 3 |
| `produkte/gaensebluemchen-beautiful/` | «Beautiful» Gänseblümchen, 3-teilig | 22 | 4 | 0 |
| `produkte/geschenkboxen/` | Weihnachts-Geschenkboxen (alle Boxen) | 439 | 12 | 3 |
| `produkte/geschenksets-laetzchen/` | Lätzchen-&-Söckchen-Geschenksets | 28 | 0 | 0 |
| `produkte/halstuecher/` | Halstücher (alle) | 39 | 6 | 0 |
| `produkte/hase-lila/` | «little and cute» Hase Lila | 35 | 2 | 0 |
| `produkte/hase-rosa/` | «Hase» Rosa | 46 | 2 | 0 |
| `produkte/heissluftballon-dream-big/` | «Dream big» Heissluftballon | 12 | 0 | 0 |
| `produkte/hello-little-bear/` | «Hello Little Bear» Creme | 52 | 13 | 2 |
| `produkte/hello-schmetterling/` | «Hello» Schmetterling | 46 | 0 | 0 |
| `produkte/hello-spitze/` | «Hello» Rosa mit Spitze | 22 | 5 | 3 |
| `produkte/hello-world/` | «Hello World» Blätter-Print | 81 | 0 | 0 |
| `produkte/hello-world-creme/` | «Hello World» Creme | 30 | 0 | 0 |
| `produkte/hosen-baeren/` | Hosen 3er-Set «Bären» | 14 | 0 | 0 |
| `produkte/hosen-herzen/` | Hosen 3er-Set «Herzen» | 14 | 0 | 0 |
| `produkte/i-love-dad-mom/` | «I ♥ Dad Mom» | 35 | 2 | 0 |
| `produkte/i-love-dogs/` | «I love Dogs» Creme | 51 | 2 | 0 |
| `produkte/i-love-you-dad/` | «I love you Dad» | 12 | 0 | 0 |
| `produkte/jogginghosen/` | Jogginghosen 5er-Set | 4 | 0 | 0 |
| `produkte/knotenmuetzen-baer/` | Knotenmützen «Bär» | 10 | 0 | 0 |
| `produkte/leggings/` | Leggings 5er-Set | 6 | 0 | 1 |
| `produkte/little-and-loved/` | «Little and Loved» | 66 | 7 | 1 |
| `produkte/little-bear-gerippt/` | «Little Bear» gerippt Hafer | 11 | 0 | 0 |
| `produkte/little-bear-rosa/` | «Little Bear» Rosa | 29 | 0 | 0 |
| `produkte/little-princess-krone/` | «Little Princess» Krone, 8-teilig | 43 | 24 | 5 |
| `produkte/little-princess-wickelbody/` | «Little Princess» 3-teilig (Wickelbody) | 13 | 4 | 0 |
| `produkte/muetzen-schleifen/` | Mützen «Schleifen» | 9 | 0 | 0 |
| `produkte/mulltuecher/` | Mulltücher (alle) | 21 | 0 | 0 |
| `produkte/princess/` | Erstausstattung «Princess» Rosa | 64 | 5 | 2 |
| `produkte/smile-salbeigruen/` | «Smile» Salbeigrün | 33 | 2 | 0 |
| `produkte/soeckchen/` | Söckchen (alle) | 26 | 0 | 0 |
| `produkte/sommer-sets/` | Sommer-Sets | 14 | 0 | 0 |
| `produkte/strampler-avocado/` | Strampler «Avocado» | 10 | 0 | 0 |
| `produkte/strampler-blumen-hase/` | Strampler-Set «Blumen & Hase» | 15 | 2 | 0 |
| `produkte/strampler-kaetzchen-tulpen/` | Strampler-Set «Kätzchen & Tulpen» | 15 | 2 | 0 |
| `produkte/strampler-kirschen/` | Strampler «Kirschen» (mit «Smile» Weinrot) | 16 | 4 | 0 |
| `produkte/strampler-little-princess/` | Strampler 3er-Set «Little Princess» | 15 | 2 | 0 |
| `produkte/strampler-naturtoene/` | Strampler «Naturtöne» | 4 | 0 | 0 |
| `produkte/strampler-segelboote/` | Strampler «Segelboote» | 16 | 2 | 0 |
| `produkte/strampler-sweet-home/` | Strampler-Set «Sweet Home» | 16 | 0 | 0 |
| `produkte/strampler-waldtiere/` | Strampler «Waldtiere» | 15 | 0 | 0 |
| `produkte/teddy-rosa-punkte/` | «Teddy» Rosa Punkte | 24 | 0 | 0 |
| `produkte/teddybaer/` | «Teddybär» Creme | 65 | 5 | 1 |
| `produkte/turban-muetzen/` | Turban-Mützen | 12 | 0 | 0 |
| `produkte/velours/` | Strampler «Velours» | 0 | 10 | 5 |
| `produkte/wal-blau/` | «Wal» Hellblau | 31 | 2 | 0 |
| `produkte/waldbaer-creme/` | «Waldbär» Creme | 50 | 0 | 0 |
| `produkte/weltall/` | «Little One» Weltall | 35 | 4 | 0 |
| `allgemein/` | ohne eindeutiges Produkt | 425 | 95 | 8 (+ Musik 6) |
