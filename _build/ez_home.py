"""Bespoke Elisa home + CTA. Hero: Ken Burns photo slideshow. No marquee. Icon stat bar. Service list with hover preview. Bento gallery. Timeline. Framed-photo CTA."""
import build as B
from build import esc, U

IC = {
    "cal": '<path d="M8 2v4M16 2v4M3 10h18"/><path d="M5 4h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="m9 16 2 2 4-4"/>',
    "tools": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3z"/><path d="m9 12 2 2 4-4"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
}
svg = lambda k, s=24: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'

SLIDES = [("real-house-colonial", "Roof Replacement", "-2%", "-1%"), ("real-roof-chimney", "New Shingles", "2%", "-1.5%"),
          ("real-siding-2", "Siding", "-1.5%", "1.5%"), ("real-install-drone", "Roof Installation", "2%", "1%"),
          ("real-install-cape", "Roof Installation", "-2%", "1%")]
STATS = [("cal", "10+", "Years of experience"), ("tools", "6", "Roofing and exterior services"), ("shield", "Warranty", "On our workmanship"), ("user", "Woman-led", "Company based in Brockton, MA")]


def ez_home(co):
    d, h = 0, co["home"]
    n = len(SLIDES)
    bg = "".join(f'<i style="--i:{i};--kx:{kx};--ky:{ky};background-image:url({U(d, f"img/{s}.webp")})"></i>' for i, (s, _, kx, ky) in enumerate(SLIDES))
    caps = "".join(f'<span style="--i:{i}">{esc(l)}<b></b></span>' for i, (_, l, _, _) in enumerate(SLIDES))
    stats = "".join(f'<div class="ez-stat"><span class="ez-ico">{svg(i)}</span><div><strong>{esc(a)}</strong><span>{esc(b)}</span></div></div>' for i, a, b in STATS)
    hero = f'''<section class="hero-ez" aria-label="Elisa Home Solution">
  <div class="ez-media" role="img" aria-label="Roofing and siding projects by Elisa Home Solution"><div class="ez-bg" style="--n:{n}">{bg}</div>
    <div class="ez-in"><div class="wrap ez-wrap">
      <div class="ez-copy"><span class="ez-eyebrow">Brockton, MA · Roofing · Siding · Gutters</span>
        <h1>{h["h1"]}</h1><p class="ez-lead">{esc(h["lead"])}</p>
        <div class="ez-actions"><a class="btn" href="{U(d, "contact-us/")}">{esc(B.CTA(co))} {svg("arrow", 18)}</a><a class="btn ghost tn" href="tel:{co["tel"]}">{svg("phone", 18)} {esc(co["phone"])}</a></div></div>
      <div class="ez-cap" aria-hidden="true">{caps}</div>
    </div></div></div>
  <div class="ez-stats">{stats}</div>
</section>'''
    rows = "".join(f'''<li class="ez-row"><a href="{U(d, f"services/{s['slug']}/")}"><span class="ez-n">{i + 1:02d}</span>
      <span class="ez-t"><h3>{esc(s["name"])}</h3><p>{esc(s["summary"])}</p></span><span class="ez-go">{svg("arrow", 20)}</span>
      <img class="ez-thumb" src="{U(d, s["img"])}" alt="{esc(s["alt"])}" loading="lazy"></a></li>''' for i, s in enumerate(co["services"]))
    prev = "".join(f'<img src="{U(d, s["img"])}" alt="{esc(s["alt"])}" loading="lazy">' for s in co["services"])
    svc = f'''<section class="ez-sec ez-svc"><div class="wrap">
  <div class="ez-head rv"><div><span class="ez-kick">What we do</span><h2>{esc(h["services_h2"])}</h2></div><p>{esc(h["services_p"])}</p></div>
  <div class="ez-svc-grid"><ol class="ez-list">{rows}</ol><div class="ez-prev" aria-hidden="true">{prev}</div></div>
</div></section>'''
    checks = "".join(f'<li>{svg("check", 18)}<span>{esc(c)}</span></li>' for c in co["about"]["checks"])
    about = f'''<section class="ez-sec ez-about"><div class="wrap ez-about-grid">
  <div class="ez-photo rv"><img src="{U(d, "img/real-roof-ridge2.webp")}" alt="New tan asphalt shingle roof with a clean ridge vent" loading="lazy"><div class="ez-badge"><strong>10+</strong><span>years protecting<br>New England homes</span></div></div>
  <div class="rv d1"><span class="ez-kick">About us</span><h2>{esc(h["about_h2"])}</h2><p class="ez-p">{esc(h["about_p"])}</p>
    <ul class="ez-checks">{checks}</ul><a class="btn" href="{U(d, "about-us/")}">More about {esc(co["short"])}</a></div>
</div></section>'''
    pj = co["projects"]
    want = ["real-roof-chimney", "real-install-pool", "real-siding-front", "real-roof-ridge", "real-house-colonial"]
    pick = [next(p for p in pj if p["img"].endswith(f"{w}.webp")) for w in want]
    cells = "".join(f'<figure class="ez-cell c{i}"><img src="{U(d, p["img"])}" alt="{esc(p["alt"])}" loading="lazy"><figcaption>{esc(p["cap"])}</figcaption></figure>' for i, p in enumerate(pick))
    proj = f'''<section class="ez-sec ez-proj"><div class="wrap">
  <div class="ez-head rv"><div><span class="ez-kick">Projects</span><h2>Recent work, up close</h2></div><a class="btn" href="{U(d, "projects/")}">See all projects</a></div>
  <div class="ez-bento">{cells}</div></div></section>'''
    steps = "".join(f'<li class="rv d{i}"><span class="ez-dot">{i + 1}</span><h3>{esc(t)}</h3><p>{esc(x)}</p></li>' for i, (t, x) in enumerate(co["process"]))
    proc = f'''<section class="ez-sec ez-proc"><div class="wrap"><div class="ez-head rv"><div><span class="ez-kick">How it works</span><h2>From first call to final walkthrough</h2></div></div>
  <ol class="ez-steps">{steps}</ol></div></section>'''
    chips = "".join(f"<span>{esc(a)}</span>" for a in co["areas"])
    area = f'''<section class="ez-sec ez-area"><div class="wrap ez-area-in"><div class="rv"><span class="ez-kick">Service area</span><h2>Serving {esc(co["region"])}</h2><p class="ez-p">We work in Brockton and nearby communities.</p></div>
  <div class="ez-chips rv d1">{chips}</div></div></section>'''
    main = f'<!--ez-home-->{svc}{about}{proj}{reviews_block(d)}{proc}{area}{ez_cta(co, d)}'
    return B.page(co, d, "home", f'{co["trade"]} in {co["loc"]} | {co["short"]}', h["meta"], hero, main, ())


REVIEWS_SHORTCODE = "[trustindex no-registration=google]"


def reviews_block(d=0):
    """Google reviews widget slot. On the WordPress site the Trustindex shortcode renders here; the static preview shows a placeholder."""
    stars = "".join('<svg viewBox="0 0 24 24" width="22" height="22" fill="#FFD200" aria-hidden="true"><path d="m12 2 3 6.9 7.5.7-5.7 5 1.7 7.4L12 18l-6.5 4 1.7-7.4-5.7-5 7.5-.7z"/></svg>' for _ in range(5))
    return f'''<section class="ez-sec ez-reviews" id="reviews" data-shortcode="{esc(REVIEWS_SHORTCODE)}"><div class="wrap">
  <div class="ez-head rv"><div><span class="ez-kick">Reviews</span><h2>What homeowners say about us</h2></div><p>Real Google reviews from customers in Massachusetts.</p></div>
  <!-- WordPress: replace the block below with the shortcode {esc(REVIEWS_SHORTCODE)} -->
  <div class="ez-rev-slot rv"><div class="ez-stars">{stars}</div><strong>Google reviews widget</strong><span>Your Google reviews load here automatically on the live website.</span></div>
</div></section>
<!--ez-reviews-->'''


def ez_cta(co, depth, heading=None):
    heading = heading or "Ready to protect your home?"
    return f'''<section class="cta-ez"><figure class="ez-cta-img"><img src="{U(depth, "img/real-house-colonial.webp")}" alt="White colonial home with a new dark shingle roof, a project by Elisa Home Solution" loading="lazy"></figure>
  <div class="wrap ez-cta-in"><div class="ez-cta-t rv"><span class="ez-kick">Get a quote</span><h2>{esc(heading)}</h2><p>Tell us about your roof, siding or gutters. We will inspect, explain your options and give you a clear price before any work starts.</p>
    <div class="ez-actions"><a class="btn" href="{U(depth, "contact-us/")}">{esc(B.CTA(co))} {svg("arrow", 18)}</a><a class="btn ghost tn" href="tel:{co["tel"]}">{svg("phone", 18)} {esc(co["phone"])}</a></div></div></div>
</section>'''


def about_with_reviews(co):
    html = _orig_about(co)
    i = html.rfind('<section class="cta-ez"')
    return html[:i] + reviews_block(1) + html[i:]


_orig_about = B.build_about


def install():
    B.build_about = about_with_reviews
    B.marquee = lambda co: ""
    B.build_home = ez_home
    B.cta_band = ez_cta
    orig = B.rhythm
    B.rhythm = lambda html: html if "<!--ez-home-->" in html else orig(html)
