"""Compact factory for the lote-3 sites: one spec in, one CO dict + one theme css out."""
from pathlib import Path
from lote_common import ROOT, img_if, make_S

HERE = Path(__file__).resolve().parent
TEMPLATE = (HERE / "theme_aroldos-painting.css").read_text(encoding="utf-8")


def _rgb(h):
    h = h.lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def write_theme(key, p, bold=None):
    t = TEMPLATE.replace("aroldos-painting", key)
    t = t.replace(".btn{color:#101820}", ".btn{color:var(--on-accent)}")
    t = t.replace(".checks li::before{color:#101820}", ".checks li::before{color:var(--on-accent)}")
    t = t.replace("{background:var(--accent);color:#101820}", "{background:var(--accent);color:var(--on-accent)}")
    t = t.replace(".btn.dark:hover{background:var(--accent);color:#101820}", ".btn.dark:hover{background:var(--accent);color:var(--on-accent)}")
    t = t.replace("box-shadow:0 0 0 2px #3CB4FC inset", "box-shadow:0 0 0 2px var(--accent-hi) inset")
    t = t.replace("#101820", "var(--ink)").replace("#3CB4FC", "var(--accent-hi)").replace("#0A639F", "var(--accent-ink)")
    t = t.replace("rgba(18,48,77,", f"rgba({_rgb(p['dark'])},").replace("#dcecf8", p["soft"]).replace("#cfe0ee", p["line"])
    t = t.replace("/* AROLDO: sky blue, navy, white. Bright, crisp, angled hero */", f"/* {key} (lote 3) */")
    if bold:
        c, em, tex, k = bold["c"], bold["em"], bold["tex"], f".v-{key}"
        t += (f"\n/* bold home hero: strong brand color + texture */\n"
              f"{k} .hero.hsplit{{background:radial-gradient(900px 520px at 8% 0%,color-mix(in srgb,{c} 92%,#fff 8%),transparent 62%),linear-gradient(135deg,color-mix(in srgb,{c} 86%,transparent) 0%,color-mix(in srgb,{c} 82%,transparent) 45%,color-mix(in srgb,color-mix(in srgb,{c} 66%,#000) 84%,transparent) 100%),url(../img/{tex}.webp) center/cover,{c};color:#fff}}\n"
              f"{k} .hsplit h1{{color:#fff}}{k} .hsplit h1 em{{color:{em}}}\n"
              f"{k} .hsplit .lead{{color:rgba(255,255,255,.94)}}{k} .hsplit .eyebrow{{color:#fff}}\n"
              f"{k} .hsplit .btn{{background:#fff;color:{c}}}{k} .hsplit .btn:hover{{background:var(--ink);color:#fff;box-shadow:none}}\n"
              f"{k} .hsplit .btn.ghost{{background:transparent;color:#fff;border-color:#fff}}{k} .hsplit .btn.ghost:hover{{background:#fff;color:{c}}}\n"
              f"{k} .hsplit .mask{{box-shadow:0 30px 60px -28px rgba(0,0,0,.6);border:3px solid #fff}}\n")
    (HERE / f"theme_{key}.css").write_text(t, encoding="utf-8")


def build(s):
    key = s["key"]
    write_theme(key, s["pal"], s.get("bold"))
    p = s["pal"]
    S = make_S(s["call"])
    I = lambda n: img_if(key, n)
    P = lambda n: f"img/{n}.webp"
    services = []
    for sv in s["services"]:
        slug = sv["slug"]
        card = sv.get("img") or I(f"svc-{slug}-a")
        services.append(S(slug, sv["name"], sv["kw"], card, sv.get("alt", sv["name"]), sv["summary"],
                          f"{sv['name']} in {s['loc']} by {s['name']}. {s['cta_tail']}", sv["h2"], sv["paras"],
                          sv["inc"], sv["why"], sv["faq"]))
    projects = [dict(img=P(n), alt=a, cap=c, cat=cat, soft=n in s.get("soft_imgs", ())) for n, a, c, cat in s["projects"]]
    for sv in s["services"]:
        b = I(f"svc-{sv['slug']}-b")
        if b:
            projects.append(dict(img=b, alt=sv["name"], cap=sv["name"], cat=sv["slug"]))
    hero_img = P(s["hero"])
    co = dict(
        key=key, name=s["name"], short=s["short"], trade=s["trade"], city=s["city"], state="MA", loc=s["loc"], region=s["region"],
        areas=s["areas"], phone=s["phone"], tel="".join(c for c in s["phone"] if c.isdigit()), email=s.get("email"),
        address=s.get("address"), hours=None, languages=None, social=[],
        old_url=s["old_url"], schema_type=s["schema"], cta="Get a Free Quote", cta_short="Free Quote", free=True,
        logo=s.get("logo"), footer_blurb=s["blurb"],
        theme=dict(fonts=s["fonts"], vars={"ink": p["ink"], "bg": p["bg"], "soft": p["soft"], "dark": p["dark"], "accent": p["accent"],
                                         "accent-hi": p["hi"], "accent-ink": p["aink"], "on-accent": p["on"], "mute": p["mute"], "r": "12px",
                                         "head": s["head"], "sans": s["sans"]}),
        hero_variant=s["hv"], hero_alt=s["hero_alt"], hero_img=hero_img, card_img=hero_img,
        projects_hero="img/hero-projects.webp", contact_hero="img/hero-contact.webp",
        home=dict(meta=s["meta"], eyebrow=s["eyebrow"], h1=s["h1"], lead=s["lead"], strip=s["strip"],
                  services_h2=s["svc_h2"], services_p=s["svc_p"], about_h2=s["about_h2"], about_p=s["about_p"],
                  why_h2=s["why_h2"], why=[]),
        stats=s["stats"],
        about=dict(meta=s["about_meta"], hero="img/hero-about.webp", lead=s["about_lead"], img=P(s["about_img"]), alt=s["about_alt"],
                   tag=s["tag"], h2=s["about_h2b"], paras=s["about_paras"], checks=s["checks"], values=s["values"]),
        process=s["process"], projects_intro=s["pj_intro"], projects_meta=s["pj_meta"], projects=projects, services=services)
    co["lay"] = dict(svc=s["svc"], gal="masonry", proc="steps", stats="dark", about_rev=False, cta="bleed", cta_photo=s["cta_photo"],
                     mob="pill", gal_home="strip", cta_img=s["cta_img"], footer_img=s["footer_img"],
                     bg=dict(sv="", ab="alt", st="", pj="tint", pr="", ar="alt"), marq=s["marq"], strip=s["strip_v"])
    if s.get("footer_bg"):
        co["lay"]["footer_bg"] = s["footer_bg"]
    if s.get("bold_c"):
        co["lay"]["bold_c"] = s["bold_c"]
    co["hero_slides"] = [P(n) if not n.startswith("img/") else n for n in s["slides"]]
    return co
