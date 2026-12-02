# Bor, ecset és fakanál – Szabó Ernő emlékoldala

Szabó Ernő (tanító, pedagógus, gasztronómus és festő) munkásságának emléket állító statikus weboldal.

- **Élő oldal:** [https://www.boresecset.hu/](https://www.boresecset.hu/)
- **Hosztolás:** GitHub Pages (`CNAME`: `www.boresecset.hu`)

## Oldalak

- `index.html` – Kezdőlap (életrajzi összefoglaló)
- `abor.html` – *A bor*
- `majdnemvers.html` – *Majdnem vers* (versek és saját illusztrációk)
- `gallery.html` – Galéria (festmények natív `<dialog>` alapú képnagyítóval)
- `bibliography.html` – Bibliográfia (megjelent kötetek)
- `media.html` – Média (archív televíziós felvételek)
- `404.html` – Egyedi hibaoldal

## Projektfelépítés

```text
.
├── build.py                # Függőségmentes Python 3 statikus oldalgeneráló
├── src/
│   ├── templates/
│   │   └── base.html       # Közös fejléc, navigáció, lábléc és SEO/OG/JSON-LD sablon
│   └── pages/              # Az egyes oldalak egyedi tartalma és metaadatai
├── images/
│   ├── avif/               # Optimalizált AVIF képek (<picture> forrásként)
│   └── gallery/            # Festmények és könyvborítók eredeti JPG fájljai
├── styles.css              # Közös reszponzív stíluslap
├── CNAME                   # GitHub Pages egyedi domain beállítás
├── robots.txt              # Keresőrobotok szabályai
├── sitemap.xml             # Oldaltérkép
└── majdnemvers.epub        # A Majdnem vers kötet EPUB változata
```

## Fejlesztés és build

A HTML oldalak forrásai a `src/templates/base.html` és a `src/pages/*.html` fájlokban találhatók. Módosítás után a gyökérkönyvtárban lévő statikus HTML fájlok az alábbi paranccsal generálhatók újra (külső csomagok telepítése nélkül, Python 3-mal):

```bash
python3 build.py
```

### Helyi előnézet

A böngészőben történő teszteléshez érdemes helyi webszervert indítani (a YouTube-beágyazások és a `<picture>` / relatív útvonalak helyes működéséhez):

```bash
python3 -m http.server 8000
```

Ezután az oldal megnyitható a `http://localhost:8000` címen.
