#!/usr/bin/env python3
"""Generates the multi-page proposal sites. Run:  python3 _build/build.py
Every company shares the same page structure; only data_<company>.py (content, palette, fonts) differs."""
import re
import html, json, pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
NOINDEX = True  # proposals must not compete with the clients' live sites; flip to False when a site goes live

esc = lambda s: html.escape(str(s), quote=True)
CTA = lambda co: co.get("cta", "Request a Free Estimate")
CTAS = lambda co: co.get("cta_short", "Free Estimate")
FREE = lambda co: co.get("free", True)
LAY = lambda co, k, d="": co.get("lay", {}).get(k, d)
BG = lambda co, k: (lambda v: f' class="{v}"' if v else "")(co.get("lay", {}).get("bg", {}).get(k, ""))


def logo_html(co, depth):
    if co.get("logo"):
        return f'<img src="{U(depth, co["logo"])}" alt="{esc(co["name"])} logo">'
    return f'<span class="wm"><b>{esc(co["short"])}</b><i>{esc(co["trade"])} · {esc(co["city"])}, {co["state"]}</i></span>'

FOOT_RECOLOR = {"solis-brothers-masonry", "aroldos-painting", "legacy-stoneworks", "cesars-hardwood-floors", "aguilera-construction"}


def footer_logo(co):
    """Pending sites: transparent footer logo (no white plate). Flood-removes a flat white/black backdrop; near-black art is lightened so it reads on dark."""
    from PIL import Image
    src = ROOT / co["key"] / (co["logo"] or "")
    if not co.get("logo") or not src.exists():
        return None
    custom = ROOT / co["key"] / "img" / "logo-footer-src.png"
    if custom.exists():  # hand-cleaned footer logo supplied by the team: use as is
        ci = Image.open(custom).convert("RGBA")
        bb = ci.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
        ci = ci.crop(bb) if bb else ci
        ci.save(ROOT / co["key"] / "img" / "logo-footer.png", optimize=True)
        return "img/logo-footer.png"
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    px = im.load()
    # flood fill from the border over pixels close to the backdrop colour
    seeds = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]
    for sx, sy in seeds:
        base = px[sx, sy]
        if base[3] < 250:
            continue
        stack, seen = [(sx, sy)], set()
        while stack:
            x, y = stack.pop()
            if (x, y) in seen or not (0 <= x < w and 0 <= y < h):
                continue
            seen.add((x, y))
            p = px[x, y]
            if p[3] and sum(abs(p[i] - base[i]) for i in range(3)) < 90:
                px[x, y] = (p[0], p[1], p[2], 0)
                stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    # soften the white fringe left around anti-aliased edges
    from PIL import ImageFilter
    near = im.getchannel("A").point(lambda v: 255 if v == 0 else 0).filter(ImageFilter.MaxFilter(5))
    npx = near.load()
    for y in range(h):
        for x in range(w):
            if npx[x, y] and px[x, y][3]:
                r, g, b, a = px[x, y]
                m = min(r, g, b)
                if m > 170:
                    px[x, y] = (r, g, b, int(a * max(0, 255 - m) / 85))
    if co["key"] in FOOT_RECOLOR:
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if a and (.299 * r + .587 * g + .114 * b) < 95:
                    px[x, y] = (244, 241, 234, a)
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox:
        im = im.crop(bbox)
    dst = ROOT / co["key"] / "img" / "logo-footer.png"
    im.save(dst, optimize=True)
    return "img/logo-footer.png"


def U(depth, url=""):
    return ("../" * depth + url) if (depth or url) else "./"


def theme_css(t):
    vs = ";".join(f"--{k}:{v}" for k, v in t["vars"].items())
    return f":root{{--e:cubic-bezier(.2,0,0,1);{vs}}}\n"


def company_css(co):
    f = HERE / f"theme_{co['key']}.css"
    if not f.exists():
        return ""
    t = f.read_text(encoding="utf-8")
    if co.get("lay", {}).get("cta_photo"):
        # pending sites: let the texture photo show through (lighter tint, brand color still readable)
        t = t.replace("url(../img/tex-blue.webp)", "var(--tex-c)")
        t = re.sub(r"linear-gradient\(rgba\(([\d,]+),\.9\),rgba\(\1,\.9[23]\)\)", r"linear-gradient(rgba(\1,.7),rgba(\1,.76))", t)
        t = re.sub(r"linear-gradient\(rgba\(([\d,]+),\.93\),rgba\(\1,\.95\)\)", r"linear-gradient(rgba(\1,.74),rgba(\1,.8))", t)
        t = re.sub(r"linear-gradient\(color-mix\(in srgb,([^,]+) 84%,transparent\),color-mix\(in srgb,\1 90%,transparent\)\)", r"linear-gradient(color-mix(in srgb,\1 82%,transparent),color-mix(in srgb,\1 88%,transparent))", t)
    return t



def _lum(c):
    f = lambda v: (v / 255) / 12.92 if v / 255 <= .04045 else (((v / 255) + .055) / 1.055) ** 2.4
    return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2])


def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tex_alpha(path, over, text, need=5.4, lo=.3, hi=.9):
    """Smallest overlay opacity (lo..hi) that keeps `text` at >= need:1 contrast on the worst pixel of the texture,
    so the photo's own colour stays as visible as the contrast rule allows."""
    from PIL import Image
    im = Image.open(path).convert("RGB")
    im.thumbnail((96, 96))
    px = sorted(im.getdata(), key=_lum)
    sample = [px[int(len(px) * q)] for q in (.01, .5, .99)]
    lt = _lum(text)
    a = lo
    while a < hi:
        ok = True
        for c in sample:
            m = tuple(c[i] * (1 - a) + over[i] * a for i in range(3))
            Y = _lum(m)
            r = (max(Y, lt) + .05) / (min(Y, lt) + .05)
            if r < need:
                ok = False
        if ok:
            return a
        a += .02
    return hi


def pick_img(co, name, fallback):
    """Use an AI-generated hero (img/hero-<name>.jpg|jpeg|png|webp) when the client folder has one.
    Returns (path, tone): tone is None for a normal photo, else 'ink' (dark text on a light image),
    'white' (light text) or 'white-weak' (light text on a mid-tone image that needs little shading)."""
    for ext in ("jpg", "jpeg", "png", "webp"):
        f = ROOT / co["key"] / "img" / f"hero-{name}.{ext}"
        if f.exists():
            return f"img/hero-{name}.{ext}", _tone(f)
    return fallback, None


def _tone(f):
    from PIL import Image
    im = Image.open(f).convert("RGB")
    w, h = im.size
    c = im.crop((int(w * .30), int(h * .25), int(w * .72), int(h * .75))).resize((1, 1), Image.BILINEAR).getpixel((0, 0))
    lin = lambda v: ((v / 255) / 12.92) if v / 255 <= .04045 else (((v / 255) + .055) / 1.055) ** 2.4
    L = .2126 * lin(c[0]) + .7152 * lin(c[1]) + .0722 * lin(c[2])
    white, ink = 1.05 / (L + .05), (L + .05) / .055
    if ink > white:
        return "ink"
    return "white-weak" if white >= 4.5 else "white"


def jsonld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)


def business_schema(co):
    o = {"@context": "https://schema.org", "@type": co["schema_type"], "name": co["name"], "telephone": "+1" + co["tel"],
         "areaServed": [{"@type": "City", "name": a} for a in co["areas"]],
         "address": {"@type": "PostalAddress", "addressLocality": co["city"], "addressRegion": co["state"], "addressCountry": "US"}}
    if co.get("address"):
        o["address"]["streetAddress"] = co["address"]["street"]
        o["address"]["postalCode"] = co["address"]["zip"]
    if co.get("email"):
        o["email"] = co["email"]
    if co.get("social"):
        o["sameAs"] = [s[1] for s in co["social"]]
    return o


def nav(co, depth, cur):
    def a(url, label, key):
        c = ' aria-current="page"' if cur == key else ""
        return f'<a href="{U(depth, url)}"{c}>{label}</a>'
    dd = "".join(f'<li>{a(f"services/{s["slug"]}/", esc(s["name"]), s["slug"])}</li>' for s in co["services"])
    return f'''<header class="site"><div class="wrap nav">
  <a class="brand" href="{U(depth)}" aria-label="{esc(co["name"])} home">{logo_html(co, depth)}</a>
  <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu">☰</button>
  <ul class="menu" id="menu">
    <li>{a("", "Home", "home")}</li>
    <li>{a("about-us/", "About Us", "about")}</li>
    <li class="has-dd"><a href="#" aria-haspopup="true" aria-expanded="false">Services <i class="caret"></i></a><ul class="dd">{dd}</ul></li>
    <li>{a("projects/", "Projects", "projects")}</li>
    <li>{a("contact-us/", "Contact Us", "contact")}</li>
  </ul>
  <div class="nav-r"><a class="navphone tn" href="tel:{co["tel"]}"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>{esc(co["phone"])}</a>
  <a class="btn" href="{U(depth, "contact-us/")}">{esc(CTAS(co))}</a></div>
</div></header>'''


PH_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'


def mobile_cta(co, depth):
    v = LAY(co, "mob", "bar")
    if v == "fab":
        return f'<a class="mfab" href="tel:{co["tel"]}" aria-label="Call {esc(co["phone"])}">{PH_SVG}</a>'
    if v == "pill":
        return f'<a class="mpill" href="tel:{co["tel"]}">{PH_SVG}<span>Call {esc(co["phone"])}</span></a>'
    return (f'<div class="mbar"><a class="mb-call" href="tel:{co["tel"]}">{PH_SVG}<span>Call</span></a>'
            f'<a class="mb-cta" href="{U(depth, "contact-us/")}">{esc(CTAS(co))}</a></div>')


def footer(co, depth):
    sv = "".join(f'<li><a href="{U(depth, f"services/{s["slug"]}/")}">{esc(s["name"])}</a></li>' for s in co["services"])
    addr = ""
    if co.get("address"):
        a = co["address"]
        addr = f'<li>{esc(a["street"])}<br>{esc(co["city"])}, {co["state"]} {esc(a["zip"])}</li>'
    else:
        addr = f'<li>{esc(co["city"])}, {co["state"]}</li>'
    email = f'<li><a href="mailto:{esc(co["email"])}">{esc(co["email"])}</a></li>' if co.get("email") else ""
    soc = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(n)} ↗</a></li>' for n, u in co.get("social", []))
    hours = f'<li>{esc(co["hours"])}</li>' if co.get("hours") else ""
    return f'''<footer><div class="wrap">
  <div class="fgrid">
    <div><a class="flogo{" plate" if co.get("footer_plate") else ""}" href="{U(depth)}">{logo_html(dict(co, logo=co["footer_logo"]) if co.get("footer_logo") else co, depth)}</a><p>{esc(co["footer_blurb"])}</p></div>
    <div><h2>Services</h2><ul>{sv}</ul></div>
    <div><h2>Company</h2><ul><li><a href="{U(depth)}">Home</a></li><li><a href="{U(depth, "about-us/")}">About Us</a></li><li><a href="{U(depth, "projects/")}">Projects</a></li><li><a href="{U(depth, "contact-us/")}">Contact Us</a></li></ul></div>
    <div><h2>Contact</h2><ul>{addr}<li><a class="tn" href="tel:{co["tel"]}">{esc(co["phone"])}</a></li>{email}{hours}{soc}</ul></div>
  </div>
  <div class="fbot"><span>© {esc(co["name"])} · {esc(co["loc"])}</span><span class="credit">Made with <i class="heart" aria-label="love">♥</i> by <a href="https://seolvit.com/" target="_blank" rel="noopener">SEOLVIT</a></span></div>
</div></footer>
{mobile_cta(co, depth)}'''


def page(co, depth, cur, title, desc, hero, main, schema=()):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:locale" content="en_US">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{co["theme"]["fonts"]}" rel="stylesheet">
{('<link rel="icon" type="image/png" sizes="32x32" href="'+U(depth,"img/favicon-32.png")+'"><link rel="icon" type="image/png" sizes="512x512" href="'+U(depth,"img/favicon-512.png")+'"><link rel="apple-touch-icon" href="'+U(depth,"img/apple-touch-icon.png")+'">') if co.get("favicon") else ""}
<link rel="stylesheet" href="{U(depth, "assets/site.css")}">
<script>document.documentElement.classList.add('js')</script>
{jsonld(business_schema(co), *schema)}</head>
<body class="v-{co["key"]}">
<a class="skip" href="#main">Skip to content</a>
{nav(co, depth, cur)}
{hero}
<main id="main">
{main}
</main>
{footer(co, depth)}
<div class="lb" id="lb" role="dialog" aria-label="Enlarged photo"><img alt=""></div>
<script src="{U(depth, "assets/site.js")}" defer></script>
</body>
</html>
'''


HERO_VAR = {  # image-first hero compositions, spread so neighbouring sites never repeat the same layout
    "acevedos-masonry": "card", "jreyes-landscaping": "card", "quinonez-landscaping": "card", "aroldos-painting": "card", "cesars-hardwood-floors": "card", "solis-brothers-masonry": "card",
    "cesar-construction": "tri", "aguilera-construction": "tri", "oscars-landscaping": "tri", "mendez-construction": "tri", "ortiz-rodas-landscaping": "tri",
    "castros-construction": "diag", "chavez-construction": "diag", "marin-home-pro": "diag", "menjivars-painting": "diag",
    "cabral-carpentry": "grid", "villanueva-construction": "grid", "brothers-roofing-construction": "grid", "one-way-development": "tri", "tara-construction": "tri", "guerrero-home-renovation": "card", "castillo-handymen": "diag", "fredys-carpentry-painting": "card", "jhernandez-landscaping": "diag", "garcias-landscaping": "tri", "mas-landscaping": "tri", "ramirez-masonry": "grid", "ab-lemus-painting": "grid", "alejandro-painting": "grid",
}


def hero(co, depth, img, h1, lead="", eyebrow="", crumbs=None, small=False, ctas=True, gen=False, home=False):
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Breadcrumb">' + " <span aria-hidden='true'>›</span> ".join(
            f'<a href="{U(depth, u)}">{esc(l)}</a>' if u is not None else f"<span>{esc(l)}</span>" for l, u in crumbs) + "</nav>"
    ey = f'<span class="eyebrow rv">{esc(eyebrow)}</span><br>' if eyebrow and not crumbs else ""
    ld = f'<p class="lead rv d2">{esc(lead)}</p>' if lead else ""
    cta = (f'<div class="cta rv d3"><a class="btn" href="{U(depth, "contact-us/")}">{esc(CTA(co))}</a>'
           f'<a class="btn ghost tn" href="tel:{co["tel"]}">Call {esc(co["phone"])}</a></div>') if ctas else ""
    text = f'{cr}{ey}<h1 class="rv d1">{h1}</h1>{ld}{cta}'
    variant = HERO_VAR.get(co["key"], co.get("hero_variant", "bg")) if home else "bg"
    sl = co.get("hero_slides") if home else None
    if home and variant in ("card", "tri", "diag", "grid"):
        BAD = ("ai-interior.", "interior-a.", "walls-empty.", "interior-b.")
        pool = [x for x in (sl or []) if not any(b in x for b in BAD)]
        for x in [img] + [p["img"] for p in co["projects"] if not p.get("soft")]:
            if x and x not in pool and not any(b in x for b in BAD):
                pool.append(x)
        sl = pool[:4]
        img = sl[0]
        if variant in ("tri", "grid") and len(sl) < 4:
            sl = (sl * 4)[:4]
    if sl:
        n = len(sl)
        slides = "".join(f'<i style="background-image:url({U(depth, s)});animation-delay:{i * 7}s"></i>' for i, s in enumerate(sl))
        slides_style = f"--n:{n};--dur:{n * 7}s;"
    if variant in ("card", "tri", "diag", "grid"):
        ph = "".join(f'<i style="background-image:url({U(depth, x)})"></i>' for x in sl)
        al = esc(co.get("hero_alt") or co["name"])
        ph3 = "".join(f'<i style="background-image:url({U(depth, x)})"></i>' for x in sl[:3])
        if variant in ("tri", "grid"):
            variant = "kbx"
        n = len(sl)
        slides = "".join(f'<i style="background-image:url({U(depth, x)});animation-delay:{i * 7}s"></i>' for i, x in enumerate(sl))
        st = f"--n:{n};--dur:{n * 7}s;"
        return f'''<section class="hero hnew hn-{variant}" style="padding:0"><div class="hn-bg kb" role="img" aria-label="{al}" style="{st}background-image:url({U(depth, sl[0])})">{slides}</div>
  <div class="wrap"><div class="hn-txt">{text}</div></div></section>'''
    if variant == "half" and sl:
        return f'''<section class="hero hhalf" style="padding:0"><div class="hh-txt"><div class="hh-in">{text}</div></div>
  <div class="hh-img kb" role="img" aria-label="{esc(co["hero_alt"])}" style="{slides_style}">{slides}</div></section>'''
    if variant == "mosaic" and sl:
        cells = "".join(f'<div class="mc mc{i}" style="background-image:url({U(depth, x)});--d:{i * 3}s"></div>' for i, x in enumerate(sl[:3]))
        return f'''<section class="hero hsplit hv-mosaic" style="padding:0"><div class="wrap"><div class="txt">{text}</div>
  <div class="media rv d2"><div class="mosaic" role="img" aria-label="{esc(co["hero_alt"])}">{cells}</div></div></div></section>'''
    if variant in ("split", "angle", "arch"):
        st = co["home"]["strip"]
        return f'''<section class="hero hsplit hv-{variant}" style="padding:0"><div class="wrap"><div class="txt">{text}</div>
  <div class="media rv d2"><div class="mask{" kb" if sl else ""}" role="img" aria-label="{esc(co["hero_alt"])}" style="{slides_style if sl else ""}background-image:url({U(depth, img)})">{slides if sl else ""}</div>
  <div class="fcard f1"><strong>{esc(st[0][0])}</strong><span>{esc(st[0][1])}</span></div><div class="fcard f2"><strong>{esc(st[1][0])}</strong><span>{esc(st[1][1])}</span></div></div></div></section>'''
    if variant == "collage":
        ims = "".join(f'<img src="{U(depth, c[0])}" alt="{esc(c[1])}">' for c in co["collage"])
        return f'''<section class="hero hcollage" style="padding:0"><div class="wrap"><div class="txt">{text}</div>
  <div class="collage rv d2">{ims}<div class="sticker"><strong>{esc(co["home"]["strip"][0][0])}</strong><span>{esc(co["home"]["strip"][0][1])}</span></div></div></div></section>'''
    hstats = ""
    if home and variant == "center":
        hstats = '<div class="hstats"><div class="wrap">' + "".join(f"<div><strong>{esc(x[0])}</strong><span>{esc(x[1])}</span></div>" for x in co["home"]["strip"][:4]) + "</div></div>"
    cls = "hero" + (" sm" if small else "") + (f" gen gen-{gen}" if gen else "") + ("" if img else " noimg") + (" ishome" if home else "") + (" hcenter" if home and variant == "center" else "")
    bgi = f' style="background-image:url({U(depth, img)})"' if img else ""
    if sl:
        bgi = f' style="{slides_style}background-image:url({U(depth, img)})"'
    return f'''<section class="{cls}" style="padding:0"><div class="bg{" kb" if sl else ""}"{bgi} role="img" aria-label="">{slides if sl else ""}</div>
  <div class="wrap">{text}</div>{hstats}</section>'''


def gal_items(co, home):
    """Pick a photo count that fills the gallery grid (no orphan tile on the last row)."""
    ps, g = co["projects"], (LAY(co, "gal_home") if home and LAY(co, "gal_home") else LAY(co, "gal", "masonry"))
    if home:  # low-resolution photos stay on the Projects page only (small thumbnails there)
        ps = [p for p in ps if not p.get("soft")] or ps
    n, cls = len(ps), ""
    if g == "feature":
        n = max(4, n - n % 4)
        if home:
            n = 4
    elif g == "grid" and n < 3:
        cls = " c2"
    elif g == "grid":
        if home:
            n = min(n, 6) - min(n, 6) % 3 or 3
        elif n % 3:
            if n % 4 == 0:
                cls = " c4"
            else:
                n -= n % 3
    elif home:
        n = min(n, 8 if g == "strip" else 6)
    return ps[:n], cls


def marquee(co):
    v = LAY(co, "marq", "ticker")
    names = [s["name"] for s in co["services"]]
    if v == "none":
        return ""
    if v == "index":
        items = "".join(f'<li><b>{i + 1:02d}</b><span>{esc(n)}</span></li>' for i, n in enumerate(names))
        return f'<div class="mq mq-index" aria-hidden="true"><ul>{items}</ul></div>'
    if v == "split":
        r1 = "".join(f"<span>{esc(n)}</span><i></i>" for n in names)
        r2 = "".join(f"<span>{esc(n)}</span><i></i>" for n in names[::-1])
        return f'<div class="mq mq-split" aria-hidden="true"><div class="r1"><div>{r1 * 4}</div></div><div class="r2"><div>{r2 * 4}</div></div></div>'
    if v == "pills":
        items = "".join(f"<span>{esc(n)}</span>" for n in names)
        return f'<div class="mq mq-pills" aria-hidden="true"><div>{items * 4}</div></div>'
    if v == "outline":
        items = "".join(f"<span>{esc(n)}</span><em>/</em>" for n in names)
        return f'<div class="mq mq-outline" aria-hidden="true"><div>{items * 4}</div></div>'
    items = "".join(f"<span>{esc(s['name'])}</span><span aria-hidden='true'>✦</span>" for s in co["services"])
    return f'<div class="marq" aria-hidden="true"><div>{items * 4}</div></div>'


def cta_band(co, depth, heading=None):
    heading = heading or f"Ready to start your project in {co.get('place', co['city'])}?"
    v = LAY(co, "cta", "box")
    if v == "bleed":
        return f'''<section class="cta-bleed"><div class="cb-panel"><div class="cb-in rv"><span class="eyebrow">{esc(CTAS(co))}</span><h2>{esc(heading)}</h2><p>Tell us what you have in mind and we’ll get back to you as soon as possible.</p></div></div>
  <div class="cb-act rv d1"><a class="btn" href="{U(depth, "contact-us/")}">{esc(CTA(co))} <span aria-hidden="true">→</span></a><a class="btn ghost cb-tel" href="tel:{co["tel"]}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>{esc(co["phone"])}</a></div></section>'''
    st = ""  # CTA photos are set in assets/site.css (custom-property urls resolve against the stylesheet, not the page)
    return f'''<section class="cta-{v}"{st}><div class="wrap"><div class="band rv">
  <div><span class="eyebrow">{esc(CTAS(co))}</span><h2>{esc(heading)}</h2><p>Tell us what you have in mind and we’ll get back to you as soon as possible.</p></div>
  <div><a class="ph tn" href="tel:{co["tel"]}">{esc(co["phone"])}</a><div class="cta" style="margin-top:1rem"><a class="btn" href="{U(depth, "contact-us/")}">{esc(CTA(co))}</a></div></div>
</div></div></section>'''


def pick_bg(want, *avoid):
    """Section class `want`, or the first alternative that differs from every neighbour in `avoid`."""
    if want not in avoid:
        return want
    for v in ("alt", "tint", ""):
        if v not in avoid:
            return v
    return want


def cls(v):
    return f' class="{v}"' if v else ""


def areas_bg(co, prev="", final=False):
    want = co.get("lay", {}).get("bg", {}).get("ar", "") or "alt"
    avoid = [prev] + (["dark"] if final else [])  # the last block before the footer must not be dark
    return cls(pick_bg(want, *avoid))


def faq_cls(co):
    return faq_bg(co).replace(' class="', "").replace('"', "")


def faq_bg(co):
    """FAQ must differ from the process block above it and the service-area block below it."""
    proc = process_bg(co, "alt")
    area = co.get("lay", {}).get("bg", {}).get("ar", "") or "alt"
    for v in ("", "tint", "alt"):
        if v not in (proc, area, "dark"):
            return cls(v)
    return ""


def areas_block(co, intro=None, prev="", final=False):
    chips = "".join(f"<span>{esc(a)}</span>" for a in co["areas"])
    intro = intro or f"We work in {co['loc']} and nearby communities."
    return f'''<section{areas_bg(co, prev, final)}><div class="wrap">
  <div class="head rv"><span class="eyebrow">Service area</span><h2>Serving {esc(co["region"])}</h2><p>{esc(intro)}</p></div>
  <div class="chips rv">{chips}</div>
</div></section>'''


def process_bg(co, prev=""):
    return pick_bg(co.get("lay", {}).get("bg", {}).get("pr", ""), prev)


def process_block(co, prev=""):
    st = "".join(f'<div class="step rv d{i % 4}"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, (t, d) in enumerate(co["process"]))
    return f'''<section{cls(process_bg(co, prev))}><div class="wrap"><div class="head rv"><span class="eyebrow">How it works</span><h2>A simple, transparent process</h2></div><div class="steps s-{LAY(co, "proc", "steps")}">{st}</div></div></section>'''


def svc_img(depth, s):
    if not s.get("img"):
        return '<div class="im noimg" role="img" aria-label="Project photo coming soon"><span>Project photo coming soon</span></div>'
    return f'<div class="im"><img src="{U(depth, s["img"])}" alt="{esc(s["alt"])}" loading="lazy"></div>'


def svc_frame_img(d, s):
    if not s.get("img"):
        return f'<div class="ph-img" role="img" aria-label="Project photo coming soon"><b>{esc(s["name"])}</b><span>Project photo coming soon</span></div>'
    return f'<img src="{U(d, s["img"])}" alt="{esc(s["alt"])}" loading="lazy">'


def service_cards(co, depth):
    out = ""
    for i, s in enumerate(co["services"]):
        out += f'''<a class="card rv d{i % 3}" href="{U(depth, f"services/{s['slug']}/")}">{svc_img(depth, s)}<div class="b"><h3>{esc(s["name"])}</h3><p>{esc(s["summary"])}</p><span class="more">Learn more</span></div></a>'''
    return out


# ───────────────────────── pages ─────────────────────────
def build_home(co):
    d, h = 0, co["home"]
    strip = "".join(f'<div><strong>{esc(x[0])}</strong><span>{esc(x[1])}</span></div>' for x in h["strip"])
    pj_cls = co.get("lay", {}).get("bg", {}).get("pj", "")
    hp, hcls = gal_items(co, True)
    proj = "".join(f'<figure class="rv d{i % 3}"><img src="{U(d, p["img"])}" alt="{esc(p["alt"])}" loading="lazy"><figcaption>{esc(p["cap"])}</figcaption></figure>' for i, p in enumerate(hp))
    checks = "".join(f"<li>{esc(c)}</li>" for c in co["about"]["checks"])
    stats = "".join(f'<div class="rv d{i}"><strong data-n="{n}" data-s="{s}" {"data-plain=1" if plain else ""}>{n}{s}</strong><span>{esc(l)}</span></div>' for i, (n, s, l, plain) in enumerate(co["stats"]))
    why = "".join(f"<li>{esc(w)}</li>" for w in h["why"])
    main = f'''
<div class="strip st-{LAY(co, "strip", "bar")}"><div class="wrap">{strip}</div></div>
<section{BG(co, "sv")}><div class="wrap">
  <div class="head rv"><span class="eyebrow">Our services</span><h2>{esc(h["services_h2"])}</h2><p>{esc(h["services_p"])}</p></div>
  <div class="grid g-{LAY(co, "svc", "cards")}" data-n="{len(co["services"])}">{service_cards(co, d)}</div>
</div></section>
<section{cls(pick_bg(co.get("lay", {}).get("bg", {}).get("ab", "") or "alt", co.get("lay", {}).get("bg", {}).get("sv", "")))}><div class="wrap split{" rev" if LAY(co, "about_rev") else ""}">
  <div class="frame rv"><img src="{U(d, co["about"]["img"])}" alt="{esc(co["about"]["alt"])}" loading="lazy"><div class="tag">{esc(co["about"]["tag"])}</div></div>
  <div class="rv d1"><span class="eyebrow">About us</span><h2>{esc(h["about_h2"])}</h2><p class="prose" style="color:var(--mute);margin-top:1rem">{esc(h["about_p"])}</p>
    <ul class="checks">{checks}</ul><a class="btn" href="{U(d, "about-us/")}">More about {esc(co["short"])}</a></div>
</div></section>
<section class="{(BG(co, "st") or ' class="dark"').split('"')[1]} st-{LAY(co, "stats", "dark")}"><div class="wrap"><div class="head rv"><span class="eyebrow">Why choose us</span><h2>{esc(h["why_h2"])}</h2></div><div class="stats">{stats}</div></div></section>
<section{BG(co, "pj")}><div class="wrap">
  <div class="head rv"><span class="eyebrow">Recent projects</span><h2>Work we’re proud of in {esc(co.get("place", co["city"]))} and beyond</h2></div>
  <div class="gal g-{LAY(co, "gal_home") or LAY(co, "gal", "masonry")}{hcls}">{proj}</div>
  <p class="more-row"><a class="btn dark" href="{U(d, "projects/")}">See all projects</a></p>
</div></section>
{process_block(co, pj_cls)}
{areas_block(co, prev=process_bg(co, pj_cls))}
{cta_band(co, d)}'''
    return page(co, d, "home", f'{co["trade"]} in {co["loc"]} | {co["short"]}', h["meta"],
                hero(co, d, co["hero_img"], h["h1"], h["lead"], h["eyebrow"], home=True) + marquee(co), main, ())


def build_about(co):
    d, a = 1, co["about"]
    paras = "".join(f"<p>{esc(p)}</p>" for p in a["paras"])
    checks = "".join(f"<li>{esc(c)}</li>" for c in a["checks"])
    vals = "".join(f"<div><b>{esc(t)}</b>{esc(x)}</div>" for t, x in a["values"])
    stats = "".join(f'<div class="rv d{i}"><strong data-n="{n}" data-s="{s}" {"data-plain=1" if plain else ""}>{n}{s}</strong><span>{esc(l)}</span></div>' for i, (n, s, l, plain) in enumerate(co["stats"]))
    # accent/light stat bands paint their own colour, so only a "dark" band can clash with the next block
    st_cls = (co.get("lay", {}).get("bg", {}).get("st", "") or "dark") if LAY(co, "stats", "dark") == "dark" else "-"
    alink = f'<p class="alink"><a class="btn" href="{esc(a["link"][1])}" target="_blank" rel="noopener">{esc(a["link"][0])} ↗</a></p>' if a.get("link") else ""
    mascot = f'<img class="mascot" src="{U(d, a["mascot"])}" alt="{esc(co["short"])} mascot giving a thumbs up" loading="lazy">' if a.get("mascot") else ""
    main = f'''
<section><div class="wrap split">
  <div class="frame rv{" has-mascot" if mascot else ""}"><img src="{U(d, a["img"])}" alt="{esc(a["alt"])}" loading="lazy"><div class="tag">{esc(a["tag"])}</div>{mascot}</div>
  <div class="rv d1 prose"><span class="eyebrow">Our story</span><h2>{esc(a["h2"])}</h2>{paras}<ul class="checks">{checks}</ul>{alink}</div>
</div></section>
<section class="alt"><div class="wrap"><div class="head rv"><span class="eyebrow">What we stand for</span><h2>How we work with {esc(co.get("place", co["city"]))} homeowners</h2></div><div class="vals" style="margin-top:0">{vals}</div></div></section>
<section class="{(BG(co, "st") or ' class="dark"').split('"')[1]} st-{LAY(co, "stats", "dark")}"><div class="wrap"><div class="head rv"><span class="eyebrow">At a glance</span><h2>{esc(co["short"])} in numbers</h2></div><div class="stats">{stats}</div></div></section>
{process_block(co, st_cls)}
{areas_block(co, prev=process_bg(co, st_cls))}
{cta_band(co, d)}'''
    h1 = f'About {esc(co["short"])} in <em>{esc(co["loc"])}</em>'
    return page(co, d, "about", f'About Us | {co["short"]} – {co["trade"]} in {co["loc"]}', a["meta"],
                hero(co, d, pick_img(co, "about", a["hero"])[0], h1, a["lead"], crumbs=[("Home", ""), ("About Us", None)], small=True, ctas=False, gen=pick_img(co, "about", a["hero"])[1]), main)


def build_projects(co):
    d = 1
    cats = {s["slug"]: s["name"] for s in co["services"]}
    used = []
    for p in gal_items(co, False)[0]:
        if p["cat"] not in used:
            used.append(p["cat"])
    flt = '<button class="on" data-f="all">All projects</button>' + "".join(f'<button data-f="{c}">{esc(cats[c])}</button>' for c in used)
    pp, pcls = gal_items(co, False)
    figs = "".join(f'<figure class="rv" data-c="{p["cat"]}"><img src="{U(d, p["img"])}" alt="{esc(p["alt"])}" loading="lazy"><figcaption>{esc(p["cap"])}</figcaption></figure>' for p in pp)
    main = f'''
<section><div class="wrap">
  <div class="head rv"><span class="eyebrow">Photo gallery</span><h2>Recent {esc(co["trade"].lower())} work around {esc(co.get("place", co["city"]))}</h2><p>{esc(co["projects_intro"])}</p></div>
  <div class="filters" role="group" aria-label="Filter projects">{flt}</div>
  <div class="gal g-{LAY(co, "gal", "masonry")}{pcls}"{' data-more="24"' if len(pp) > 30 else ''}>{figs}</div>
  {'<p class="more-row gal-more"><button type="button" class="btn dark" id="galMore">Show more projects</button></p>' if len(pp) > 30 else ''}
</div></section>
<section class="alt"><div class="wrap"><div class="head rv"><span class="eyebrow">Our services</span><h2>Need something similar?</h2></div>
  <div class="chips rv">{"".join(f'<a href="{U(d, f"services/{s["slug"]}/")}">{esc(s["name"])}</a>' for s in co["services"])}</div></div></section>
{cta_band(co, d)}'''
    h1 = f'Our Projects in <em>{esc(co["loc"])}</em>'
    return page(co, d, "projects", f'Projects & Photo Gallery | {co["short"]} – {co["loc"]}', co["projects_meta"],
                hero(co, d, pick_img(co, "projects", co["projects_hero"])[0], h1, f'A look at recent work by {co["short"]}.', crumbs=[("Home", ""), ("Projects", None)], small=True, ctas=False, gen=pick_img(co, "projects", co["projects_hero"])[1]), main)


def build_contact(co):
    d = 1
    nap = ""
    if co.get("address"):
        a = co["address"]
        q = f'{a["street"]}, {co["city"]}, {co["state"]} {a["zip"]}'.replace(" ", "+")
        nap += f'<p><b>Address</b><br>{esc(a["street"])}, {esc(co["city"])}, {co["state"]} {esc(a["zip"])}<br><a class="more" style="margin-top:.3rem" href="https://www.google.com/maps/search/?api=1&query={q}" rel="noopener" target="_blank">Get directions</a></p>'
    else:
        nap += f'<p><b>Location</b><br>{esc(co["city"])}, {co["state"]}</p>'
    if co.get("email"):
        nap += f'<p><b>Email</b><br><a href="mailto:{esc(co["email"])}">{esc(co["email"])}</a></p>'
    if co.get("hours"):
        nap += f'<p><b>Hours</b><br>{esc(co["hours"])}</p>'
    if co.get("languages"):
        nap += f'<p><b>Languages</b><br>{esc(co["languages"])}</p>'
    for n, u in co.get("social", []):
        nap += f'<p><b>{esc(n)}</b><br><a class="more" style="margin-top:.2rem" href="{esc(u)}" rel="noopener" target="_blank">Follow us</a></p>'
    opts = "".join(f"<option>{esc(s['name'])}</option>" for s in co["services"]) + "<option>Other</option>"
    main = f'''
<section><div class="wrap"><div class="cbox rv">
  <div><span class="eyebrow">Get in touch</span><h2>Tell us about your project.</h2><p style="color:var(--mute);margin-top:1rem">Call us or send a message and we’ll get back to you as soon as possible.{" Estimates are free." if FREE(co) else ""}</p>
    <a class="ph tn" href="tel:{co["tel"]}">{esc(co["phone"])}</a><div class="nap">{nap}</div></div>
  <form data-preview>
    <label>Name<input name="name" autocomplete="name" required></label>
    <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
    <label>Email<input name="email" type="email" autocomplete="email"></label>
    <label>Service needed<select name="service">{opts}</select></label>
    <label>Project address or town<input name="town" placeholder="{esc(co.get("place", co["city"]))}, {co["state"]}"></label>
    <label>Describe your project<textarea name="msg" rows="4"></textarea></label>
    <button class="btn" type="submit">{esc(CTA(co))}</button>
    <p class="formnote">Design preview: this form is not connected yet.</p>
  </form>
</div></div></section>
{areas_block(co, f"Based in {co['loc']}. Not sure we cover your town? Call us and ask.", final=True)}'''
    h1 = f'Contact {esc(co["short"])} in <em>{esc(co["loc"])}</em>'
    return page(co, d, "contact", f'Contact Us | {CTAS(co)} in {co["loc"]} – {co["short"]}',
                f'Contact {co["name"]} in {co["loc"]} for {"a free estimate" if FREE(co) else "a quote"}. Call {co["phone"]} or send us your project details.',
                hero(co, d, pick_img(co, "contact", co["contact_hero"])[0], h1, ("Free estimates. " if FREE(co) else "") + "Call or send us a message.", crumbs=[("Home", ""), ("Contact Us", None)], small=True, ctas=False, gen=pick_img(co, "contact", co["contact_hero"])[1]), main)


def build_service(co, s):
    d = 2
    paras = "".join(f"<p>{esc(p)}</p>" for p in s["paras"])
    inc = "".join(f"<li>{esc(i)}</li>" for i in s["includes"])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in s["faqs"])
    rel = "".join(f'<a href="{U(d, f"services/{x["slug"]}/")}">{esc(x["name"])}</a>' for x in co["services"] if x["slug"] != s["slug"])
    main = f'''
<section><div class="wrap split">
  <div class="rv prose"><span class="eyebrow">{esc(s["name"])} · {esc(co["loc"])}</span><h2>{esc(s["h2"])}</h2>{paras}<p style="margin-top:1.6rem"><a class="btn" href="{U(d, "contact-us/")}">{esc(CTA(co))}</a></p></div>
  <div class="frame rv d1{"" if s.get("img") else " noimg"}">{svc_frame_img(d, s)}<div class="tag">{esc(s["name"])} in {esc(co.get("place", co["city"]))}</div></div>
</div></section>
<section class="alt"><div class="wrap split rev">
  <div class="rv"><span class="eyebrow">What’s included</span><h2>{esc(s["name"])}: what we do</h2><ul class="checks">{inc}</ul></div>
  <div class="rv d1 prose"><h3 style="margin-top:0">Why {esc(co.get("place", co["city"]))} homeowners call {esc(co["short"])}</h3><p>{esc(s["why"])}</p></div>
</div></section>
{process_block(co, "alt")}
<section{faq_bg(co)}><div class="wrap"><div class="head rv"><span class="eyebrow">FAQ</span><h2>{esc(s["name"])} questions in {esc(co.get("place", co["city"]))}, answered</h2></div><div class="faq rv">{faq}</div></div></section>
{areas_block(co, f"We provide {s['name'].lower()} in {co['loc']} and nearby towns.", prev=faq_cls(co).strip())}
<section><div class="wrap"><div class="head rv"><span class="eyebrow">More services</span><h2>Other services we offer</h2></div><div class="related">{rel}</div></div></section>
{cta_band(co, d, f"Need {s['name'].lower()} in {co.get('place', co['city'])}? Let’s talk.")}'''
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": f'{s["name"]} in {co["loc"]}', "serviceType": s["name"],
         "description": s["meta"], "provider": {"@type": co["schema_type"], "name": co["name"], "telephone": "+1" + co["tel"]},
         "areaServed": [{"@type": "City", "name": a} for a in co["areas"]]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]},
    ]
    h1 = f'{esc(s["name"])} in <em>{esc(co["loc"])}</em>'
    return page(co, d, s["slug"], f'{s["kw"]} in {co["loc"]} | {co["short"]}', s["meta"],
                hero(co, d, s.get("hero") or s["img"], h1, s["lead"], crumbs=[("Home", ""), (s["name"], None)], small=True), main, schema)


def _nodash(t):
    """Copy rule: no em/en dashes in page text (commas, periods or 'to' instead)."""
    import re
    t = re.sub(r"(?<=\d)\s*\u2013\s*(?=\d)", " to ", t)
    t = re.sub(r"\s*[\u2014\u2013]\s*", ", ", t)
    return t



_CUR = {"co": None}


def rhythm(html):
    """Pending sites: no two neighbouring sections share a background family, and every page gets one bold brand-color section."""
    import re
    rx = re.compile(r'<section(?P<a>[^>]*)>')
    ms = list(rx.finditer(html))
    info = []
    for m in ms:
        a = m.group("a")
        c = re.search(r'class="([^"]*)"', a)
        cl = (c.group(1) if c else "").split()
        if any(x.startswith(("hero", "cta")) for x in cl) or "bold" in cl:
            fam = "X"
        elif "dark" in cl:
            fam = "D"
        elif "alt" in cl:
            fam = "A"
        else:
            fam = "L"
        info.append(dict(m=m, cl=cl, fam=fam, chg=fam in ("A", "L")))
    if not info:
        return html
    ends = [mm.start() for mm in ms[1:]] + [html.find("<footer")]
    for i, d in enumerate(info):
        d["body"] = html[d["m"].end():ends[i] if ends[i] > 0 else len(html)]
    if not any(d["fam"] == "X" and "bold" in d["cl"] for d in info):
        best, score = None, 0
        for i, d in enumerate(info):
            if not d["chg"] or "<form" in d["body"] or "<details" in d["body"] or i == 0:
                continue
            if any(0 <= j < len(info) and info[j]["fam"] == "D" for j in (i - 1, i + 1)):
                continue
            s = 1 + 3 * ('class="steps' in d["body"]) + 3 * ('class="vals' in d["body"]) + 2 * ('class="related' in d["body"]) + 2 * ('class="chips' in d["body"])
            if s > score:
                best, score = i, s
        if best is not None:
            info[best]["fam"], info[best]["new"] = "B", "bold"
    for i, d in enumerate(info):
        if not d["chg"] or d["fam"] == "B":
            continue
        prev = info[i - 1]["fam"] if i else None
        nxt = info[i + 1]["fam"] if i + 1 < len(info) else None
        want = d["fam"]
        if want == prev or want == nxt:
            for c in (("A", "L") if want == "L" else ("L", "A")):
                if c != prev and c != nxt:
                    want = c
                    break
        d["fam"] = want
        d["new"] = "alt" if want == "A" else "tint"
    out, last = [], 0
    for d in info:
        if "new" not in d:
            continue
        a = d["m"].group("a")
        keep = [x for x in d["cl"] if x not in ("alt", "tint", "bold")]
        cls = " ".join(keep + [d["new"]])
        if 'class="' in a:
            a2 = re.sub(r'class="[^"]*"', f'class="{cls}"', a, count=1)
        else:
            a2 = f' class="{cls}"' + a
        out.append(html[last:d["m"].start()] + f"<section{a2}>")
        last = d["m"].end()
    out.append(html[last:])
    return "".join(out)


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if str(path).endswith((".html", ".css")):
        content = _nodash(content)
    if _CUR["co"] and str(path).endswith(".html"):
        content = rhythm(content)
    path.write_text(content, encoding="utf-8")


# Footer logos that lose contrast on the dark footer (dark/colored art): show the real logo on a white plate instead of the recolored copy.
FOOT_PLATE_FORCE = {"ab-lemus-painting", "brothers-roofing-construction", "castillo-handymen", "fredys-carpentry-painting", "garcias-landscaping",
                    "mejias-construction", "moises-ramirez-landscaping", "mas-landscaping", "one-way-development", "villanueva-construction", "golden-builder-construction", "tara-construction", "madrid-services"}


# One typeface pair per site, chosen from the logo's character (friendly, slab, elegant serif, condensed, geometric...)
def _gf(*fams):
    return "https://fonts.googleapis.com/css2?" + "&".join("family=" + f for f in fams) + "&display=swap"


HERO_VAR.update({  # lote6: spread hero compositions so no two neighbouring sites share one
    "garcias-landscaping": "card", "jhernandez-landscaping": "card", "zeyco-construction": "card",
    "guerrero-home-renovation": "tri", "one-way-development": "tri", "sms-enterprises": "tri",
    "castillo-handymen": "diag", "better-grounds-management": "diag", "mas-landscaping": "diag",
    "villanueva-construction": "grid", "brothers-roofing-construction": "grid", "all-time-service": "grid",
    "tara-construction": "bg", "fredys-carpentry-painting": "bg", "madrid-services": "bg"})
SVC_VAR = {  # lote6: services-section layout per site
    "villanueva-construction": "zigzag", "guerrero-home-renovation": "cards", "garcias-landscaping": "bento",
    "castillo-handymen": "rows", "fredys-carpentry-painting": "slider", "jhernandez-landscaping": "tiles",
    "better-grounds-management": "cards", "brothers-roofing-construction": "zigzag", "one-way-development": "bento",
    "tara-construction": "rows", "mas-landscaping": "slider", "zeyco-construction": "cards",
    "sms-enterprises": "zigzag", "all-time-service": "tiles", "madrid-services": "rows"}
FONT_OVERRIDE = {
    "castillo-handymen": (_gf("Alegreya:wght@700;800;900", "Alegreya+Sans:wght@400;500;700"), "Alegreya", "Alegreya Sans"),
    "fredys-carpentry-painting": (_gf("Lora:wght@600;700", "Mulish:wght@400;600;700"), "Lora", "Mulish"),
    "garcias-landscaping": (_gf("Zilla+Slab:wght@600;700", "Lato:wght@400;700"), "Zilla Slab", "Lato"),
    "guerrero-home-renovation": (_gf("Lexend:wght@600;700;800", "Source+Sans+3:wght@400;600"), "Lexend", "Source Sans 3"),
    "jhernandez-landscaping": (_gf("Rubik:wght@600;700;800", "Karla:wght@400;600"), "Rubik", "Karla"),
    "better-grounds-management": (_gf("Baloo+2:wght@600;700;800", "Nunito:wght@400;600;700"), "Baloo 2", "Nunito"),
    "brothers-roofing-construction": (_gf("Chivo:wght@700;800;900", "Open+Sans:wght@400;600"), "Chivo", "Open Sans"),
    "mas-landscaping": (_gf("Exo+2:wght@700;800", "Roboto:wght@400;500;700"), "Exo 2", "Roboto"),
    "one-way-development": (_gf("Saira+Condensed:wght@600;700;800", "Mulish:wght@400;600;700"), "Saira Condensed", "Mulish"),
    "tara-construction": (_gf("Spectral:wght@600;700;800", "Lato:wght@400;700"), "Spectral", "Lato"),
    "villanueva-construction": (_gf("Crimson+Pro:wght@600;700;800", "Source+Sans+3:wght@400;600"), "Crimson Pro", "Source Sans 3"),
    "zeyco-construction": (_gf("Arvo:wght@400;700", "Open+Sans:wght@400;600"), "Arvo", "Open Sans"),
    "sms-enterprises": (_gf("Albert+Sans:wght@600;700;800", "IBM+Plex+Sans:wght@400;500;600"), "Albert Sans", "IBM Plex Sans"),
    "all-time-service": (_gf("Raleway:wght@600;700;800", "Lato:wght@400;700"), "Raleway", "Lato"),
    "ab-lemus-painting": (_gf("Kanit:wght@600;700;800", "Roboto:wght@400;500;700"), "Kanit", "Roboto"),
    "madrid-services": (_gf("Source+Serif+4:wght@600;700;800", "Source+Sans+3:wght@400;600"), "Source Serif 4", "Source Sans 3"),
}


def build_company(co):
    if co["key"] in SVC_VAR:
        co.setdefault("lay", {})["svc"] = SVC_VAR[co["key"]]
    if co["key"] in FONT_OVERRIDE:
        f, h, s = FONT_OVERRIDE[co["key"]]
        co["theme"]["fonts"] = f
        co["theme"]["vars"]["head"] = f"'{h}',system-ui,sans-serif"
        co["theme"]["vars"]["sans"] = f"'{s}',system-ui,sans-serif"
    if co["key"] in FOOT_PLATE_FORCE:
        co["footer_plate"] = True
    _CUR["co"] = co if co.get("lay", {}).get("cta_photo") else None
    if _CUR["co"]:
        co["footer_logo"] = None if (co.get("footer_plate") or co.get("footer_orig_logo")) else footer_logo(co)
    out = ROOT / co["key"]
    old = out / "index.html"
    for s in co["services"]:  # optional hero-svc-<slug>.webp = service page hero; card falls back to it
        if (out / "img" / f"hero-svc-{s['slug']}.webp").exists():
            s["hero"] = f"img/hero-svc-{s['slug']}.webp"
            s["img"] = s.get("img") or s["hero"]
    write(out / "index.html", build_home(co))
    write(out / "about-us" / "index.html", build_about(co))
    write(out / "projects" / "index.html", build_projects(co))
    write(out / "contact-us" / "index.html", build_contact(co))
    for s in co["services"]:
        write(out / "services" / s["slug"] / "index.html", build_service(co, s))
    lay = co.get("lay", {})
    extra = "".join(f":root{{--{n}:url(../{lay[k]})}}\n" for k, n in (("cta_img", "cta-img"), ("cta_photo", "cta-photo"), ("cta_img_m", "cta-img-m"), ("footer_img", "footer-img")) if lay.get(k))
    texcss = ""
    if lay.get("cta_photo"):  # pending sites: make the three texture photos visible as section backgrounds
        cp, ft = lay.get("cta_photo"), lay.get("footer_img")
        alln = [f"img/{f.name}" for f in sorted((out / "img").glob("tex-*.webp"))]
        def _sat(t):  # mean saturation: the light "alt" bands get the calmest (greyest) texture so no pink/odd tint shows through
            from PIL import Image as _I
            return sum(_I.open(out / t).convert("RGB").resize((24, 24)).convert("HSV").getchannel(1).getdata())
        alt_t = next(iter(sorted((t for t in alln if t not in (cp, ft)), key=_sat)), ft)  # never the CTA band's or footer's texture
        dark_t = next((t for t in alln if t not in (cp, ft, alt_t)), lay.get("cta_img") or alt_t)
        bold_t = next((t for t in alln if t not in (cp, ft, alt_t, dark_t)), dark_t)
        tx = [dark_t, ft, alt_t]
        sc = f".v-{co['key']}"
        fb = lay.get("footer_bg", "var(--dark)")
        fo = (91, 95) if lay.get("footer_bg") else (74, 88)
        v = co["theme"]["vars"]
        acc, dk, sf, ink = _hex(v["accent"]), _hex(v["dark"]), _hex(v["soft"]), _hex(v["mute"])
        on = _hex(v["on-accent"])
        if _lum(on) > .4:   # light text on the brand colour: dark tint of it over the texture
            bt = tuple(int(c * .42) for c in acc)
            bt_css = "color-mix(in srgb,var(--accent) 42%,#000)"
        else:               # dark text on a bright brand colour: light tint of it
            bt = tuple(int(c * .35 + 255 * .65) for c in acc)
            bt_css = "color-mix(in srgb,var(--accent) 35%,#fff)"
        if lay.get("bold_c"):  # explicit neutral tint for the bold band (instead of a dark tint of the accent)
            bt, bt_css = _hex(lay["bold_c"]), lay["bold_c"]
        a_b = tex_alpha(out / bold_t, bt, on)
        a_d = tex_alpha(out / tx[0], dk, (255, 255, 255))
        a_a = tex_alpha(out / tx[2], sf, ink, need=5.4, lo=.45, hi=.95)
        texcss = (f"{sc}{{--tex-a:url(../{tx[0]});--tex-b:url(../{tx[1]});--tex-c:url(../{tx[2]});--tex-d:url(../{bold_t})}}\n"
                  f"{sc} section.dark{{background:linear-gradient(color-mix(in srgb,var(--dark) {a_d*100:.0f}%,transparent),color-mix(in srgb,var(--dark) {min(a_d+.06,.95)*100:.0f}%,transparent)),var(--tex-a) center/cover,var(--dark)}}\n"
                  f"{sc} section.alt{{background:var(--soft)}}\n"
                  f"{sc} section.bold{{background:{bt_css}}}\n"
                  f"{sc} section.alt .eyebrow{{color:color-mix(in srgb,var(--accent-ink) 72%,#000)}}\n"
                  f"{sc} footer{{background:{fb}}}\n"
                  f"{sc} .flogo{{background:none;padding:0;border-radius:0;box-shadow:none}}{sc} .flogo img{{height:auto;max-height:84px;max-width:250px;object-fit:contain}}\n"
                  f"{sc} .flogo .wm b,{sc} .flogo .wm i{{color:#fff!important}}\n")
    write(out / "assets" / "site.css", theme_css(co["theme"]) + extra + (HERE / "site.css").read_text(encoding="utf-8") + company_css(co) + texcss + (HERE / "guard.css").read_text(encoding="utf-8"))
    shutil.copyfile(HERE / "site.js", out / "assets" / "site.js")
    _CUR["co"] = None
    print(f'{co["key"]}: {5 + len(co["services"]) - 1} pages')


def build_index(cos, pre="", dest="index.html", title="Website Proposals", sub=None, with_deliv=True):
    ready = ""
    for c in cos:
        ready += f'''  <article class="c"><a class="im" href="{pre}{c["key"]}/" style="background-image:url({pre}index-img/{c["key"]}.jpg?v=1221a)" aria-label="Open the new {esc(c["short"])} proposal"></a><div class="b"><h2>{esc(c["name"])}</h2><span>{esc(c["loc"])}</span><span class="tag">Listo</span>
    <div class="ba"><a class="before" href="{esc(c["old_url"])}" target="_blank" rel="noopener"><small>Antes</small>Web anterior ↗</a><a class="after" href="{pre}{c["key"]}/"><small>Después</small>Nueva web →</a></div></div></article>\n'''
    DELIV = [
        ("GS Garcia Custom Build", "GSCustomBuild", "Cape Cod, Martha's Vineyard & RI", "https://gscustombuild.com/"),
        ("Guzman Fine Carpentry", "GuzmanFineCarpentry", "Swampscott & North Shore, MA", "https://www.guzmanfinecarpentry.com/"),
        ("Flores Farm Tree Service", "FloresFarmTreeServices", "Pittsfield & Berkshire County, MA", "https://www.floresfarmtreeservices.com/"),
        ("Armando & Sons Landscaping", "ArmandoAndSonsLandscaping", "Hudson & Marlborough, MA", "https://www.armandoandsonslandscaping.com/"),
        ("Cisneros Construction Inc.", "CisnerosConstruction", "South Boston, Brookline & Weston, MA", "https://www.cisnerosconstruction.com/"),
        ("De La Rosa Deck, Siding & Fence", "DelarosaDeckSidingFence", "Salem & North Shore, MA", "https://delarosadecksidingfence.com/"),
        ("D Martinez Landscaping", "DMartinezLandscaping", "Billerica & Merrimack Valley, MA", "https://dmartinezlandscaping.com/"),
        ("Brayan\u2019s Finish", "Brayanfinish", "Brockton, MA", ""),
    ]
    pending = ""
    for nm, repo, loc, old in (DELIV if with_deliv else []):
        live = f"https://techteamseolvit-cell.github.io/{repo}/"
        before = f'<a class="before" href="{old}" target="_blank" rel="noopener"><small>Antes</small>Web anterior \u2197</a>' if old else '<a class="before" href="https://github.com/techteamseolvit-cell/' + repo + '" target="_blank" rel="noopener"><small>C\u00f3digo</small>Repositorio \u2197</a>'
        pending += f'''  <article class="c"><a class="im" href="{live}" target="_blank" rel="noopener" style="background-image:url(index-img/{repo}.jpg?v=1221a)" aria-label="Open the {esc(nm)} site"></a><div class="b"><h2>{esc(nm)}</h2><span>{esc(loc)}</span><span class="tag">Listo</span>
    <div class="ba">{before}<a class="after" href="{live}" target="_blank" rel="noopener"><small>Despu\u00e9s</small>Nueva web \u2192</a></div></div></article>\n'''
    ready += pending
    pending = ""
    sub = sub or "Propuestas de rediseño web preparadas por SEOLVIT. Cada propuesta es un sitio completo (inicio, About Us, servicios, Projects y Contact Us). En cada tarjeta puedes abrir el sitio anterior (<b>Antes</b>) y la nueva propuesta (<b>Después</b>)."
    write(ROOT / dest, f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | SEOLVIT</title>
<meta name="robots" content="noindex">
<style>
*{{box-sizing:border-box;margin:0}}
body{{font-family:system-ui,-apple-system,Segoe UI,sans-serif;background:#0f1115;color:#fff;min-height:100vh;padding:4rem 5%}}
h1{{font-size:clamp(2rem,5vw,3.4rem);letter-spacing:-.03em;margin-bottom:.6rem}}
p.sub{{color:#9aa3b2;max-width:62ch;margin-bottom:3rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1rem;max-width:1100px}}
.c{{display:block;border-radius:18px;overflow:hidden;background:#181b22;color:inherit;border:1px solid #262a33;transition:transform .3s,border-color .3s,box-shadow .3s}}
.c:not(.p):hover{{transform:translateY(-6px);border-color:#f0a22e;box-shadow:0 24px 40px -24px #000}}
.c .im{{display:block;aspect-ratio:16/10;background:#222733 center/cover}}
.c .b{{padding:1.1rem 1.2rem 1.3rem}}.c h2{{font-size:1.1rem}}.c span{{font-size:.88rem;color:#9aa3b2}}
.c.p{{opacity:.45}}
.tag{{display:inline-block;margin-left:.6rem;font-size:.72rem;padding:.2rem .6rem;border-radius:99px;background:#223;color:#f0a22e}}
.ba{{display:grid;grid-template-columns:1fr 1fr;gap:.6rem;margin-top:1rem}}
.ba a{{display:block;border-radius:12px;padding:.7rem .9rem;font-size:.9rem;font-weight:600;text-decoration:none;color:#fff;border:1px solid #333a47;transition:background-color .2s,border-color .2s,scale .15s}}
.ba a:active{{scale:.96}}
.ba small{{display:block;font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:#9aa3b2;font-weight:500;margin-bottom:.15rem}}
.ba .before:hover{{border-color:#9aa3b2}}
.ba .after{{background:#f0a22e;color:#0f1115;border-color:#f0a22e}}.ba .after small{{color:#3b2a08}}
.ba .after:hover{{background:#ffbd5c}}
h2.sec{{font-size:1.15rem;color:#9aa3b2;font-weight:600;margin:2.6rem 0 1rem;max-width:1100px}}
</style>
</head>
<body>
<h1>{title}</h1>
<p class="sub">{sub}</p>
<div class="grid">
{ready}</div>
{pending}</body>
</html>
''')


if __name__ == "__main__":
    import data_lote5, data_lote6, data_velasquez, data_chavez, data_cabral, data_quinonez, data_marin, data_acevedos, data_eduardos, data_ramirez, data_castros, data_ortiz, data_solis, data_alcantara, data_linares, data_jreyes, data_aroldos, data_legacy, data_lote3a, data_lote3b, data_lote3c, data_lote3d, data_lote3e, data_lote4
    cos = [data_velasquez.CO, data_chavez.CO, data_cabral.CO, data_quinonez.CO, data_marin.CO, data_acevedos.CO, data_eduardos.CO, data_ramirez.CO, data_castros.CO, data_ortiz.CO, data_solis.CO, data_alcantara.CO, data_linares.CO, data_jreyes.CO, data_aroldos.CO, data_legacy.CO,
           data_lote3a.menjivars, data_lote3a.antonios, data_lote3a.mejias, data_lote3b.cesars, data_lote3b.nelsons, data_lote3c.alejandro, data_lote3d.cesar_construction, data_lote3e.oscars, data_lote3e.aguilera, data_lote4.ventura, data_lote4.moises, data_lote4.bautista, data_lote4.orlandos, data_lote4.mendez, data_lote4.lemus, data_lote4.lopez, data_lote4.antonios_rem, data_lote5.golden, data_lote6.villanueva, data_lote6.guerrero, data_lote6.garcias, data_lote6.castillo, data_lote6.fredys, data_lote6.jhernandez, data_lote6.better, data_lote6.brothers, data_lote6.oneway, data_lote6.tara, data_lote6.mas, data_lote6.zeyco, data_lote6.sms, data_lote6.alltime, data_lote6.madrid]
    for c in cos:
        build_company(c)
    build_index(cos[:10])
    _l6 = {id(x) for x in (data_lote5.golden,) } | {id(v) for k, v in vars(data_lote6).items() if isinstance(v, dict) and "key" in v}
    _new = [c for c in cos[10:] if id(c) in _l6]
    _old = [c for c in cos[10:] if id(c) not in _l6]
    build_index(_old, pre="../", dest="pendientes/index.html", title="Propuestas pendientes",
                sub="Propuestas nuevas de la lista pendiente, creadas por SEOLVIT. En cada tarjeta puedes abrir el sitio anterior (<b>Antes</b>) y la nueva propuesta (<b>Después</b>).", with_deliv=False)
    build_index(_new, pre="../", dest="pendientes-2/index.html", title="Propuestas pendientes 2",
                sub="Segundo lote de propuestas nuevas, creadas por SEOLVIT. En cada tarjeta puedes abrir el sitio anterior (<b>Antes</b>) y la nueva propuesta (<b>Después</b>).", with_deliv=False)
    import data_elisa
    build_company(data_elisa.elisa)
    import dedupe
    print("\n".join(dedupe.run([c["key"] for c in cos]) + dedupe.service_pages([c["key"] for c in cos])))
