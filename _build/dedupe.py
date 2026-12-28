"""Post-build pass: no photo used more than twice per page, no people photos in the home hero or CTA.

Runs over the already-built site folders. It only swaps hero slides / hero backgrounds, the CTA photo and
about-frame photos; service cards and captioned gallery figures are never touched (they must stay on-topic).
"""
import collections
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
# Client photos that show people (never allowed as a home hero slide or CTA photo)
PEOPLE = {
    "castillo-handymen": {"door", "steps", "wash", "tile"},
    "garcias-landscaping": {"sod", "wall"},
    "tara-construction": {"brick", "crew"},
    "quinonez-landscaping": {"leaf-cleanup"},
}
# photos that are not good hero/CTA/replacement material (people, collages, bland close-ups)
PEOPLE["golden-builder-construction"] = {"roof-crew"}
PEOPLE["mas-landscaping"] = {"cleanup"}
PEOPLE["ventura-and-sons"] = {"kitchen-dark"}
PEOPLE["tara-construction"] |= {"paint", "remodel"}
# AI stock from _library/services copied in as extra replacement material (patterns, first match)
STOCK = {
    "aguilera-construction": ["masonry-landscaping__svc-walkway-a*", "construction__svc-masonry-a*", "construction__svc-masonry-b*"],
    "ventura-and-sons": ["construction__svc-remodeling-a*", "construction__svc-remodeling-b*", "construction__svc-carpentry-a*"],
    "villanueva-construction": ["construction__svc-remodeling-a*", "painting__svc-exterior-painting-a*", "painting__svc-deck-staining-a*"],
    "golden-builder-construction": ["construction__svc-remodeling-b*", "painting__svc-exterior-painting-a*", "painting__svc-gutters-a*"],
    "garcias-landscaping": ["landscaping__svc-sod-loam-seeding-b*", "landscaping__svc-mulch-aerating-weeding-b*", "landscaping__hedge-trimmed-spare*"],
    "tara-construction": ["construction__svc-carpentry-b*", "painting__svc-exterior-painting-b*", "construction__svc-masonry-b*"],
    "mas-landscaping": ["landscaping__planting-bed-spare*", "landscaping__hedge-trimmed-spare*", "landscaping__svc-spring-fall-cleanups-b*"],
    "zeyco-construction": ["masonry-landscaping__svc-excavation-a*", "masonry-landscaping__svc-excavation-b*", "construction__svc-masonry-a*"],
    "acevedos-masonry": ["masonry-landscaping__svc-walkway-a*", "construction__svc-masonry-a*", "construction__svc-masonry-b*"],
    "ortiz-rodas-landscaping": ["landscaping__planting-bed-spare*", "masonry-landscaping__svc-walkway-b*", "landscaping__hedge-trimmed-spare*"],
    "solis-brothers-masonry": ["construction__svc-masonry-a*", "masonry-landscaping__svc-excavation-b*", "construction__svc-masonry-b*"],
    "cesar-construction": ["masonry-landscaping__svc-walkway-a*", "construction__svc-masonry-b*", "masonry-landscaping__svc-excavation-a*"],
    "eduardos-construction": ["masonry-landscaping__svc-walkway-b*", "masonry-landscaping__svc-excavation-a*", "construction__svc-masonry-a*"],
    "aroldos-painting": ["painting__svc-exterior-painting-a*", "painting__svc-deck-staining-a*"],
    "chavez-construction": ["construction__svc-remodeling-a*", "construction__svc-carpentry-a*", "painting__svc-exterior-painting-a*"],
    "fredys-carpentry-painting": ["painting__svc-exterior-painting-a*", "construction__svc-carpentry-a*", "painting__svc-deck-staining-a*"],
    "guerrero-home-renovation": ["construction__svc-remodeling-a*", "painting__svc-exterior-painting-a*"],
    "jhernandez-landscaping": ["landscaping__planting-bed-spare*", "landscaping__hedge-trimmed-spare*", "landscaping__snow-driveway-residential-spare*"],
    "oscars-landscaping": ["landscaping__planting-bed-spare*", "landscaping__hedge-trimmed-spare*", "landscaping__svc-sod-loam-seeding-b*"],
    "cabral-carpentry": ["construction__svc-carpentry-a*", "construction__svc-carpentry-b*", "construction__svc-remodeling-a*"],
    "castros-construction": ["masonry-landscaping__svc-walkway-a*", "construction__svc-masonry-a*", "construction__svc-masonry-b*"],
    "sms-enterprises": ["construction__svc-carpentry-a*", "construction__svc-masonry-b*", "construction__svc-remodeling-b*"],
}
SKIP_POOL = re.compile(r"logo|tex-|hero-|favicon|og-|^bg-|pebble|countertop|^c1[0-9]\.")
IMG = re.compile(r"((?:\.\./)*)img/([A-Za-z0-9_.-]+\.(?:webp|jpg|jpeg|png))")
_dim = {}


def dims(p):
    if p not in _dim:
        try:
            _dim[p] = Image.open(p).size
        except Exception:
            _dim[p] = (0, 0)
    return _dim[p]


def stem(n):
    return n.rsplit(".", 1)[0]


def collect(t, cta):
    """[(name, kind, start, end)] kind: slide | bg | frame | fig | card | img | cta"""
    out = []
    for m in re.finditer(r"<i style=\"background-image:url\(([^)]+)\)", t):
        mm = IMG.search(m.group(1))
        if mm:
            out.append((mm.group(2), "slide", m.start(1), m.end(1)))
    for m in re.finditer(r"<img\b[^>]*?\bsrc=\"([^\"]+)\"", t):
        mm = IMG.search(m.group(1))
        if not mm or re.search(r"logo", mm.group(2)):
            continue
        ctx = t[max(0, m.start() - 140):m.start()]
        kind = "img"
        if re.search(r"class=\"im\"[^<]*(?:<[^>]*>)?\s*$", ctx) or 'class="im"' in ctx[-60:]:
            kind = "card"
        elif 'class="frame' in ctx[-80:]:
            kind = "frame"
        elif "<figure" in ctx[-80:]:
            kind = "fig"
        out.append((mm.group(2), kind, m.start(1), m.end(1)))
    for m in re.finditer(r"<(?:section|div)\b[^>]*class=\"(?:[^\"]*\b(?:hero|ishome)\b[^\"]*|bg)\"[^>]*style=\"[^\"]*url\(([^)]+)\)", t):
        mm = IMG.search(m.group(1))
        if mm and not SKIP_POOL.search(mm.group(2)):
            out.append((mm.group(2), "bg", m.start(1), m.end(1)))
    if cta and ("cta-bleed" in t or "cta-photo" in t):
        out.append((cta, "cta", -1, -1))
    return out


CTA_PREF = {"alejandro-painting": "svc-exterior-painting-a.webp"}


def run(keys):
    log = []
    for key in keys:
        site = ROOT / key
        css = site / "assets" / "site.css"
        if not css.exists():
            continue
        ct = css.read_text(encoding="utf-8")
        mc = re.search(r"--cta-photo:url\(\.\./img/([^)]+)\)", ct)
        cta = mc.group(1) if mc else None
        ppl = {stem(x) for x in PEOPLE.get(key, set())}
        for i, pat in enumerate(STOCK.get(key, []), 1):
            dst = site / "img" / f"stk-{i}.webp"
            src = next(iter(sorted((ROOT / "_library" / "services").glob(pat + ".webp"))), None)
            if src and not dst.exists():
                dst.write_bytes(src.read_bytes())
        pool = [p.name for p in sorted((site / "img").iterdir()) if p.suffix in (".webp", ".jpg", ".jpeg", ".png") and not SKIP_POOL.search(p.name)]
        pool = [n for n in pool if stem(n) not in ppl]
        home = site / "index.html"
        if not home.exists():
            continue
        ht = home.read_text(encoding="utf-8")
        uses = collect(ht, cta)
        cnt = collections.Counter(u[0] for u in uses)
        edits = []  # (start, end, new_name) in home html
        new_cta = None
        used_hero = {u[0] for u in uses if u[1] in ("slide", "bg")}

        def cand(kind, exclude=()):
            need_land = kind in ("slide", "bg", "cta")
            best = None
            for n in pool:
                if n in exclude or cnt[n] > 1:
                    continue
                w, h = dims(site / "img" / n)
                if need_land and (w < 1000 or w < h * 1.15):
                    continue
                score = (cnt[n], n in used_hero, -w)
                if best is None or score < best[0]:
                    best = (score, n)
            return best[1] if best else None

        def swap(u, new):
            cnt[u[0]] -= 1
            cnt[new] += 1
            if u[1] == "cta":
                nonlocal new_cta
                new_cta = new
            else:
                edits.append((u[2], u[3], new))
            used_hero.add(new)

        # 1) people photos in hero slides / hero bg / CTA
        for u in list(uses):
            if u[1] in ("slide", "bg", "cta") and (stem(u[0]) in ppl or dims(site / "img" / u[0])[0] < 1000 or (u[1] == "cta" and u[0].startswith("tex-"))):
                n = cand(u[1], exclude={x[0] for x in uses if x[1] == u[1]})
                if n:
                    swap(u, n)
                    log.append(f"{key}: people {u[1]} {u[0]} -> {n}")
                else:
                    log.append(f"!! {key}: people {u[1]} {u[0]} no replacement")
        # 2) >2 uses
        for name in [n for n, c in cnt.items() if c > 2]:
            for kind in ("slide", "bg", "cta", "frame"):
                for u in [x for x in uses if x[0] == name and x[1] == kind and x not in [e for e in ()]]:
                    if cnt[name] <= 2:
                        break
                    if any(e[0] == u[2] for e in edits) or (kind == "cta" and new_cta):
                        continue
                    n = cand(kind)
                    if n:
                        swap(u, n)
                        log.append(f"{key}: dup {name} {kind} -> {n}")
            if cnt[name] > 2:
                log.append(f"!! {key}: still {cnt[name]}x {name} ({','.join(u[1] for u in uses if u[0]==name)})")
        if edits:
            ht2 = ht
            for s, e, n in sorted(edits, reverse=True):
                old = ht2[s:e]
                ht2 = ht2[:s] + IMG.sub(lambda m: m.group(1) + "img/" + n, old) + ht2[e:]
            # the first Ken Burns slide is mirrored on the .hn-bg wrapper
            for s, e, n in edits:
                pass
            home.write_text(ht2, encoding="utf-8")
        # the Ken Burns wrapper carries the first slide as its static background: keep it in sync
        ht3 = home.read_text(encoding="utf-8")
        mi = re.search(r"<i style=\"background-image:url\(([^)]+)\)", ht3)
        if mi:
            ht4 = re.sub(r"(<div class=\"(?:hn-)?bg kb\"[^>]*background-image:url\()[^)]+(\))", lambda m: m.group(1) + mi.group(1) + m.group(2), ht3, count=1)
            if ht4 != ht3:
                home.write_text(ht4, encoding="utf-8")
        if key in CTA_PREF and new_cta:
            new_cta = CTA_PREF[key]
        if new_cta:
            css.write_text(re.sub(r"(--cta-photo:url\(\.\./img/)[^)]+\)", lambda m: m.group(1) + new_cta + ")", ct), encoding="utf-8")
    return log


def service_pages(keys):
    """Service pages show the service photo twice (hero + frame). When the site CTA photo is that same image it would be a third use,
    so give that page's CTA band another landscape project photo (inline custom property, resolved against the page)."""
    log = []
    for key in keys:
        site = ROOT / key
        css = site / "assets" / "site.css"
        if not css.exists():
            continue
        m = re.search(r"--cta-photo:url\(\.\./img/([^)]+)\)", css.read_text(encoding="utf-8"))
        if not m:
            continue
        cta = m.group(1)
        pool = [p.name for p in sorted((site / "img").iterdir()) if p.suffix in (".webp", ".jpg", ".jpeg", ".png") and not SKIP_POOL.search(p.name)]
        ppl = {stem(x) for x in PEOPLE.get(key, set())}
        pool = [n for n in pool if stem(n) not in ppl]
        for page in sorted((site / "services").glob("*/index.html")):
            h = page.read_text(encoding="utf-8")
            if h.count("img/" + cta) < 2 or 'class="cta-bleed"' not in h:
                continue
            alt = next((n for n in pool if n != cta and "img/" + n not in h and dims(site / "img" / n)[0] >= 1000 and dims(site / "img" / n)[0] > dims(site / "img" / n)[1] * 1.15), None)
            if alt:
                page.write_text(h.replace('class="cta-bleed"', f'class="cta-bleed" style="--cta-photo:url(../../img/{alt})"', 1), encoding="utf-8")
                log.append(f"{key}: {page.parent.name} CTA {cta} -> {alt}")
    return log
