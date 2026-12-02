#!/usr/bin/env python3
"""Zero-dependency static site builder for boresecset.hu.

Renders src/pages/*.html into the repository root using src/templates/base.html.
"""

import html
import json
import os
import re

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(ROOT_DIR, "src", "templates", "base.html")
PAGES_DIR = os.path.join(ROOT_DIR, "src", "pages")
DEFAULT_OG_IMAGE = "https://www.boresecset.hu/images/ex_libris_erno.jpg"

PAGE_OG_IMAGES = {
    "index.html": "https://www.boresecset.hu/images/szabo_erno_pastel.jpg",
    "majdnemvers.html": "https://www.boresecset.hu/images/mvers_illu0.jpg",
    "gallery.html": "https://www.boresecset.hu/images/gallery/BEF_painting_4.jpg",
    "bibliography.html": "https://www.boresecset.hu/images/gallery/BEF_covers_BEF.jpg",
}

NAV_LINKS = [
    ("index.html", "Kezdőlap"),
    ("abor.html", "A bor"),
    ("majdnemvers.html", "Majdnem vers"),
    ("gallery.html", "Galéria"),
    ("bibliography.html", "Bibliográfia"),
    ("media.html", "Média"),
]


def parse_page(raw: str) -> tuple[dict[str, str], str]:
    """Parse leading HTML comment frontmatter and return (meta, body)."""
    m = re.match(r"^\s*<!--\s*\n(.*?)\n-->\s*\n(.*)$", raw, re.DOTALL)
    if not m:
        raise ValueError("Missing frontmatter comment block at top of page")
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line:
            continue
        key, _, val = line.partition(":")
        meta[key.strip()] = val.strip()
    return meta, m.group(2).strip() + "\n"


def render_nav(active_filename: str) -> str:
    items = []
    for href, label in NAV_LINKS:
        if href == active_filename:
            items.append(
                f'      <li class="current"><a href="{href}" aria-current="page">{label}</a></li>'
            )
        else:
            items.append(f'      <li><a href="{href}">{label}</a></li>')
    return "\n".join(items)


def build_json_ld(meta: dict[str, str], og_image: str) -> str:
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": "Bor, ecset és fakanál",
                "url": "https://www.boresecset.hu/",
                "inLanguage": "hu",
            },
            {
                "@type": "Person",
                "name": "Szabó Ernő",
                "description": "Tanító, pedagógus, gasztronómus és festő.",
                "image": "https://www.boresecset.hu/images/szabo_erno_pastel.jpg",
                "url": "https://www.boresecset.hu/",
            },
            {
                "@type": "WebPage",
                "name": meta["title"],
                "description": meta["description"],
                "url": meta["canonical"],
                "primaryImageOfPage": og_image,
                "inLanguage": "hu",
            },
        ],
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def build() -> None:
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        template = f.read()

    for filename in sorted(os.listdir(PAGES_DIR)):
        if not filename.endswith(".html"):
            continue
        src_path = os.path.join(PAGES_DIR, filename)
        with open(src_path, "r", encoding="utf-8") as f:
            meta, content = parse_page(f.read())

        og_image = meta.get("og_image") or PAGE_OG_IMAGES.get(filename, DEFAULT_OG_IMAGE)
        json_ld = build_json_ld(meta, og_image)

        rendered = (
            template.replace("{{title}}", html.escape(meta["title"], quote=True))
            .replace("{{description}}", html.escape(meta["description"], quote=True))
            .replace("{{canonical}}", html.escape(meta["canonical"], quote=True))
            .replace("{{og_image}}", html.escape(og_image, quote=True))
            .replace("{{json_ld}}", json_ld)
            .replace("{{nav_items}}", render_nav(filename))
            .replace("{{content}}", content)
        )

        out_path = os.path.join(ROOT_DIR, filename)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(rendered)
        print(f"Built {filename}")


if __name__ == "__main__":
    build()
