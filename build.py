#!/usr/bin/env python3
"""Writes the whole site into _site/: python3 build.py (standard library only).
What changes with a release is in site.json, the words are in texts/."""
import datetime, hashlib, json, pathlib, re, shutil, subprocess
from html import escape

import drawings
from logos import LOGOS

HERE = pathlib.Path(__file__).parent
OUT = HERE / "_site"
SITE = json.loads((HERE / "site.json").read_text())
URL = SITE["url"]
APPLE = SITE["appStoreId"] and f"https://apps.apple.com/app/id{SITE['appStoreId']}"
LANGUAGES = "en fr de es it pt nl pl ru tr id ja ko zh".split()
TEXTS = {code: json.loads((HERE / "texts" / f"{code}.json").read_text().replace("{n}", str(SITE["levels"])))
         for code in LANGUAGES}
# The pages the stores ask for exist in these languages only
PAPERS = ["en", "fr"]


def version(name):
    return f"/{name}?v={hashlib.sha1((HERE / 'static' / name).read_bytes()).hexdigest()[:8]}"


def path(code, page=""):
    return ("/" if code == "en" else f"/{code}/") + (f"{page}/" if page else "")


def paper(code, page):
    return path(code if code in PAPERS else "en", page)


def alternates(codes, page=""):
    links = [f'<link rel="alternate" hreflang="{TEXTS[c]["lang"]}" href="{URL}{path(c, page)}">' for c in codes]
    return "\n".join(links + [f'<link rel="alternate" hreflang="x-default" href="{URL}{path("en", page)}">'])


def head(code, title, description, codes, page=""):
    t = TEXTS[code]
    here = URL + path(code, page)
    fonts = ["latin"] if code not in ("ja", "ko", "zh") else []
    preload = "\n".join(f'<link rel="preload" href="/inter-800-{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in fonts)
    others = "\n".join(f'<meta property="og:locale:alternate" content="{TEXTS[c]["locale"]}">' for c in codes if c != code)
    apple = f'\n<meta name="apple-itunes-app" content="app-id={SITE["appStoreId"]}">' if APPLE else ""
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{here}">
{alternates(codes, page)}
<meta name="theme-color" content="#0b0b0c">
<meta name="color-scheme" content="dark">{apple}
<meta property="og:type" content="website">
<meta property="og:site_name" content="ProgressBar">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{here}">
<meta property="og:locale" content="{t['locale']}">
{others}
<meta property="og:image" content="{URL}{version('og.png')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ProgressBar">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{preload}
<link rel="stylesheet" href="{version('style.css')}">"""


def welcome():
    """At the root only, before anything is drawn: the language chosen earlier, or that of the browser."""
    return f"""<script>(() => {{
let chosen = null
try {{ chosen = localStorage.getItem("language") }} catch {{}}
const known = {json.dumps(LANGUAGES)}
const language = known.includes(chosen) ? chosen : navigator.languages.map(tag => tag.toLowerCase().split("-")[0]).find(tag => known.includes(tag))
if (!language || language === "en" || location.hash === "#en") return
document.documentElement.style.display = "none"
location.replace("/" + language + "/" + location.search)
}})()</script>"""


def device():
    """Before anything is drawn: the shop of the visitor's own phone comes first. An iPad says it is a Mac, but has fingers."""
    return """<script>(() => {
const names = document.documentElement.classList, agent = navigator.userAgent
names.add("js")
if (/iPhone|iPad|iPod/.test(agent) || (/Macintosh/.test(agent) && navigator.maxTouchPoints > 1)) names.add("apple")
else if (/Android/.test(agent)) names.add("android")
})()</script>"""


def structured(code):
    t = TEXTS[code]
    stores = [address for address in (SITE["googlePlay"], APPLE, SITE["fdroid"], SITE["itch"]) if address]
    game = {
        "@type": ["VideoGame", "MobileApplication"],
        "@id": f"{URL}/#game",
        "name": "ProgressBar",
        "alternateName": "Progressbar",
        "description": t["short"],
        "url": URL + path(code),
        "image": f"{URL}/icon-512.png",
        "genre": "Puzzle",
        "applicationCategory": "GameApplication",
        "operatingSystem": "Android, iOS" if APPLE else "Android",
        "gamePlatform": ["Android", "iOS"] if APPLE else ["Android"],
        "playMode": "https://schema.org/SinglePlayer",
        "inLanguage": [TEXTS[c]["lang"] for c in LANGUAGES],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "availability": "https://schema.org/InStock"},
        "downloadUrl": stores,
        "sameAs": stores + [SITE["gameCode"], SITE["discord"]],
        "author": {"@type": "Person", "name": "BastLast", "url": "https://github.com/BastLast"},
    }
    site = {"@type": "WebSite", "@id": f"{URL}/#site", "name": "ProgressBar", "url": f"{URL}/",
            "inLanguage": [TEXTS[c]["lang"] for c in LANGUAGES], "about": {"@id": f"{URL}/#game"}}
    data = json.dumps({"@context": "https://schema.org", "@graph": [game, site]}, ensure_ascii=False)
    return f'<script type="application/ld+json">{data.replace("</", "<\\/")}</script>'


def store(name, address, soon=""):
    """One of the shops, with its own logo; without an address, it is still to come."""
    logo = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{LOGOS[name]}"/></svg>'
    if address:
        return f'<a class="store {name.split()[0].split(".")[0].lower()}" href="{address}">{logo}<span>{name}</span></a>'
    return f'<p class="store later">{logo}<span><small>{escape(soon)}</small> {name}</span></p>'


def play(t):
    return store("Google Play", f"{SITE['googlePlay']}&amp;hl={t['lang']}")


def stores(t):
    return '<div class="stores">' + play(t) + "".join(store(name, address, t["soon"]) for name, address in (
        ("App Store", APPLE), ("F-Droid", SITE["fdroid"]),
        ("Obtainium", SITE["obtainium"]), ("itch.io", SITE["itch"]))) + "</div>"


def languages(code, codes, page=""):
    return "".join(
        f'<li><a href="{path(c, page)}" hreflang="{TEXTS[c]["lang"]}" lang="{TEXTS[c]["lang"]}"'
        f'{" aria-current=\"page\"" if c == code else ""}>{TEXTS[c]["name"]}</a></li>' for c in codes)


def menu(code, codes, page=""):
    t = TEXTS[code]
    return f"""<details class="languages">
<summary><span class="hidden">{escape(t['languages'])}: </span>{t['name']}</summary>
<ul>{languages(code, codes, page)}</ul>
</details>"""


def top(code, codes, page=""):
    t = TEXTS[code]
    # The home page already says its name, in much bigger letters, and has its languages at the bottom
    brand = f'<p class="brand"><a href="{path(code)}">ProgressBar</a></p>\n' if page else ""
    return f"""<a class="skip" href="#content">{escape(t['skip'])}</a>
<header class="top">
{brand}<a class="mine" hidden></a>
{menu(code, codes, page) if page else ""}
</header>"""


def foot(code, more=""):
    t = TEXTS[code]
    e = {k: escape(v) for k, v in t.items()}
    english = "" if code in PAPERS else ' hreflang="en"'
    return f"""<footer>
<ul>
<li><a href="{paper(code, 'privacy')}"{english}>{e['privacy']}</a></li>
<li><a href="{paper(code, 'support')}"{english}>{e['support']}</a></li>
<li><a href="{SITE['discord']}">Discord</a></li>
<li><a href="{SITE['gameCode']}">{e['code']}</a></li>
</ul>
{more}</footer>"""


def phone(number, extra=""):
    return f'<span class="screen" aria-hidden="true"><b>{number}</b><i class="bar"><i></i></i>{extra}</span>'


def level(way, colours, title, inside):
    """A level of the game to play in the page, with a few words or none at all."""
    title = f'<div class="ink"><h2>{title}</h2></div>\n' if title else ""
    return f"""<section data-way="{way}" style="{colours}">
{title}{inside}
</section>"""


def news(name, colours, title, words, drawing):
    """What the game has besides its levels, in the same few words."""
    words = f'<p class="lead">{words}</p>' if words else ""
    return f"""<section class="{name}" style="{colours}">
<div class="ink"><h2>{title}</h2>{words}</div>
<div class="phone">{drawing}</div>
</section>"""


def home(code):
    t = TEXTS[code]
    e = {k: escape(v) for k, v in t.items()}
    crownicles = SITE["crownicles"].get(code, SITE["crownicles"]["other"])
    name, what = re.split(r"\s*[,、，]\s*", t["crown"], maxsplit=1)
    drawn = lambda name, extra="": (f'<button class="phone" type="button" aria-label="{e[name]}">'
                                    f'<span class="screen scene">{getattr(drawings, name)()}</span>{extra}</button>')
    levels = "\n\n".join([
        level("shake", "--c:var(--coral);--tint:var(--violet)", e["shake"],
              f'<button class="phone" type="button" aria-label="12. {e["shake"]}">{phone(12)}</button>'),
        level("turn", "--c:var(--blue);--tint:var(--yellow)", e["turn"],
              f'<button class="phone" type="button" aria-pressed="false" aria-label="37. {e["turn"]}">{phone(37)}</button>'),
        level("cat", "--c:var(--violet);--tint:var(--pink)", "", drawn("cat", f'<span class="no-no" aria-hidden="true">{e["no"]}</span>')),
        level("basket", "--c:var(--pink);--tint:var(--violet)", "", drawn("basket")),
        level("nothing", "--c:var(--cream);--tint:var(--orange)", e["nothing"],
              f"""<div class="phone">{phone(19, '<span class="plus">+</span>')}</div>"""),
        news("hard", "--c:var(--ember);--tint:var(--ember)", f'<small>HARDCORE</small>{e["hard"]}', "",
             '<span class="screen" aria-hidden="true"><b>8</b><i class="broken"><i></i><i></i></i></span>'),
        news("make", "--c:var(--green);--tint:var(--green)", e["make"], e["making"], phone(101, '<span class="plus">+</span>')),
    ])
    start = head(code, t['title'], f"{t['short']} {t['free']}", LANGUAGES)
    if code == "en":
        start = start.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + welcome(), 1)
    return f"""{start}
{structured(code)}
{device()}
<script src="{version('language.js')}" defer></script>
<script src="{version('play.js')}" defer></script>
</head>
<body>
{top(code, LANGUAGES)}
<main id="content">

<section class="hero" data-way="press" style="--c:var(--yellow)">
<div class="ink">
<h1>ProgressBar</h1>
<p class="lead">{e['hook']}</p>
</div>
<div class="act">
{stores(t)}
<button class="key" type="button" aria-label="+ {e['press']}">+</button>
</div>
</section>

{levels}

<section class="total" style="--c:var(--orange)">
<div class="ink">
<p class="percent" aria-hidden="true">100 %</p>
<h2 class="done">{e['full']}</h2>
</div>
<div class="act"><div class="stores both">{play(t)}{store("App Store", APPLE, t["soon"])}</div></div>
</section>

<a class="crown" href="{crownicles}">
<img class="kingdom" src="/kingdom.webp" srcset="/kingdom-small.webp 800w, /kingdom.webp 1600w" sizes="max(100vw, 150svh)" width="1600" height="800" alt="" loading="lazy">
<span class="ours"><small>{e['maker']}</small> <b>{name}</b> <span>{escape(what)}</span> <i><img src="/crownicles.png" width="96" height="96" alt="" loading="lazy">crownicles.com</i></span>
</a>

</main>
{foot(code, menu(code, LANGUAGES))}
<div class="page" role="progressbar" aria-label="{e['progress']}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i></i></div>
<p class="hidden" role="status"></p>
</body>
</html>
"""


def article(code, page):
    """A page written in pages/<page>.<language>.html, its first line being its description."""
    first, body = (HERE / "pages" / f"{page}.{code}.html").read_text().split("\n", 1)
    title = re.search(r"<h1>(.*?)</h1>", body).group(1)
    return f"""{head(code, f"{title} · ProgressBar", first, PAPERS, page)}
<script src="{version('language.js')}" defer></script>
</head>
<body class="paper">
{top(code, PAPERS, page)}
<main id="content">
{body.strip()}
</main>
{foot(code)}
</body>
</html>
"""


def lost():
    t = TEXTS["en"]
    page = head("en", "404 · ProgressBar", t["short"], ["en"])
    page = re.sub(r'<link rel="(canonical|alternate)".*\n', "", page).replace(
        '<meta name="theme', '<meta name="robots" content="noindex">\n<meta name="theme', 1)
    return f"""{page}
</head>
<body>
{top('en', LANGUAGES)}
<main id="content">
<section class="lost" style="--c:var(--coral);--p:40.4%">
<div class="ink"><h1>40.4 %</h1><p class="lead">This page never finished loading.<br><span lang="fr">Cette page n’a jamais fini de charger.</span></p></div>
<div class="act"><a class="store" href="/"><span>ProgressBar</span></a></div>
</section>
</main>
</body>
</html>
"""


def sitemap(pages):
    # The day of the last commit, not of the build
    day = subprocess.run(["git", "log", "-1", "--format=%cs"], cwd=HERE, capture_output=True, text=True).stdout.strip()
    day = day or datetime.date.today().isoformat()
    urls = ""
    for code, page, codes in pages:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{TEXTS[c]["lang"]}" href="{URL}{path(c, page)}"/>' for c in codes)
        links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL}{path("en", page)}"/>'
        urls += f"<url><loc>{URL}{path(code, page)}</loc><lastmod>{day}</lastmod>{links}</url>\n"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(HERE / "static", OUT)
    pages = [(code, "", LANGUAGES) for code in LANGUAGES]
    pages += [(code, page, PAPERS) for page in ("privacy", "support") for code in PAPERS]
    for code, page, _ in pages:
        folder = OUT / path(code, page).strip("/")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(article(code, page) if page else home(code))
    (OUT / "404.html").write_text(lost())
    (OUT / "sitemap.xml").write_text(sitemap(pages))
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
    print(f"{len(pages)} pages in {OUT}")


if __name__ == "__main__":
    main()
