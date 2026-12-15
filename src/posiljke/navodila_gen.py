#!/usr/bin/env python3
"""Spletna kopija navodil vtičnikov BeeZee Pošiljke (DPD, GLS).

Vzame mapo navodila/ iz vtičnika (navodila-za-uporabo.html + img/) in ustvari
  src/posiljke/navodila/       (DPD)
  src/posiljke/gls/navodila/   (GLS)
z dodano glavo za splet (opis, canonical, vrstica z vrnitvijo na prodajno stran).
Besedilo navodil se ureja v vtičniku – tu ga ne urejaj ročno, ampak po novi verziji
vtičnika znova zaženi:

  python3 src/posiljke/navodila_gen.py dpd "<pot do vtičnika>/navodila"
  python3 src/posiljke/navodila_gen.py gls "<pot do vtičnika>/navodila"

build.py mapi prekopira v dist/ (z mapo img/).
"""
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://beezee.si"

CFG = {
    "dpd": {
        "out": os.path.join(HERE, "navodila"),
        "url": "/posiljke/navodila/",
        "sales": "/posiljke/",
        "trial": "/posiljke/prenos/",
        "name": "BeeZee Pošiljke – DPD",
        "desc": "Navodila za uporabo vtičnika BeeZee Pošiljke – DPD za WooCommerce: DPD nalepke iz naročila, tisk, stanja paketov, DPD Pickup in paketomati, neprevzeti paketi po povzetju, licenca.",
        "color": "#dc0032",
    },
    "gls": {
        "out": os.path.join(HERE, "gls", "navodila"),
        "url": "/posiljke/gls/navodila/",
        "sales": "/posiljke/gls/",
        "trial": "/posiljke/gls/prenos/",
        "name": "BeeZee Pošiljke – GLS",
        "desc": "Navodila za uporabo vtičnika BeeZee Pošiljke – GLS za WooCommerce: GLS nalepke prek MyGLS, tisk, stanja paketov, GLS paketomati in ParcelShopi, neprevzeti paketi po povzetju, licenca.",
        "color": "#061AB1",
    },
}


def build(carrier, src_dir):
    c = CFG[carrier]
    html = open(os.path.join(src_dir, "navodila-za-uporabo.html"), encoding="utf-8").read()
    head = (
        '<meta name="description" content="%(desc)s">\n'
        '<link rel="canonical" href="%(site)s%(url)s">\n'
        '<meta name="robots" content="index,follow">\n'
        '<link rel="icon" href="/favicon.ico" sizes="any">\n'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
        '<style>\n'
        '.bz-web{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:14px;flex-wrap:wrap;'
        'padding:10px 20px;background:#fff;border-bottom:3px solid %(color)s;font-size:14px}\n'
        '.bz-web a{text-decoration:none;font-weight:600}\n'
        '.bz-web .bz-back{color:#1d2327}\n'
        '.bz-web .bz-sp{flex:1}\n'
        '.bz-web .bz-cta{background:#f5b800;color:#1d2327;border-radius:999px;padding:6px 16px}\n'
        '.bz-web+.layout nav.toc{top:50px;height:calc(100vh - 50px)}\n'
        'html{scroll-padding-top:66px}\n'
        '@media (max-width:980px){.bz-web{position:relative}.bz-web+.layout nav.toc{top:0;height:auto}}\n'
        '@media print{.bz-web{display:none}}\n'
        '</style>\n'
    ) % dict(c, site=SITE)
    bar = (
        '<div class="bz-web"><a class="bz-back" href="%(sales)s">← %(name)s</a>'
        '<span class="bz-sp"></span><a href="/#kontakt">Pomoč</a>'
        '<a class="bz-cta" href="%(trial)s">Preizkusi brezplačno</a></div>\n'
    ) % c
    assert html.count("</head>") == 1 and html.count("<body>") == 1 and html.count("</body>") == 1
    html = html.replace("</head>", head + "</head>", 1).replace("<body>", "<body>\n" + bar, 1)
    html = html.replace("</body>", '<script src="/assets/js/main.js?v=20261215" defer></script>\n</body>', 1)
    if os.path.isdir(c["out"]):
        shutil.rmtree(c["out"])
    os.makedirs(c["out"])
    open(os.path.join(c["out"], "index.html"), "w", encoding="utf-8").write(html)
    shutil.copytree(os.path.join(src_dir, "img"), os.path.join(c["out"], "img"))
    n = len(os.listdir(os.path.join(c["out"], "img")))
    ver = re.search(r"verzija ([0-9.]+)", html)
    print("OK", carrier, c["url"], "verzija", ver.group(1) if ver else "?", "slik", n)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in CFG:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2])
