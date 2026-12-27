#!/usr/bin/env python3
"""SEOLVIT website 2026. Generates every page from this file. Run: python3 seolvit/_build/build.py
Copy follows the approved design canvas. No em or en dashes in any text (repo rule)."""
import os, json, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from svcdata import SERVICE_PAGES
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NOINDEX = True   # proposal hosting; set False when the site goes live on seolvit.com
PHONE, TEL, MAIL = "(781) 426-0368", "+17814260368", "hello@seolvit.com"
GMAPS = "https://maps.app.goo.gl/mceRS7L8cMq3qpRJ7"
BASE = "https://techteamseolvit-cell.github.io/website-proposal/seolvit/"

ROUTES = {"home": "", "services": "services/", "system": "growth-system/", "seo": "search-engine-optimization/",
          "chatbot": "ai-chatbot/", "results": "success-stories/", "about": "about-us/", "pricing": "pricing/",
          "contact": "schedule-a-free-growth-session/"}
SVC_SLUG = {t: sl for sl, g, t, *_ in SERVICE_PAGES}
SVC_SLUG.update({"Local SEO": None})
for _s in SERVICE_PAGES: ROUTES[_s[0]] = _s[0] + "/"


# ---------- icons (24x24, stroke 2) ----------
IC = {
 "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "code": '<path d="M16 18l6-6-6-6M8 6l-6 6 6 6"/>',
 "spark": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 17l.8 2.2L22 20l-2.2.8L19 23l-.8-2.2L16 20l2.2-.8z"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "mega": '<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12"/>',
 "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
 "truck": '<path d="M1 4h14v12H1z"/><path d="M15 9h4l3 3v4h-7"/><circle cx="5.5" cy="18" r="2"/><circle cx="18.5" cy="18" r="2"/>',
 "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 "screen": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "funnel": '<path d="M3 4h18l-7 8v6l-4 2v-8z"/>',
 "kanban": '<rect x="3" y="4" width="5" height="16" rx="1"/><rect x="10" y="4" width="5" height="11" rx="1"/><rect x="17" y="4" width="4" height="7" rx="1"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "loop": '<path d="M21 12a9 9 0 0 1-15.5 6.3L3 16M3 12a9 9 0 0 1 15.5-6.3L21 8"/><path d="M21 3v5h-5M3 21v-5h5"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "gem": '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21L8 9l4-6 4 6z"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "camera": '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "star": '<path d="M12 2l3 6.9 7.5.6-5.7 4.9 1.7 7.3L12 17.8 5.5 21.7l1.7-7.3L1.5 9.5 9 8.9z"/>',
 "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
 "bot": '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/>',
 "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
 "bolt": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
 "bars": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
}
def ico(k, lime=False):
    return f'<span class="ico{" lm" if lime else ""}"><svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg></span>'

def esc(s): return html.escape(s, quote=True)

def rel(depth):  # prefix to reach site root from a page folder
    return "../" * depth

def link(key, depth, frag=""):
    return rel(depth) + ROUTES[key] + frag

# ---------- shared chrome ----------
def nav(depth, cur):
    r = rel(depth)
    items = [("services", "Services"), ("system", "Growth System"), ("results", "Results"), ("pricing", "Pricing"), ("about", "About")]
    links = "".join(f'<a href="{link(k, depth)}"{" aria-current=page" if k == cur else ""}>{t}</a>' for k, t in items)
    return f'''<header class="nav" id="top"><div class="wrap">
<a class="logo" href="{rel(depth) or "./"}" aria-label="SEOLVIT home"><img src="{r}img/logo.png" alt="SEOLVIT" width="115" height="30"></a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span></button>
<nav id="menu" aria-label="Main">{links}</nav>
<div class="act"><a class="tel" href="tel:{TEL}">{PHONE}</a><a class="btn" href="{link("contact", depth)}">Get my free audit</a></div>
</div></header>'''

def footer(depth):
    r = rel(depth)
    def col(title, anchor, items):
        a = "".join(f'<a href="{(rel(depth) + SVC_SLUG[i] + "/") if SVC_SLUG.get(i) else link("services", depth) + "#" + anchor}">{i}</a>' for i in items)
        return f'<div class="col"><h4>{title}</h4>{a}</div>'
    found = f'<a href="{link("seo", depth)}">Local SEO</a>' + "".join(
        f'<a href="{rel(depth) + SVC_SLUG[i] + "/"}">{i}</a>' for i in ["Technical SEO", "AI Search", "SEO Audits", "Google Ads", "Meta Ads", "Vehicle Branding", "Content Writing"])
    ai = "".join(f'<a href="{rel(depth) + SVC_SLUG[i] + "/"}">{i}</a>' for i in ["AI Voice Agents", "Custom AI Agents"]) + \
         f'<a href="{link("chatbot", depth)}">AI Chatbots</a>' + \
         "".join(f'<a href="{rel(depth) + SVC_SLUG[i] + "/"}">{i}</a>' for i in ["AI Sales Agents", "Business Automation", "Intelligent Reporting"])
    return f'''<footer class="foot"><img class="bgm" src="{r}img/footer-boston.webp" alt="" aria-hidden="true" loading="lazy"><div class="wrap">
<div class="fgrid">
<div class="brand"><img src="{r}img/logo.png" alt="SEOLVIT" width="122" height="32" style="height:32px;width:auto;align-self:flex-start">
<p>The local growth agency that gets you found, booked and remembered. Revere, MA. We speak English and Spanish.</p>
<a href="tel:{TEL}" style="color:#fff;font-weight:600;font-size:1rem">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a>
<a class="gbadge" href="{GMAPS}" target="_blank" rel="noopener"><s>★★★★★</s><b>5.0 on Google</b></a></div>
<div class="col"><h4>Get found</h4>{found}</div>
{col("Get booked", "booked", ["Website Design", "Sales Funnels", "CRM &amp; Pipeline", "Online Booking", "Lead Nurturing", "Call Tracking"])}
{col("Get remembered", "remembered", ["Branding", "Personal Branding", "Social Media", "Photo &amp; Video", "Email &amp; SMS", "Reputation"])}
<div class="col"><h4>AI &amp; Automation</h4>{ai}</div>
</div>
<div class="legal"><span>© 2026 SEOLVIT · MT Digital LLC. All rights reserved.</span><div>
<a href="{link("about", depth)}">About</a><a href="{link("results", depth)}">Client results</a><a href="{link("pricing", depth)}">Pricing</a>
<a href="https://seolvit.com/blog/">Blog</a><a href="https://seolvit.com/careers/">Careers</a><a href="{link("contact", depth)}">Contact</a>
<a href="https://instagram.com/seolvit">Instagram</a><a href="https://seolvit.com/privacy-policy/">Privacy</a><a href="https://seolvit.com/terms-of-use/">Terms</a></div></div>
</div></footer>'''

def cta(depth, title, body, button, sub=None, kicker=None, href=None, h2_after=False):
    r = rel(depth)
    k = f'<span style="font-family:var(--fh);font-weight:700;font-size:1.375rem;color:rgba(255,255,255,.9)">{kicker}</span>' if kicker else ""
    s = f'<span>{sub}</span>' if sub else ""
    href = href or link("contact", depth)
    inner = f'<h2>{title}</h2><p>{body}</p>' if not h2_after else f'<p>{body}</p><h2>{title}</h2>'
    return f'''<section class="ctaband"><div class="cta rv"><img class="bg" src="{r}img/mark.png" alt="" aria-hidden="true" loading="lazy">
<div class="tx">{k}{inner}</div><div class="sub"><a class="btn-dark" href="{href}">{button}</a>{s}</div></div></section>'''

def page(depth, cur, title, desc, body, schema=None, extra_head=""):
    r = rel(depth)
    path = {v: k for k, v in ROUTES.items()}
    url = BASE + ROUTES.get(cur, "")
    robots = '<meta name="robots" content="noindex,nofollow">' if NOINDEX else '<meta name="robots" content="index,follow">'
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head><script>document.documentElement.className="js"</script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{BASE}img/team-revere.webp">
<meta name="theme-color" content="#0B0B0C"><meta name="color-scheme" content="dark">
<link rel="icon" type="image/png" href="{r}img/mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,500;0,600;0,700;0,800;1,700;1,800&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{r}assets/site.css"><link rel="stylesheet" href="{r}assets/epic.css">{extra_head}{ld}
</head>
<body class="p-{cur}">
<a class="skip" href="#main">Skip to content</a>
<div class="ribbon"><b>Concept preview</b> of the new seolvit.com, designed by SEOLVIT. Forms do not send yet.</div>
{nav(depth, cur)}
<main id="main">
{body}
</main>
{footer(depth)}
<script src="{r}assets/site.js" defer></script><script src="{r}assets/epic.js" defer></script>
</body>
</html>'''

def write(route, content):
    p = os.path.join(ROOT, route, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

def hero_bg(depth):
    return f'<img class="bgmark" src="{rel(depth)}img/mark.png" alt="" aria-hidden="true">'

def sec(inner, cls="", sid=""):
    i = f' id="{sid}"' if sid else ""
    return f'<section class="sec {cls}"{i}><div class="wrap">{inner}</div></section>'

def rv(s, tag="div", cls="", style=""):
    return s

# ====================================================================
# HOME
# ====================================================================
CLIENT_LOGOS = [("juanc", "Real Estate Juan C"), ("upf", "United Plastic Fabricating"), ("jewett", "Jewett Construction"), ("bec", "BEC Construction"),
                ("potros", "Potros Construction"), ("tideman", "Tideman Marine"), ("citywide", "Citywide Home Investors"), ("oneforall", "One For All Contracting"),
                ("franks", "Frank's Mobile Detailing"), ("tm", "TM Marine Services"), ("gabys", "Gaby's Magical World"), ("ledc", "Latino Economic Development Corporation")]

def marquee(d):
    r = rel(d)
    one = "".join(f'<img src="{r}img/logo-{k}.webp" alt="{esc(n)}" loading="lazy" height="56">' for k, n in CLIENT_LOGOS)
    two = "".join(f'<img src="{r}img/logo-{k}.webp" alt="" loading="lazy" height="56">' for k, n in CLIENT_LOGOS)
    return f'<section class="marq" aria-label="Clients"><span class="t">Trusted by local businesses like</span><div class="trk"><div class="set">{one}</div><div class="set" aria-hidden="true">{two}</div></div></section>'

WORK = [("aplus-driveway", "A+ Driveway Replacement", "Driveway replacement · Cobb County, GA"), ("fcs-construction", "FCS Construction", "Remodeling · Phoenix, AZ"),
        ("hrh-construction", "HRH Construction", "Home remodeling · Greater Boston"), ("potros-construction", "Potros Construction", "Outdoor living · Winchester, VA"),
        ("premier-electric", "Premier Electric", "Electrical · Oklahoma City, OK"), ("santis-construction", "Santi’s Construction", "Roofing · Jacksonville, FL")]

def home():
    d = 0; r = ""
    leaks = [("search", "LEAK 01", "Nobody finds you", "You’re not in the Google map pack, so the job goes to the three businesses that are."),
             ("phone", "LEAK 02", "Nobody answers", "They call at 7 PM, hit voicemail and call your competitor before you even see the missed call."),
             ("chat", "LEAK 03", "Nobody follows up", "Leads live in DMs, texts, a notebook and your memory. Half of them go cold in a week."),
             ("star", "LEAK 04", "Nobody remembers", "Happy customers never leave a review and never hear from you again. That’s free revenue, gone.")]
    leak_html = "".join(f'<div class="card rv" style="padding:28px;border-radius:22px"><div style="display:flex;justify-content:space-between;align-items:center">{ico(i)}<span class="r" style="font-family:var(--fh);font-weight:700;font-size:.875rem">{n}</span></div><h3 class="h3" style="font-size:1.375rem">{t}</h3><p>{p}</p></div>' for i, n, t, p in leaks)
    tiers = [("1", "Get found", "Show up when your town searches for what you do, on Google, Maps and AI search.", ["Local SEO", "Technical SEO", "AI Search", "SEO Audits", "Google Ads", "Meta Ads", "Social Media", "Vehicle Branding", "Content Writing"], "services/#found"),
             ("2", "Get booked", "Turn every visit, call and message into an appointment, 24/7, without hiring a receptionist.", ["Website Design", "Sales Funnels", "CRM &amp; Pipeline", "Online Booking", "Lead Nurturing", "Call Tracking"], "growth-system/"),
             ("3", "Get remembered", "Stack up five-star reviews, bring customers back and build a brand people recommend by name.", ["Branding", "Personal Branding", "Social Media", "Photo &amp; Video", "Email &amp; SMS", "Reputation"], "growth-system/")]
    tier_html = "".join(f'<a class="card k rv" href="{h}" style="padding:36px;gap:22px;border-radius:24px;border-color:var(--line2)"><span class="num" style="font-size:4rem">{n}</span><h3 class="h3" style="font-size:1.875rem">{t}</h3><p>{p}</p><div class="chips">{"".join(f"<span class=chip>{c}</span>" for c in ch)}</div></a>' for n, t, p, ch, h in tiers)
    work_html = "".join(f'''<a class="work rv" href="{link("results", d)}"><div class="bar"><i></i><i></i><i></i><span>{t}</span></div><div class="im"><img src="img/site-{k}.webp" alt="{esc(t)} website designed by SEOLVIT" loading="lazy" width="1400" height="743"></div><div class="tx"><b>{t}</b><span>{s}</span></div></a>''' for k, t, s in WORK)
    rows_before = ["3 missed calls from the weekend. No idea who they were.", "You’re on page 2 of Google. Your competitor isn’t better. Just more visible.", "You’re paying for ads and can’t say which ones bring in jobs.", "12 Google reviews after 8 years in business."]
    rows_after = ["Every weekend lead got a text back in seconds. Two are already booked.", "You’re in the map pack for the searches that pay.", "Every call and form shows the ad or keyword that brought it.", "New reviews come in every week, without you asking."]
    stats = [("$180M+", "in Client Results", True), ("500+", "Brands Empowered", False), ("8+", "Years of Industry Experience", False), ("1M+", "Leads Generated", False)]
    stat_html = "".join(f'<div class="card k rv" style="padding:28px;gap:6px"><span class="num tnum" style="font-size:3.25rem;color:{"var(--red)" if h else "#fff"}">{n}</span><span class="w" style="font-weight:600">{l}</span></div>' for n, l, h in stats)
    ranks = [("#07", "Top 100 · Northeast"), ("#28", "Top 100 Agents · by volume"), ("#50", "Top 50 Agents · by buyer transactions"), ("#71", "Top 250 Agents")]
    rank_html = "".join(f'<div class="rank"><b>{a}</b><span>{b}</span></div>' for a, b in ranks)
    juan = f'''<div class="spot rv"><div class="ph"><img src="img/juan-cano.webp" alt="Juan Cano, Broad Sound Real Estate, NAHREP Top 250 Latino Agents Award" loading="lazy" width="1080" height="1350"><span class="t">5 YEARS WITH SEOLVIT</span></div>
<div class="stack g24"><span class="eyebrow" style="font-size:.8125rem;letter-spacing:.14em">Client spotlight · Real estate</span>
<h3 style="font-weight:800;font-size:clamp(1.9rem,3.2vw,2.5rem);line-height:1.08;letter-spacing:-.03em;color:#fff">Juan Cano: from chasing leads to the <span class="r">NAHREP Top 250.</span></h3>
<p class="body">Broad Sound Real Estate · Revere, MA. For five years we’ve built his digital presence and client-acquisition system: website, local SEO, ads, social media, personal brand, content, CRM, email and automations. Today the results speak for themselves.</p>
<div class="kpi k3"><div class="hot"><b class="tnum">69</b><span>Transactions in 2025</span></div><div><b class="tnum">$47.2M</b><span>Sales volume in 2025</span></div><div><b class="tnum">53</b><span>Buyer-side transactions in 2025</span></div></div>
<div class="stack"><span class="mute" style="font-size:.8125rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;padding-bottom:8px">NAHREP Latino Agents Award rankings</span>{rank_html}</div></div></div>'''
    potros = f'''<div class="spot rv"><div class="stack g24"><span class="eyebrow" style="font-size:.8125rem;letter-spacing:.14em">Client spotlight · Construction</span>
<h3 style="font-weight:800;font-size:clamp(1.9rem,3.2vw,2.5rem);line-height:1.08;letter-spacing:-.03em;color:#fff">Potros Construction: from $100K to <span class="r">$600K a month</span> in under 6 months.</h3>
<p class="body">Outdoor living contractor in Winchester, VA. We installed a client-acquisition system and turned Potros into a premium brand, so they stopped competing on price and started winning bigger projects. All in less than six months.</p>
<div class="kpi" style="grid-template-columns:repeat(auto-fit,minmax(190px,1fr))"><div class="hot"><span style="text-transform:uppercase;letter-spacing:.08em;font-size:.8125rem">Monthly revenue</span><b style="font-size:1.5rem"><s style="opacity:.8;font-size:1.1rem">$100K</s> → $600K</b></div><div><span style="text-transform:uppercase;letter-spacing:.08em;font-size:.8125rem">Average project size</span><b style="font-size:1.9rem"><s style="opacity:.8;font-size:1.35rem;font-weight:700">$10-50K</s> → $50-200K+</b></div></div>
<div class="chips"><span class="pill" style="font-size:.8125rem;font-weight:400;padding:7px 12px">Client-acquisition system</span><span class="pill" style="font-size:.8125rem;font-weight:400;padding:7px 12px">Premium brand</span><span class="pill" style="font-size:.8125rem;font-weight:400;padding:7px 12px">Website</span><span class="pill" style="font-size:.8125rem;font-weight:400;padding:7px 12px">Ads &amp; CRM</span></div>
<figure class="quote"><blockquote>“I’ve worked with many marketing agencies, but SEOLVIT is without a doubt the best. They actually care about your results and want to see you win.”</blockquote><figcaption><b class="w">Hugo</b> · Owner, Potros Construction</figcaption></figure></div>
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>Potros Construction</span></div><img src="img/site-potros-construction.webp" alt="Potros Construction premium website by SEOLVIT" loading="lazy" width="1400" height="744"><span class="x6">6x revenue</span></div></div>'''
    mini = '''<div class="grid c2">
<div class="card k rv" style="padding:36px;gap:24px;border-color:var(--line2);border-radius:24px"><div><span class="h3" style="font-size:1.25rem">Real Estate Juan C</span><br><span class="mute" style="font-size:.875rem">Real estate · Broad Sound Real Estate · Revere, MA</span></div><div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));gap:16px"><div><span class="num tnum" style="font-size:2.4rem">75+</span><p style="font-size:.875rem">keywords ranked #1 in 90 days</p></div><div><span class="num tnum" style="font-size:2.4rem">&lt;$3</span><p style="font-size:.875rem">per lead on 300+ ad leads</p></div><div><span class="num tnum" style="font-size:2.4rem">69</span><p style="font-size:.875rem">transactions in 2025</p></div></div></div>
<div class="card k rv" style="padding:36px;gap:24px;border-color:var(--line2);border-radius:24px"><div><span class="h3" style="font-size:1.25rem">United Plastic Fabricating</span><br><span class="mute" style="font-size:.875rem">Manufacturing · UPF, CPF &amp; Tideman Marine</span></div><div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));gap:16px"><div><span class="num tnum" style="font-size:2.4rem">+300%</span><p style="font-size:.875rem">website traffic</p></div><div><span class="num tnum" style="font-size:2.4rem">+400%</span><p style="font-size:.875rem">conversions</p></div><div><span class="num tnum" style="font-size:2.4rem">100+</span><p style="font-size:.875rem">keywords #1 on Google</p></div></div></div></div>
<figure class="card k rv" style="margin:0;padding:40px;flex-direction:row;flex-wrap:wrap;gap:24px 48px;align-items:center;border-color:var(--line2);border-radius:24px"><blockquote class="bq" style="flex:1 1 420px;font-size:clamp(1.6rem,3vw,1.9rem)">“We have seen over <span class="r">10x growth.</span>”</blockquote><figcaption style="display:flex;flex-direction:column;gap:4px"><b class="w">Sarah Vanderpool</b><span class="mute">CFO, Men’s Health Boston</span></figcaption></figure>'''
    faq = [("How fast will I see results?", "Booking, text-back and review automation work in week one. Ads bring leads within days. SEO compounds over months; we’ll give you a realistic timeline for your market in the audit."),
           ("Do I have to buy everything?", "No. We start with your biggest leak. Most clients start with one stage and add the rest once it pays for itself."),
           ("Will the AI sound like a robot?", "We train it on your services, prices, service area and tone, in English and Spanish. It books, answers FAQs and hands off to you when a human is needed."),
           ("Do you build online stores?", "No. We focus 100% on local and service businesses, because that’s where we get the best results.")]
    faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    cmp_rows = [("Answers leads at 11 PM", "AI chatbot + text-back", "Not their job", "You, if you’re awake"), ("Where leads live", "One CRM pipeline", "Spreadsheet export", "Your phone and DMs"),
                ("Know which ad brought the job", "Call tracking, every call", "Clicks and impressions", "Guesswork"), ("Reviews", "Requested automatically", "Extra service", "When you remember"),
                ("Who you talk to", "A strategist, in English or Spanish", "An account manager", "Whoever replies")]
    cmp_html = "".join(f'<tr><th scope="row">{a}</th><td class="us">{b}</td><td>{c}</td><td>{e}</td></tr>' for a, b, c, e in cmp_rows)
    # ---------- Epic sections ----------
    mk = f'{r}img/mark.png'
    rails = "".join(f'<div style="margin-left:{-60*i}px">' + "".join(f'<img src="img/mark.png" alt="" loading="lazy">' for _ in range(7)) + '</div>' for i in range(3))
    hero_sec = f'''<section class="hero epic"><div class="rails" aria-hidden="true">{rails}</div><div class="wrap">
<span class="badge2"><span class="ping"><i></i><i></i></span>Local growth agency · Revere, MA · Hablamos español</span>
<h1 class="xxl"><span class="ln"><span style="animation-delay:.1s">Be the business</span></span><span class="ln"><span style="animation-delay:.22s">your town can’t</span></span><span class="ln rwbox"><span class="rw" aria-label="forget.">{"".join(f'<span>{w}</span>' for w in ["forget.", "ignore.", "stop calling.", "forget."])}</span></span></h1>
<p class="lead">SEOLVIT gets local businesses found on Google, turns every click, call and message into a booked appointment, and turns happy customers into five-star fans. Contractors and real estate first.</p>
<div class="btnrow"><a class="btn" href="{link("contact", d)}">Get my free audit →</a><a class="ghost" href="{link("results", d)}">See real results</a></div>
<div class="cards3">
<div class="fc" style="animation-delay:.9s,0s"><span class="ic" style="background:#2A0A11"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#EC002A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC["cal"]}</svg></span><div><b>New booking · Thu 9:15 AM</b><small>Booked by AI at 11:42 PM</small></div></div>
<div class="fc" style="animation-delay:1.05s,.6s"><span class="ic" style="background:#1E2608"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#BBE815" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC["phone"]}</svg></span><div><b>Missed call → texted back in 8 sec</b><small>via Google Ads</small></div></div>
<div class="fc w" style="animation-delay:1.2s,1.2s"><span class="ic" style="background:#FFF4D6"><svg width="22" height="22" viewBox="0 0 24 24" fill="#FBBC04" stroke="#FBBC04" stroke-width="1" aria-hidden="true">{IC["star"]}</svg></span><div><b>New 5-star review</b><small>Requested automatically</small></div></div>
</div></div></section>'''
    leak_sec = sec(f'''<div class="stack g16" style="max-width:980px"><span class="eyebrow red">The real problem</span><h2 class="h2 rv">You don’t have a marketing problem. <span class="r">You have a leak.</span></h2></div>
<div class="rv"><div class="pipe-lab"><span>Someone needs you</span><span>Someone pays you</span></div><div class="pipe">{"".join(f'<i style="left:{x}%;animation-delay:{dl}s"></i>' for x, dl in [(18,0),(41,.5),(63,1),(84,.25)])}</div><div class="pipe-gap"></div></div>
<div class="grid c4">{leak_html}</div>''', "", "leak")
    band_sec = '<div class="tband" aria-hidden="true"><div class="trk">' + "".join('<span>FOUND &raquo; BOOKED &raquo; REMEMBERED &raquo;</span>' for _ in range(6)) + '</div></div>'
    def chips(ch, new=False):
        return '<div class="sch">' + "".join(f"<span>{c}</span>" for c in ch) + ('<span class="new">NEW</span>' if new else '') + '</div>'
    ill1 = '''<div class="ill light"><div class="q">roofer near me</div><div class="hit me"><div><b>Your Business</b><small>★ 5.0 · 128 reviews · Open now</small></div><i>#1</i></div><div class="hit">Competitor A · ★ 4.1</div><div class="hit">Competitor B · ★ 3.9</div><small class="cap">Illustration</small></div>'''
    ill2 = '''<div class="ill dark"><div class="m me">Do you do kitchen remodels in Malden?</div><div class="m bot">Yes! Free estimate Thursday 9:15 AM or Friday 4 PM?</div><div class="m me">Thursday</div><div class="m ok">✓ Booked · Thu 9:15 AM</div></div>'''
    ill3 = '''<div class="ill light rv"><b style="font-size:.9375rem">New Google reviews per month</b><div class="bars">''' + "".join(f'<i style="height:{h}%;background:{"#EC002A" if i==5 else "#E4E4E7"};transition-delay:{i*90}ms"></i>' for i, h in enumerate([18, 26, 34, 52, 70, 96])) + '''</div><small class="cap" style="color:#52525B">Illustration</small></div>'''
    ill4 = '<div class="ill dark">' + "".join(f'<div class="agent"><div><i></i>{n}</div><b>RUNNING</b></div>' for n in ["Voice agent", "Chatbot", "Follow-up agent", "Review agent"]) + '<small class="cap" style="color:#8A8A93">Illustration</small></div>'
    def scard(cls, n, t, tag, p, ch, ill, href, new=False):
        return f'<a class="scard {cls}" href="{href}"><div class="sl"><span class="n">{n}</span><h3>{t}</h3><p style="font-family:var(--fh);font-weight:700;font-size:1.25rem">{tag}</p><p>{p}</p>{chips(ch, new)}<span style="font-weight:700;font-size:1.0625rem">Explore →</span></div>{ill}</a>'
    stack_sec = sec(f'''<div class="stack g16" style="max-width:900px"><span class="eyebrow">The SEOLVIT Growth Marketing System</span><h2 class="h2 rv">One system. <span class="r">Four wins.</span></h2><p class="lead">Stop buying disconnected services. Build one system where every piece feeds the next.</p></div>
<div class="stkset">
{scard("s1","01","Get found","Show up when your town searches.","Local SEO, Google Ads and AI search put you in front of people who are ready to buy, right now.",["Local SEO","Google Ads","AI Search","Social Media"],ill1,link("services",d,"#found"))}
{scard("s2","02","Get booked","Turn every visit into an appointment.","A website, chatbot and CRM that answer at 11 PM, text back missed calls and book the job.",["Website","Chatbot","CRM","Call tracking"],ill2,link("services",d,"#booked"))}
{scard("s3","03","Get remembered","Become the name people recommend.","Automatic review requests, email and SMS follow-ups and a brand that stays top of mind.",["Reviews","Email &amp; SMS","Branding"],ill3,link("services",d,"#remembered"))}
{scard("s4","04","Automate it","Let AI do the repetitive work.","Voice agents, chatbots and automations that connect your tools and give your team its time back.",["Voice agents","Chatbots","Automations"],ill4,link("services",d,"#ai"),True)}
</div>''', "", "system")
    ba_sec = sec(f'''<div class="stack g16" style="max-width:900px"><span class="eyebrow red">Same business</span><h2 class="h2 rv">Drag to see <span class="r">your Monday.</span></h2></div>
<div class="bacmp rv" id="bacmp"><div class="lyr lb"><span class="hd">BEFORE</span>{"".join(f"<span>{x}</span>" for x in rows_before)}</div><div class="lyr la"><span class="hd">AFTER</span>{"".join(f"<span>{x}</span>" for x in rows_after)}</div><div class="bar"></div><span class="cap" aria-hidden="true">&larr; Drag to compare &rarr;</span><input type="range" id="ba" min="4" max="96" value="50" aria-label="Drag to compare before and after"></div>''', "alt", "monday")
    stat_html2 = "".join(f'<div class="card k rv" style="padding:28px;gap:6px"><span class="num tnum" style="font-size:clamp(2.6rem,5vw,3.75rem);color:{"var(--red)" if h else "#fff"}" data-count="{c}" data-pre="{pre}" data-suf="{suf}">{n}</span><span class="w" style="font-weight:600">{l}</span></div>' for (n, l, h), (c, pre, suf) in zip(stats, [(180, "$", "M+"), (500, "", "+"), (8, "", "+"), (1, "", "M+")]))
    bigq = '<figure class="rv" style="margin:0;display:flex;flex-direction:column;gap:20px;padding:clamp(24px,5vw,56px) 0"><blockquote class="xl" style="margin:0">“We have seen over <span class="r">10x growth.</span>”</blockquote><figcaption style="display:flex;flex-direction:column;gap:4px"><b class="w">Sarah Vanderpool</b><span class="mute">CFO, Men’s Health Boston</span></figcaption></figure>'
    pts = [("You own everything", "Your website, your domain, your ad accounts, your customer list. Always yours."), ("Reports in plain English (or Spanish)", "Leads, booked jobs, cost per lead. No 40-page PDFs nobody reads."),
           ("If something isn’t working, you hear it from us first", "We cut what doesn’t pay and double down on what does."), ("You talk to strategists, not a ticket system", "A local team in Revere that picks up the phone.")]
    bluff_sec = sec(f'''<div class="stack g24"><span class="eyebrow red">Zero bluff</span><h2 class="h2 rv">We don’t sell buzzwords.</h2><div class="strk rv">{"".join(f"<span class=stkw>{w}</span>" for w in ["Skyrocket", "Synergy", "Guaranteed #1", "Viral", "Impressions"])}</div><p class="bluff-p rv" style="max-width:980px">We sell calls, bookings, reviews and revenue. <span class="r">And we show you every one of them.</span></p></div>
<div class="pts rv">{"".join(f'<div><img src="img/mark.png" alt=""><div><b>{a}</b><span>{b}</span></div></div>' for a, b in pts)}</div>''', "alt", "bluff")
    mega_sec = f'''<section class="mega"><img class="m1" src="img/mark.png" alt="" aria-hidden="true"><img class="m2" src="img/mark.png" alt="" aria-hidden="true"><div class="wrap" style="display:flex;flex-direction:column;gap:32px;align-items:flex-start"><h2 class="rv">Find your leaks. <span style="color:#070708">Free.</span></h2><p>In a 30-minute growth audit we look at your Google visibility, website, reviews and follow-up, and show you exactly where customers are slipping away. No pitch deck. No pressure.</p><div class="btnrow" style="align-items:center;gap:24px"><a class="btn-dark" href="{link("contact", d)}">Book my free audit →</a><a class="tl" href="tel:{TEL}">or call {PHONE}</a></div></div></section>'''
    body = f'''
{hero_sec}
{marquee(d)}
{leak_sec}
{band_sec}
{stack_sec}
{ba_sec}
{sec(f'<div class="row end"><div class="stack g16" style="max-width:760px"><span class="eyebrow">Receipts, not promises</span><h2 class="h2 rv">Real clients. Real numbers.</h2></div><a class="ghost" href="{link("results", d)}">Read the full case studies →</a></div><div class="grid c4">{stat_html2}</div>{bigq}{juan}{potros}', "alt", "proof")}
{sec(f'<div class="row end"><div class="stack g16" style="max-width:760px"><span class="eyebrow">Recent work</span><h2 class="h2">Websites that <span class="r">make the phone ring.</span></h2></div><p class="body" style="max-width:360px;font-size:1rem">Our website design won Gold at the 2024 dotCOMM Awards. Here’s what we build for contractors and local businesses.</p></div><div class="grid c3">{work_html}</div>', "", "work")}
{bluff_sec}
{sec(f'<h2 class="h2 rv" style="max-width:820px">Local businesses. <span class="r">Contractors and real estate first.</span></h2><div class="grid c2"><a class="work rv" href="{link("results", d)}" style="position:relative;aspect-ratio:16/11;border-radius:26px;border-color:var(--line)"><img src="img/contractors-boston.webp" alt="Contractors renovating a home porch in Greater Boston" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:30% 50%"><div style="position:relative;margin-top:auto;width:100%;padding:26px 28px;display:flex;justify-content:space-between;align-items:center;gap:16px;background:rgba(7,7,8,.85)"><div class="stack g8" style="gap:4px"><span class="l" style="font-size:.75rem;font-weight:700;letter-spacing:.12em">OUR SPECIALTY</span><span style="font-family:var(--fh);font-weight:800;font-size:1.75rem;color:#fff">Contractors &amp; construction</span></div><img src="img/mark.png" alt="" aria-hidden="true" style="width:28px;height:auto"></div></a><a class="work rv" href="{link("results", d)}" style="position:relative;aspect-ratio:16/11;border-radius:26px;border-color:var(--line)"><img src="img/real-estate-boston.webp" alt="Home for sale in Greater Boston at golden hour" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 50%"><div style="position:relative;margin-top:auto;width:100%;padding:26px 28px;display:flex;justify-content:space-between;align-items:center;gap:16px;background:rgba(7,7,8,.85)"><div class="stack g8" style="gap:4px"><span class="l" style="font-size:.75rem;font-weight:700;letter-spacing:.12em">OUR SPECIALTY</span><span style="font-family:var(--fh);font-weight:800;font-size:1.75rem;color:#fff">Real estate</span></div><img src="img/mark.png" alt="" aria-hidden="true" style="width:28px;height:auto"></div></a></div><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><span class="w" style="font-weight:600;margin-right:6px">We also consult for:</span>{"".join(f"<span class=pill style=font-weight:400>{x}</span>" for x in ["Manufacturing","B2B","Restaurants","Health &amp; wellness","Personal brands","Professional services","and more"])}</div>')}
{sec(f'<div class="row top" style="gap:56px"><div class="fx1 stack g16" style="flex-basis:380px"><h2 class="h2 s">Straight answers.</h2><p class="body">Didn’t see yours? Call us. A human picks up.</p><a href="tel:{TEL}" style="font-family:var(--fh);font-weight:700;font-size:1.5rem;text-decoration:none">{PHONE}</a></div><div class="fx2" style="flex-basis:560px;border-top:1px solid var(--line)">{faq_html}</div></div>', "alt")}
<section class="sec gold-sec"><div class="wrap"><div class="grid c2" style="gap:56px;align-items:center"><div class="stack g24 rv"><span class="eyebrow gold">Award-winning agency</span><h2 class="h2" style="font-size:clamp(2.1rem,4.4vw,3.4rem)">Gold winner. <span class="gd">dotCOMM Awards 2024.</span></h2><p class="body" style="font-size:1.125rem">Recognized for Website Creativity and Design with “The SEOLVIT Journey.” The same team that won it builds your website.</p><div class="chips"><span class="pill gold">2024 Gold Winner</span><span class="pill">Website Creativity &amp; Design</span></div><a class="btn" style="align-self:flex-start" href="{link("contact", d)}">Get an award-winning website →</a></div><div class="photo-fx gold rv" style="aspect-ratio:1400/788"><img src="img/award-dotcomm.webp" alt="SEOLVIT dotCOMM Awards 2024 Gold Winner trophy, Website Creativity and Design" loading="lazy" width="1400" height="788"></div></div></div></section>
{sec(f'<div class="row end"><div class="stack g16" style="max-width:760px"><span class="eyebrow">The team behind the numbers</span><h2 class="h2 s rv">Real people in Revere, MA. <span class="r">Not a ticket system.</span></h2></div><p class="body" style="max-width:400px;font-size:1.0625rem">Strategists, designers, ad specialists and automation experts who answer the phone, in English or Spanish.</p></div><div class="photo-fx rv" style="position:relative;aspect-ratio:1344/756"><img src="img/team-revere.webp" alt="The SEOLVIT marketing team in Revere, MA" loading="lazy" width="1344" height="756"><div style="position:absolute;left:0;right:0;bottom:0;padding:28px 32px;background:linear-gradient(to top,rgba(7,7,8,.85),rgba(7,7,8,0));display:flex;flex-wrap:wrap;gap:10px"><span class="pill" style="background:rgba(255,255,255,.12);border:0;color:#fff;backdrop-filter:blur(8px)">Hablamos español</span><span class="pill" style="background:rgba(255,255,255,.12);border:0;color:#fff;backdrop-filter:blur(8px)">dotCOMM Gold 2024</span><span class="pill" style="background:var(--red);border:0;color:#fff">$180M+ in client results</span></div></div>', "", "team")}
{mega_sec}
'''
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    org = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "SEOLVIT", "url": "https://seolvit.com/", "telephone": PHONE, "email": MAIL,
           "description": "Local growth agency in Revere, MA. SEO, websites, ads, CRM and AI automation for contractors and local businesses.",
           "address": {"@type": "PostalAddress", "addressLocality": "Revere", "addressRegion": "MA", "addressCountry": "US"}, "knowsLanguage": ["en", "es"],
           "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": "1"}}
    org.pop("aggregateRating")  # rating count not verified; add real count at launch
    write("", page(d, "home", "SEOLVIT | Local growth agency in Revere, MA: get found, booked and remembered",
                   "SEOLVIT gets local businesses found on Google, turns clicks into booked appointments and customers into five-star fans. Revere, MA. English and Spanish.", body, [org, faqld]))

# ====================================================================
# SERVICES
# ====================================================================
def svc_card(k, t, d_, href=None, lime=False, d=1):
    if not href and SVC_SLUG.get(t): href = rel(d) + SVC_SLUG[t] + "/"
    h = href or link("contact", d)
    more = "" if lime else f'<span class="more">{"Learn more" if href else "Get a quote"} →</span>'
    return f'<a class="card sm rv" href="{h}">{ico(k, lime)}<span class="h3" style="font-size:1.3rem">{t}</span><p>{d_}</p>{more}</a>'

def services():
    d = 1
    found = [("pin", "Local SEO", "Be discovered by customers near you.", link("seo", d)), ("code", "Technical SEO", "Build a stronger search foundation.", None), ("spark", "AI Search", "Stay visible in the future of search.", None),
             ("search", "SEO Audits", "Discover your biggest opportunities.", None), ("target", "Google Ads", "Reach customers ready to buy.", None), ("mega", "Meta Ads", "Generate demand for your services.", None),
             ("share", "Social Media", "Get discovered where your customers spend their time.", None), ("truck", "Vehicle Branding", "Your truck is your billboard. We make it unforgettable.", None), ("pen", "Content Writing", "Build authority and attract customers.", None)]
    booked = [("screen", "Website Design", "A website that works as hard as you do."), ("funnel", "Sales Funnels", "Get more value from your marketing investment."), ("kanban", "CRM &amp; Pipeline", "Never lose track of a potential customer."),
              ("cal", "Online Booking", "Less back-and-forth. More booked appointments."), ("loop", "Lead Nurturing", "Convert more of the opportunities you already have."), ("phone", "Call Tracking", "Know where your opportunities come from.")]
    rem = [("gem", "Branding", "Stand out instead of competing on price alone."), ("user", "Personal Branding", "Build trust before the first conversation."), ("share", "Social Media", "Stay relevant and top of mind."),
           ("camera", "Photo &amp; Video", "Let customers see the quality behind your brand."), ("mail", "Email &amp; SMS", "Generate more value from your existing customers."), ("star", "Reputation", "Earn the trust that turns prospects into customers.")]
    ai = [("mic", "AI Voice Agents", "Answer calls, qualify inquiries and book appointments, even after hours.", None), ("bot", "Custom AI Agents", "AI built around your processes, from proposals to reporting.", None),
          ("chat", "AI Chatbots", "Instant, bilingual assistance on your website and channels.", link("chatbot", d)), ("trend", "AI Sales Agents", "Engage prospects, qualify opportunities and support follow-up.", None),
          ("bolt", "Business Automation", "Connect your CRM, calendars and tools to cut manual work.", None), ("bars", "Intelligent Reporting", "Bring your data together to make better decisions.", None)]
    def block(sid, num, tag, title, accent, intro, cards, cls=""):
        return sec(f'<div class="row end"><div class="stack g12 fx2"><span class="eyebrow red">{num} / {tag}</span><h2 class="h2 rv">{title} <span class="r">{accent}</span></h2></div><p class="body" style="flex:0 1 400px;font-size:1.0625rem">{intro}</p></div><div class="grid c3">{cards}</div>', cls, sid)
    fc = "".join(svc_card(k, t, s, h, d=d) for k, t, s, h in found)
    bc = "".join(svc_card(k, t, s, d=d) for k, t, s in booked)
    rc = "".join(svc_card(k, t, s, d=d) for k, t, s in rem)
    ac = "".join(svc_card(k, t, s, h, True, d) for k, t, s, h in ai)
    plans = [("Launch", "Build your digital foundation.", "$1,997", "/project", ""), ("Growth", "Build a consistent customer acquisition system.", "$1,497", "/month", "hot"),
             ("Scale", "Get comprehensive marketing, strategic support and advanced automation.", "$3,997", "/month", ""), ("AI &amp; Automation", "Custom intelligent solutions for your business.", "$997", "", "ai")]
    pl = "".join(f'<div class="plan rv" style="padding:30px;gap:14px;border-radius:24px;{"border:2px solid var(--red);background:var(--bg)" if c=="hot" else ("border-color:var(--lime)" if c=="ai" else "")}"><span class="tier" style="font-size:1.625rem">{t}</span><p class="mute" style="font-size:1rem;line-height:1.5">{s}</p><div class="price" style="margin-top:auto;padding-top:16px"><small>Starting at</small><div><b style="font-size:2.4rem;{"color:var(--lime)" if c=="ai" else ""}">{p}</b><span style="font-size:.95rem">{u}</span></div></div></div>' for t, s, p, u, c in plans)
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap stack g24" style="align-items:flex-start">
<span class="eyebrow rv">Our Services</span>
<h1 class="h1 rv" style="max-width:1040px">Everything your business needs to grow. <em>Nothing it doesn’t.</em></h1>
<p class="lead rv" style="max-width:780px;color:#E4E4E7">From building a brand that stands out to attracting customers and automating your operations, we bring together strategy, creativity, technology and AI to help your business reach its next level.</p>
<p class="body rv" style="max-width:720px;font-size:1.125rem">Choose an individual service or let us build a complete growth system around your business.</p>
<div class="btnrow rv"><a class="ghost" style="padding:11px 18px;min-height:44px;font-size:.95rem" href="#found">Get Found</a><a class="ghost" style="padding:11px 18px;min-height:44px;font-size:.95rem" href="#booked">Get Booked</a><a class="ghost" style="padding:11px 18px;min-height:44px;font-size:.95rem" href="#remembered">Get Remembered</a><a class="ghost" style="padding:11px 18px;min-height:44px;font-size:.95rem;border-color:var(--lime);color:var(--lime)" href="#ai">AI &amp; Automation</a></div></div></section>
{block("found", "01", "Visibility", "Get Found.", "Be visible where it matters most.", "Your next customer is already looking for what you offer. Let’s make sure they find you.", fc, "alt")}
{block("booked", "02", "Conversion", "Get Booked.", "Turn interest into business.", "Getting attention is only half the battle. We build the systems that help turn that attention into paying customers.", bc)}
{block("remembered", "03", "Brand &amp; Loyalty", "Get Remembered.", "Become the brand people recommend.", "Getting a customer is important. Becoming their first choice is even more powerful.", rc, "alt")}
<section class="sec" id="ai"><div class="wrap"><div class="aibox stack g32">
<div class="row end"><div class="stack g12 fx2"><span class="eyebrow" style="font-weight:700;letter-spacing:.14em">04 / Intelligent Operations</span><h2 class="h2 rv">AI &amp; Automation. <span class="l">More efficiency. Less manual work. Smarter growth.</span></h2></div>
<div class="stack g12" style="flex:0 1 420px"><p class="body" style="color:var(--soft)">Your team shouldn’t spend its time on tasks that technology can handle.</p><p class="body">We design and implement AI agents and intelligent automations that support your operations, connect your existing systems and give your team more time to focus on what matters.</p></div></div>
<div class="grid c3">{ac}</div>
<div class="row end" style="border-top:1px solid var(--line);padding-top:28px"><span class="h3" style="font-size:1.1875rem;flex:1 1 420px">Built around your business. Integrated with your systems. Designed with human oversight.</span><a class="btn-lime" href="{link("chatbot", d)}">Explore AI Solutions →</a></div></div></div></section>
{sec('<div class="row" style="gap:48px"><h2 class="h2 s fx1" style="font-size:clamp(1.9rem,3.6vw,3rem)">Built for <span class="r">service-based businesses.</span></h2><p class="lead fx1">We specialize in helping contractors, real estate professionals and local service businesses build stronger brands, attract customers and grow smarter.</p></div>', "alt")}
{sec(f'<div class="stack g24" style="align-items:center;text-align:center"><span class="eyebrow">Better Together</span><h2 class="h2 rv" style="font-size:clamp(2.1rem,4.8vw,3.75rem);max-width:1040px">You don’t need more marketing services. <em>You need the right ones working together.</em></h2><p class="lead" style="max-width:760px">Individual services solve problems. Connected systems drive growth. Every service we offer has a purpose. But when the right services work together, they can create something much more powerful.</p><p class="body" style="max-width:760px;font-size:1.1875rem">The SEOLVIT Growth Marketing System connects marketing, technology and AI into one strategy designed around your business goals.</p><span style="font-family:var(--fh);font-weight:800;font-size:1.5rem;color:#fff">Get found. <span class="r">Get booked.</span> Get remembered.</span><a class="btn" href="{link("system", d)}">Discover Our Growth Marketing System →</a></div>')}
{sec(f'<div class="row end"><h2 class="h2 rv fx2">The right solution for <span class="r">your next chapter.</span></h2><p class="body" style="flex:0 1 420px;font-size:1.0625rem">Whether you need a single service or a complete growth strategy, we offer flexible solutions designed around your goals.</p></div><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))">{pl}</div><div class="row end"><p class="mute" style="font-size:.95rem">Final pricing and scope are customized to your business needs.</p><a class="btn" href="{link("pricing", d)}">Explore Plans &amp; Pricing →</a></div>', "alt")}
{cta(d, "Not sure what your business needs?", "Let’s identify where you’re missing opportunities, what’s holding back your growth and where your investment can make the greatest impact.", "Get My Free Growth Audit →", kicker="You don’t need every service. You need the right ones.")}'''
    write(ROUTES["services"], page(d, "services", "Services | SEOLVIT: SEO, websites, ads, CRM and AI automation",
          "Everything your local business needs to grow: Local SEO, websites, ads, CRM, branding and AI automation, built by a bilingual team in Revere, MA.", body))

# ====================================================================
# GROWTH SYSTEM
# ====================================================================
def system():
    d = 1
    cols = [("01", "Get Found.", "Be there when your customers are looking for you.", "Increase your visibility, reach the right audience and position your business where buying decisions happen.", ["Local SEO", "Technical SEO", "AI Search", "SEO Audits", "Google Ads", "Meta Ads", "Social Media", "Vehicle Branding", "Content Writing"], "More visibility. More qualified opportunities.", "Explore Visibility Solutions →", "found"),
            ("02", "Get Booked.", "Turn attention into actual business.", "Make it easier for potential customers to trust you, contact you and take the next step, without letting valuable opportunities slip away.", ["Website Design", "Sales Funnels", "CRM &amp; Pipeline", "Online Booking", "Lead Nurturing", "Call Tracking"], "More inquiries. More appointments. More customers.", "Explore Conversion Solutions →", "booked"),
            ("03", "Get Remembered.", "Become the business people come back to and recommend.", "Build a recognizable brand, strengthen customer relationships and turn satisfied customers into your biggest advocates.", ["Branding", "Personal Branding", "Social Media", "Photo &amp; Video", "Email &amp; SMS", "Reputation"], "Stronger recognition. Repeat business. More referrals.", "Explore Brand Solutions →", "remembered")]
    ch = "".join(f'<div class="card rv" style="padding:36px;border-radius:26px;gap:18px"><span class="num" style="font-size:3.5rem">{n}</span><h3 style="font-weight:800;font-size:2.125rem;letter-spacing:-.02em;color:#fff">{t}</h3><p style="font-family:var(--fh);font-weight:600;font-size:1.1875rem;line-height:1.35;color:#fff">{s}</p><p>{p}</p><div class="chips">{"".join(f"<span class=\"chip o\">{c}</span>" for c in chips)}</div><div style="margin-top:auto;border-top:1px solid var(--line);padding-top:18px;display:flex;flex-direction:column;gap:6px"><span class="l" style="font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase">The goal</span><span class="w" style="font-size:1.0625rem;font-weight:600;line-height:1.45">{g}</span></div><a href="{link("services", d, "#"+a)}" class="r" style="font-weight:700;text-decoration:none">{cta_}</a></div>' for n, t, s, p, chips, g, cta_, a in cols)
    tl = [("10:42 PM", "She finds your business.", "She searches for a remodeling contractor on Google and discovers your company through your optimized online presence or an advertising campaign.", ""),
          ("10:43 PM", "Your website earns her trust.", "She explores your previous projects, reads your customer reviews and decides to learn more.", ""),
          ("10:45 PM", "Your AI agent starts the conversation.", "It answers her questions, collects project details and helps her schedule an estimate, even though your team is off the clock.", ""),
          ("7:00 AM", "Your next opportunity is waiting.", "Her information, conversation and appointment are organized in your CRM. Your team knows exactly what to do next.", ""),
          ("A few days later", "Your system follows up.", "If she hasn’t made a decision, automated follow-ups keep the conversation going.", "g"),
          ("Project completed", "Your reputation grows.", "She receives an automated review request, helping future customers discover and trust your business.", "g"),
          ("Months later", "Your brand stays top of mind.", "Through ongoing communication, she remembers your business when she needs another project or someone asks for a recommendation.", "g")]
    tlh = "".join(f'<div class="{g} rv"><span class="when">{w}</span><div><h3>{t}</h3><p>{p}</p></div></div>' for w, t, p, g in tl)
    bars = [("Visibility", "How people discover your business", 100), ("Opportunities", "Which channels bring in leads", 68), ("Appointments", "Leads that turn into booked calls", 44), ("Customers", "Booked calls that become revenue", 28)]
    bh = "".join(f'<div class="stack g8"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><span style="font-family:var(--fh);font-weight:700;color:#fff">{a}</span><span class="mute" style="font-size:.875rem">{b}</span></div><div style="height:14px;border-radius:99px;background:#1E1E22"><div style="height:100%;width:{w}%;border-radius:99px;background:linear-gradient(90deg,#EC002A,#FF4D6A)"></div></div></div>' for a, b, w in bars)
    lv = [("Launch", "Build your digital foundation.", "For businesses ready to establish credibility, strengthen their online presence and capture more opportunities.", "$1,997", "/project", "Explore Launch →", ""),
          ("Growth", "Build a customer acquisition system.", "For established businesses ready to generate more opportunities and stop relying solely on referrals.", "$1,497", "/month", "Explore Growth →", "hot"),
          ("Scale", "Build your competitive advantage.", "For ambitious businesses looking for comprehensive marketing, advanced automation and strategic support to expand their market presence.", "$3,997", "/month", "Explore Scale →", "")]
    lh = "".join(f'<div class="plan rv{" hot" if c else ""}" style="padding:34px;gap:16px"><span class="tier" style="font-size:2rem">{t}</span><span class="r" style="font-family:var(--fh);font-weight:600;font-size:1.125rem">{s}</span><p class="mute" style="line-height:1.6">{p}</p><div class="price" style="margin-top:auto"><small>Starting at</small><div><b style="font-size:2.75rem">{pr}</b><span>{u}</span></div></div><a class="{"btn" if c else "ghost"}" href="{link("pricing", d)}" style="font-weight:700">{b}</a></div>' for t, s, p, pr, u, b, c in lv)
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap stack g24" style="align-items:flex-start">
<span class="eyebrow rv">The SEOLVIT Growth Marketing System</span>
<h1 class="h1 rv" style="max-width:1080px">Stop chasing customers. <em>Start building a business that attracts them.</em></h1>
<p class="lead rv" style="max-width:760px;color:#E4E4E7;font-size:1.3rem">One connected system designed to help your business get found, turn opportunities into customers and become the brand people remember.</p>
<p class="body rv" style="max-width:720px;font-size:1.125rem">We bring together marketing, technology and artificial intelligence to make every stage of your customer journey work better.</p>
<div class="btnrow rv"><a class="btn" href="{link("contact", d)}">Discover Your Growth Opportunities →</a><a class="ghost" href="{link("pricing", d)}">Explore Our Plans</a></div></div></section>
{sec('<div class="row top" style="gap:56px"><h2 class="h2 s fx2" style="font-size:clamp(1.9rem,3.8vw,3.25rem)">Great marketing isn’t one thing. <span class="r">It’s everything working together.</span></h2><div class="fx1 stack g20"><p class="lead">A beautiful website means little if nobody finds it. More leads won’t help if nobody follows up. And happy customers are a missed opportunity if they never hear from you again.</p><p class="w" style="font-size:1.1875rem;line-height:1.65;font-weight:600">That’s why we don’t just deliver individual marketing services. We build connected systems that help businesses grow.</p></div></div>', "alt")}
{sec(f'<h2 class="h2 s rv" style="font-size:clamp(1.9rem,3.8vw,3.25rem)">One system. <span class="r">Three powerful outcomes.</span></h2><div class="grid c3f">{ch}</div>')}
{sec(f'<div class="stack g16" style="max-width:780px"><h2 class="h2 s rv" style="font-size:clamp(1.9rem,3.8vw,3.25rem)">See what happens when <span class="r">everything works together.</span></h2><p class="body" style="font-size:1.125rem">Imagine you own a remodeling company. A potential customer is looking for someone to renovate her bathroom.</p></div><div class="timeline">{tlh}</div><p class="rv" style="font-family:var(--fh);font-weight:700;font-size:clamp(1.4rem,2.6vw,1.75rem);line-height:1.3;color:#fff;max-width:860px;border-left:4px solid var(--red);padding-left:24px">That’s the difference between having marketing services and having <span class="r">a marketing system.</span></p>', "alt")}
<section class="sec"><div class="wrap"><div class="aibox row rv" style="gap:48px"><div class="fx2 stack g20"><span class="eyebrow">Powered by AI &amp; Automation</span><h2 class="h2 s" style="font-size:clamp(1.9rem,3.6vw,3rem)">Your business can do more <span class="l">without you doing everything.</span></h2><p class="body" style="font-size:1.125rem;color:var(--soft)">Imagine having a system that answers inquiries, qualifies prospects, schedules appointments and follows up with customers while your team focuses on delivering exceptional work.</p><p class="body" style="font-size:1.125rem;color:var(--soft)">We build AI-powered solutions that integrate with your business and support your existing processes.</p></div>
<div class="fx1 stack g20" style="flex-basis:380px"><div class="stack g8" style="gap:10px">{"".join(f"<div class=tick>{x}</div>" for x in ["AI Voice Agents","Custom AI Agents","AI Chatbots","AI Sales Agents","Business Automation","Intelligent Reporting"])}</div><p class="mute" style="font-size:.95rem">Available as part of your growth strategy or as a standalone solution.</p><a class="btn-lime" style="align-self:flex-start" href="{link("services", d, "#ai")}">Explore AI &amp; Automation →</a></div></div></div></section>
{sec(f'<div class="row" style="gap:56px"><div class="fx1 stack g20" style="flex-basis:520px"><h2 class="h2 s" style="font-size:clamp(1.9rem,3.8vw,3.25rem)">Know what’s working. <span class="r">Know where to grow.</span></h2><p class="w" style="font-size:1.1875rem;font-weight:600">Marketing shouldn’t leave you wondering where your money went.</p><p class="body">Our reporting and analytics help you understand how people discover your business, which channels generate opportunities and how those opportunities move through your sales process.</p><p class="body">From visibility to conversion, we use data to make better decisions and continuously improve your strategy.</p><p class="l" style="font-family:var(--fh);font-weight:800;font-size:1.375rem">Less guessing. Better decisions. Smarter growth.</p></div><div class="fx1 card k rv" style="flex-basis:440px;padding:32px;border-radius:24px;gap:22px"><span style="font-family:var(--fh);font-weight:600;color:#fff">Your customer journey, from visibility to conversion</span>{bh}<span class="mute" style="font-size:.75rem">Illustration. Your real data appears in your reporting dashboard.</span></div></div>', "alt")}
{sec(f'<div class="stack g12" style="max-width:780px"><h2 class="h2 s rv" style="font-size:clamp(1.9rem,3.8vw,3.25rem)">Start where you are. <span class="r">Grow where you want to go.</span></h2><p class="body" style="font-size:1.125rem">Every business is at a different stage. Choose the level of support that makes sense for yours.</p></div><div class="grid c3f">{lh}</div><div class="row end"><p class="mute">All solutions are customized to your business goals, needs and growth opportunities.</p><a class="ghost" href="{link("pricing", d)}">Compare Plans &amp; Pricing →</a></div>')}
{cta(d, "You’ve worked too hard to leave your growth to chance.", "Let’s find out where your business is missing opportunities and build a system designed to help you capture them.", "Get My Free Growth Audit →", kicker="Get found. Get booked. Get remembered.")}'''
    write(ROUTES["system"], page(d, "system", "Growth Marketing System | SEOLVIT: get found, booked and remembered",
          "One connected system that helps your business get found on Google, turn opportunities into customers and become the brand people remember.", body))

# ====================================================================
# LOCAL SEO (service template, keeps /search-engine-optimization/)
# ====================================================================
def seo():
    d = 1
    inc = [("Google Business Profile", "Optimized categories, services, photos and weekly posts."), ("City &amp; service pages", "One page for every service and every town you serve."),
           ("Citations &amp; local links", "Consistent listings and real local mentions. No spam links."), ("Technical fixes", "Speed, schema, indexing and mobile, handled."),
           ("AI search visibility", "Content structured so ChatGPT and Google AI answers mention you."), ("Monthly ranking report", "Where you rank, calls from search, and what we do next.")]
    ih = "".join(f'<div class="card k rv sm" style="gap:8px;border-radius:18px;padding:24px"><span class="w" style="font-weight:600;font-size:1.125rem">{a}</span><p style="font-size:.95rem">{b}</p></div>' for a, b in inc)
    ph = [("WEEK 1", "Audit &amp; plan", "We map your rankings, competitors and the keywords that bring paying jobs.", ""), ("DAYS 7 TO 30", "Fix the foundation", "Profile, technical fixes, tracking and the first service pages go live.", ""),
          ("DAYS 30 TO 90", "Build authority", "City pages, content, local links and reviews start moving you up.", ""), ("ONGOING", "Defend &amp; grow", "We protect your spots and expand to new services and towns.", "g")]
    phh = "".join(f'<div class="tcols {g} rv"><small>{a}</small><h3>{b}</h3><p>{c}</p></div>' for a, b, c, g in ph)
    proof = [("+300%", "website traffic"), ("+87.8%", "Google profile views in 3 months"), ("500+", "website form submissions"), ("+560%", "page views vs. old site")]
    pr = "".join(f'<div class="card k rv" style="gap:4px;padding:24px;border-radius:18px"><span class="w tnum" style="font-family:var(--fh);font-weight:800;font-size:2.25rem">{a}</span><span class="mute" style="font-size:.875rem">{b}</span></div>' for a, b in proof)
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap"><div class="row" style="gap:56px"><div class="fx2 stack g24" style="flex-basis:560px">
<nav class="crumb" aria-label="Breadcrumb"><a href="{link("services", d)}">Services</a> / Get found / <span class="w">Local SEO</span></nav>
<h1 class="h1 m rv">Get into the <em>top 3</em> when your town searches.</h1>
<p class="lead rv" style="max-width:560px">Most clicks for “near me” searches go to the three businesses in Google’s map pack. Our Local SEO is built to get you there and keep you there.</p>
<div class="btnrow rv"><a class="btn" href="{link("contact", d)}">Check my rankings free →</a><a class="ghost" href="{link("results", d)}">SEO results</a></div></div>
<div class="fx1 serp rv" style="flex-basis:420px" role="img" aria-label="Illustration of a Google map pack with your business ranked number one"><div class="q">kitchen remodeler near me</div><div class="map">Map · Revere, MA</div>
<div class="it me"><div><b>Your Business</b><small>★★★★★ 4.9 · Open 24/7 · Book online</small></div><span class="rk">#1</span></div>
<div class="it"><div><b>Competitor A</b><small>★★★★☆ 4.2 · Closes 5 PM</small></div></div><div class="it"><div><b>Competitor B</b><small>★★★★☆ 4.0 · Closes 6 PM</small></div></div><small style="font-size:.75rem;color:#52525B">Illustration of a Google map pack</small></div></div></div></section>
{sec(f'<div class="row top" style="gap:56px"><div class="fx1 stack g16" style="flex-basis:380px"><h2 class="h2 s">What’s included</h2><p class="body">Everything Google looks at to decide who shows up first, done for you every month.</p></div><div class="fx2 grid" style="flex-basis:600px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px">{ih}</div></div>', "alt")}
{sec(f'<h2 class="h2 s rv">Your first 90 days</h2><div class="grid c4" style="gap:18px">{phh}</div>')}
{sec(f'<div class="row" style="gap:40px"><div class="fx1 stack g8" style="flex-basis:420px;gap:10px"><span class="eyebrow">Proof · Real Estate Juan C</span><span class="num tnum" style="font-size:clamp(5rem,12vw,7.5rem);line-height:.9;letter-spacing:-.04em">75+</span><span style="font-family:var(--fh);font-weight:700;font-size:1.75rem;color:#fff">keywords ranked #1 on Google in 90 days</span></div><div class="fx1 grid" style="flex-basis:420px;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px">{pr}</div></div>', "alt")}
{sec('<div class="grid c2"><div class="card rv" style="padding:36px;border-radius:22px"><h3 class="h3" style="font-size:1.5rem">Great fit if you…</h3><p style="line-height:1.8;color:#D4D4D8">✓ serve customers in a specific area<br>✓ get jobs from calls and estimates<br>✓ are ready to answer more leads<br>✓ want results that keep paying after the ads stop</p></div><div class="card rv" style="padding:36px;border-radius:22px"><h3 class="h3" style="font-size:1.5rem">Not a fit if you…</h3><p style="line-height:1.8">✕ need leads by Friday (start with Ads)<br>✕ sell products online only<br>✕ want “guaranteed #1”. Nobody honest can promise that.</p></div></div>')}
{cta(d, "Where do you rank today?", "We’ll show you, keyword by keyword, and who’s taking your calls.", "Get my free SEO audit →")}'''
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Local SEO", "provider": {"@type": "ProfessionalService", "name": "SEOLVIT", "telephone": PHONE},
           "areaServed": "Greater Boston, MA and the United States", "description": "Local SEO that gets local businesses into the Google map pack top 3."}
    write(ROUTES["seo"], page(d, "seo", "Local SEO | Get into Google’s top 3 | SEOLVIT, Revere MA",
          "Local SEO for contractors and local businesses: Google Business Profile, city and service pages, citations, technical fixes and monthly ranking reports.", body, [svc]))

# ====================================================================
# AI CHATBOT
# ====================================================================
def chatbot():
    d = 1
    f = [("Answers instantly", "Hours, pricing ranges, areas served, financing. No “we’ll get back to you”."), ("Qualifies the lead", "Asks the questions you’d ask, so you only drive out for real jobs."),
         ("Books on your calendar", "Real availability, with text and email reminders."), ("Speaks your customer’s language", "English or Spanish, automatically. Set up by a bilingual team."),
         ("Hands off to you", "Urgent or complex? It alerts you by text with the full conversation."), ("Logs everything in your CRM", "Every chat becomes a lead card with its source.")]
    fh = "".join(f'<div class="card k rv" style="padding:28px;border-radius:20px;gap:10px"><span class="h3" style="font-size:1.3rem">{a}</span><p>{b}</p></div>' for a, b in f)
    st = [("STEP 1", "30-minute interview", "We learn your services, prices, rules and voice.", ""), ("STEP 2", "We train &amp; connect", "Calendar, CRM and your site. You test it before launch.", ""), ("STEP 3", "Live &amp; improving", "We review conversations monthly and make it smarter.", "g")]
    sh = "".join(f'<div class="tcols {g} rv"><small>{a}</small><h3>{b}</h3><p>{c}</p></div>' for a, b, c, g in st)
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap"><div class="row" style="gap:56px"><div class="fx2 stack g24" style="flex-basis:540px">
<nav class="crumb" aria-label="Breadcrumb"><a href="{link("services", d)}">Services</a> / AI &amp; Automation / <span class="w">AI Chatbots</span></nav>
<h1 class="h1 m rv">The employee who answers at <em>11 PM.</em> In two languages.</h1>
<p class="lead rv" style="max-width:560px">Your AI chatbot knows your services, prices, service area and calendar. It answers questions, qualifies the lead and books the appointment while you’re on a job, at dinner or asleep.</p>
<a class="btn rv" style="align-self:flex-start" href="{link("contact", d)}">Get a chatbot trained on my business →</a></div>
<div class="fx1 chat rv" style="flex-basis:420px"><div class="hd"><span class="w" style="font-weight:600;font-size:.95rem"><i></i>Assistant · online now</span><div class="tg" role="group" aria-label="Language"><button type="button" data-l="en" aria-pressed="true">EN</button><button type="button" data-l="es" aria-pressed="false">ES</button></div></div>
<div class="msgs" id="msgs" aria-live="polite"></div><div style="padding:0 22px 22px;font-size:.75rem;color:#8A8A93">Example conversation · Tap EN / ES</div></div></div></div></section>
{sec(f'<h2 class="h2 s rv" style="max-width:760px">What it does that a contact form can’t</h2><div class="grid c3">{fh}</div>', "alt")}
{sec(f'<h2 class="h2 s rv">Live in about a week</h2><div class="grid c3" style="gap:18px">{sh}</div>')}
{cta(d, "Stop losing the 11 PM customer.", "Included in every plan, or add it to the site you already have.", "See pricing →", href=link("pricing", d))}'''
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "AI Chatbots", "provider": {"@type": "ProfessionalService", "name": "SEOLVIT"}, "description": "Bilingual AI chatbot that answers, qualifies leads and books appointments 24/7."}
    write(ROUTES["chatbot"], page(d, "chatbot", "AI Chatbots for local businesses | Bilingual, 24/7 | SEOLVIT",
          "A bilingual AI chatbot trained on your services, prices and calendar. It answers, qualifies the lead and books the appointment, even at 11 PM.", body, [svc]))

# ====================================================================
# RESULTS
# ====================================================================
def results():
    d = 1
    juan_kpi = [("69", "transactions in 2025 (avg. agent: ~10/yr)", True), ("75+", "keywords #1 on Google in 90 days", False), ("300+", "ad leads at under $3 each", False), ("500+", "website form submissions", False), ("40%", "email open rate (industry: 19%)", False), ("15%", "email click rate (industry: 1.7%)", False)]
    jk = "".join(f'<div class="card{"" if h else " k"}" style="padding:24px;gap:6px;border-radius:18px;{"background:var(--red);border-color:var(--red)" if h else ""}"><span style="font-family:var(--fh);font-weight:800;font-size:2.5rem;line-height:1;color:#fff" class="tnum">{n}</span><span style="font-size:.875rem;color:{"#fff" if h else "var(--mute)"};line-height:1.4">{l}</span></div>' for n, l, h in juan_kpi)
    ranks = [("#07", "Top 100 · Northeast"), ("#28", "Top 100 Agents · by volume"), ("#50", "Top 50 Agents · by buyer transactions"), ("#71", "Top 250 Agents")]
    rk = "".join(f'<div class="rank"><b>{a}</b><span>{b}</span></div>' for a, b in ranks)
    juan = f'''{sec(f"""<div class="row end" style="align-items:baseline"><h2 class="h2 s">Real Estate Juan C</h2><span class="body" style="font-size:1rem">Broad Sound Real Estate · Revere, MA · 5 years with SEOLVIT</span></div>
<div class="spot rv"><div class="ph"><img src="../img/juan-cano.webp" alt="Juan Cano, Broad Sound Real Estate, NAHREP Top 250 Latino Agents Award" loading="lazy" width="1080" height="1350"><span class="t">5 YEARS WITH SEOLVIT</span></div><div class="stack g24"><span class="eyebrow" style="font-size:.8125rem;letter-spacing:.14em">Client spotlight · Real estate</span><h3 style="font-weight:800;font-size:clamp(1.9rem,3.2vw,2.5rem);line-height:1.08;letter-spacing:-.03em;color:#fff">Juan Cano: from chasing leads to the <span class="r">NAHREP Top 250.</span></h3><p class="body">Broad Sound Real Estate · Revere, MA. For five years we’ve built his digital presence and client-acquisition system: website, local SEO, ads, social media, personal brand, content, CRM, email and automations. Today the results speak for themselves.</p><div class="kpi k3"><div class="hot"><b class="tnum">69</b><span>Transactions in 2025</span></div><div><b class="tnum">$47.2M</b><span>Sales volume in 2025</span></div><div><b class="tnum">53</b><span>Buyer-side transactions in 2025</span></div></div><div class="stack"><span class="mute" style="font-size:.8125rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;padding-bottom:8px">NAHREP Latino Agents Award rankings</span>{rk}</div></div></div>
<div class="grid c2"><div class="card k rv" style="padding:28px;border-radius:20px"><span class="r" style="font-size:.8125rem;font-weight:600;letter-spacing:.12em">THE PROBLEM</span><p style="color:#D4D4D8">Too much time chasing leads, a website that didn’t rank and no steady pipeline of buyers and sellers.</p></div><div class="card k rv" style="padding:28px;border-radius:20px"><span class="r" style="font-size:.8125rem;font-weight:600;letter-spacing:.12em">WHAT WE BUILT</span><p style="color:#D4D4D8">Personal brand, website, local SEO, ads, social media and content, plus a CRM, email and automations that follow up with every lead.</p></div></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:14px">{jk}</div>
<figure class="rv" style="margin:0;display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center"><blockquote class="bq" style="flex:1 1 520px;font-size:clamp(1.3rem,2.4vw,1.625rem);line-height:1.35">“SEOLVIT, led by Monica Tuccella, is the best thing that has happened to me. She has been with me since the beginning and has implemented so many strategies I’m grateful for, because they’ve helped me reach a lot of goals, fast.”</blockquote><figcaption class="mute"><b class="w">Juan Cano</b><br>Realtor, Broad Sound Real Estate · NAHREP Top 250</figcaption></figure>""", "alt")}'''
    potros = sec(f'''<div class="row end" style="align-items:baseline"><h2 class="h2 s">Potros Construction</h2><span class="body" style="font-size:1rem">Outdoor living · Winchester, VA</span></div>
<div class="spot rv"><div class="stack g24"><span class="eyebrow" style="font-size:.8125rem;letter-spacing:.14em">Client spotlight · Construction</span><h3 style="font-weight:800;font-size:clamp(1.9rem,3.2vw,2.5rem);line-height:1.08;letter-spacing:-.03em;color:#fff">Potros Construction: from $100K to <span class="r">$600K a month</span> in under 6 months.</h3><p class="body">Outdoor living contractor in Winchester, VA. We installed a client-acquisition system and turned Potros into a premium brand, so they stopped competing on price and started winning bigger projects. All in less than six months.</p>
<div class="kpi" style="grid-template-columns:repeat(auto-fit,minmax(190px,1fr))"><div class="hot"><span style="text-transform:uppercase;letter-spacing:.08em;font-size:.8125rem">Monthly revenue</span><b style="font-size:1.5rem"><s style="opacity:.8;font-size:1.1rem">$100K</s> → $600K</b></div><div><span style="text-transform:uppercase;letter-spacing:.08em;font-size:.8125rem">Average project size</span><b style="font-size:1.5rem"><s style="opacity:.8;font-size:1.1rem">$10-50K</s> → $50-200K+</b></div></div>
<figure class="quote"><blockquote>“I’ve worked with many marketing agencies, but SEOLVIT is without a doubt the best. They actually care about your results and want to see you win.”</blockquote><figcaption><b class="w">Hugo</b> · Owner, Potros Construction</figcaption></figure></div>
<div class="browser"><div class="bar"><i></i><i></i><i></i><span>Potros Construction</span></div><img src="../img/site-potros-construction.webp" alt="Potros Construction premium website by SEOLVIT" loading="lazy" width="1400" height="744"><span class="x6">6x revenue</span></div></div>
<div class="grid c2"><div class="card rv" style="padding:28px;border-radius:20px"><span class="r" style="font-size:.8125rem;font-weight:600;letter-spacing:.12em">THE PROBLEM</span><p style="color:#D4D4D8">Great work, but a brand that looked like every other contractor, so most jobs were small and decided on price.</p></div><div class="card rv" style="padding:28px;border-radius:20px"><span class="r" style="font-size:.8125rem;font-weight:600;letter-spacing:.12em">WHAT WE BUILT</span><p style="color:#D4D4D8">A premium brand and website, plus a client-acquisition system that brings in and follows up with higher-value projects.</p></div></div>''')
    upf_k = [("100+", "keywords #1 on Google (UPF)", True), ("+400%", "conversions (UPF)", False), ("+300%", "website traffic (UPF)", False), ("3 wks", "to page 1 for 10+ keywords (CPF)", False), ("0 to 500", "conversions for the new division", False), ("30+", "new hires from one recruiting campaign", False), ("+30%", "revenue after acquiring a customer that found them on Google", False)]
    uk = "".join(f'<div class="card{"" if h else ""}" style="padding:24px;gap:6px;border-radius:18px;{"background:var(--red);border-color:var(--red)" if h else ""}"><span style="font-family:var(--fh);font-weight:800;font-size:2.5rem;line-height:1;color:#fff" class="tnum">{n}</span><span style="font-size:.875rem;color:{"#fff" if h else "var(--mute)"};line-height:1.4">{l}</span></div>' for n, l, h in upf_k)
    upf = sec(f'''<div class="row end" style="align-items:baseline"><h2 class="h2 s">United Plastic Fabricating</h2><span class="body" style="font-size:1rem">Manufacturing · Massachusetts · UPF, CPF &amp; Tideman Marine</span></div>
<div class="grid c2"><div class="browser rv"><div class="bar"><i></i><i></i><i></i><span>United Plastic Fabricating</span></div><img src="../img/site-upf.webp" alt="United Plastic Fabricating website" loading="lazy" width="1400" height="739"></div><div class="browser rv"><div class="bar"><i></i><i></i><i></i><span>Tideman Marine</span></div><img src="../img/site-tideman.webp" alt="Tideman Marine website" loading="lazy" width="1400" height="739"></div></div>
<div class="grid c3"><div class="card rv" style="padding:28px;border-radius:20px"><span class="r" style="font-family:var(--fh);font-weight:800;font-size:.95rem;letter-spacing:.08em">01 · UPF</span><span class="h3" style="font-size:1.375rem">#1 on Google for 100+ keywords</span><p style="color:#D4D4D8">United Plastic Fabricating makes the water tanks found in 9 out of 10 fire trucks in the U.S. We put them at the top of Google for more than 100 keywords.</p></div><div class="card rv" style="padding:28px;border-radius:20px"><span class="r" style="font-family:var(--fh);font-weight:800;font-size:.95rem;letter-spacing:.08em">02 · CPF</span><span class="h3" style="font-size:1.375rem">A second division, ranked fast</span><p style="color:#D4D4D8">With UPF established, they opened CPF. We built its website and ranked it on Google too.</p></div><div class="card rv" style="padding:28px;border-radius:20px;background:var(--red);border-color:var(--red)"><span style="font-family:var(--fh);font-weight:800;font-size:.95rem;letter-spacing:.08em;color:#fff">03 · Tideman Marine</span><span class="h3" style="font-size:1.375rem">One Google lead, a third company</span><p style="color:#fff">A lead that found CPF on Google opened the door to Tideman Marine, today a leader in HDPE boats in the U.S. Also ranked by SEOLVIT.</p></div></div>
<div class="grid c2"><div class="card k rv" style="padding:28px;border-radius:20px"><span class="r" style="font-size:.8125rem;font-weight:600;letter-spacing:.12em">THE PROBLEM</span><p style="color:#D4D4D8">An established manufacturer that was hard to find online, a new division with no presence, plus a hiring crunch.</p></div><div class="card k rv" style="padding:28px;border-radius:20px"><span class="r" style="font-size:.8125rem;font-weight:600;letter-spacing:.12em">WHAT WE BUILT</span><p style="color:#D4D4D8">Websites and SEO for all three brands (UPF, CPF and Tideman Marine), plus a recruiting ad campaign.</p></div></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr));gap:14px">{uk}</div>
<figure class="rv" style="margin:0;display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center"><blockquote class="stack g16" style="margin:0;flex:1 1 620px;font-size:1.0625rem;line-height:1.65;color:#D4D4D8"><span style="font-family:var(--fh);font-weight:700;font-size:1.625rem;line-height:1.3;color:#fff">“Working with SEOLVIT has been a <span class="r">game-changer</span> for our company’s digital marketing efforts.”</span><span>From SEO strategy to content optimization and analytics, their team consistently delivers results that move the needle. One of the biggest highlights for us has been how personalized and insightful their approach is.</span><span>Monica, in particular, has been absolutely amazing to work with. Every meeting with her is not only productive but also a learning experience. She’s incredibly knowledgeable, explains things clearly and always brings fresh ideas to the table. You can tell she genuinely cares about helping us succeed.</span><span>If you’re looking for a digital marketing partner who is strategic, proactive and easy to work with, I highly recommend SEOLVIT.</span></blockquote><figcaption class="mute"><b class="w">Karen Pramas</b><br>Marketing Coordinator, UPF</figcaption></figure>''')
    quotes = f'''{sec('<div class="grid c2"><figure class="card k rv" style="margin:0;padding:36px;border-radius:22px;gap:20px"><blockquote class="bq" style="font-size:1.75rem">“We have seen over <span class="r">10x growth.</span>”</blockquote><figcaption class="mute"><b class="w">Sarah Vanderpool</b> · CFO, Men’s Health Boston</figcaption></figure><figure class="card rv" style="margin:0;padding:36px;border-radius:22px;gap:20px;background:var(--red);border-color:var(--red)"><blockquote class="bq" style="font-size:1.75rem;line-height:1.25">One Google lead. A whole new company.</blockquote><p style="color:#fff">CPF’s Google ranking brought in the lead that launched Tideman Marine, now a leader in HDPE boats in the U.S.</p><figcaption style="color:rgba(255,255,255,.85)"><b style="color:#fff">United Plastic Fabricating</b> · UPF, CPF &amp; Tideman Marine</figcaption></figure></div>', "alt")}'''
    work = "".join(f'<a class="work rv" href="{link("contact", d)}"><div class="bar"><i></i><i></i><i></i><span>{t}</span></div><div class="im"><img src="../img/site-{k}.webp" alt="{esc(t)} website designed by SEOLVIT" loading="lazy" width="1400" height="743"></div><div class="tx"><b>{t}</b><span>{s}</span></div></a>' for k, t, s in WORK)
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap stack g24">
<span class="eyebrow rv">Client results</span>
<h1 class="h1 rv" style="max-width:1000px">Receipts. <em>Not adjectives.</em></h1>
<p class="lead rv" style="max-width:720px">Every number on this page comes from a real client account. Ask us on the call and we’ll walk you through how we got there.</p>
<div class="stats rv" style="gap:16px 40px;padding-top:16px;border:0"><div><b class="tnum" style="font-size:3rem;font-weight:800">$180M+</b><span style="font-size:.95rem">in client results</span></div><div><b class="tnum" style="font-size:3rem;font-weight:800">10x</b><span style="font-size:.95rem">growth at Men’s Health Boston</span></div><div><b style="font-size:3rem;font-weight:800">Gold</b><span style="font-size:.95rem">dotCOMM Awards 2024, website design</span></div></div></div></section>
{juan}
{potros}
{upf}
{quotes}
{sec(f'<div class="row end"><div class="stack g16" style="max-width:760px"><span class="eyebrow">Websites we’ve built</span><h2 class="h2 s rv">More work from <span class="r">the portfolio.</span></h2></div></div><div class="grid c3">{work}</div>')}
{cta(d, "Want your business on this page next?", "Book a free growth audit and we’ll show you where your next wins are.", "Get my free audit →")}'''
    body = body.replace('src="../img/', 'src="../img/')
    write(ROUTES["results"], page(d, "results", "Client results | Real numbers from real local businesses | SEOLVIT",
          "Juan Cano hit the NAHREP Top 250 with 69 transactions. Potros Construction went from $100K to $600K a month. See the numbers behind SEOLVIT clients.", body))

# ====================================================================
# ABOUT
# ====================================================================
def about():
    d = 1
    beliefs = [("01", "Your business is personal to us.", "We understand that your business is more than a source of income. It’s your livelihood, your family’s future and the result of years of hard work. We treat it accordingly."),
               ("02", "Results matter more than promises.", "We don’t believe in marketing just to look good online. We believe in generating opportunities, attracting customers and helping you grow your revenue."),
               ("03", "Honesty builds better businesses.", "We’ll tell you what you need to hear, not just what you want to hear. You’ll always know what we’re doing, why we’re doing it and how it’s contributing to your goals."),
               ("04", "Your growth is our responsibility, too.", "We think beyond individual campaigns. We look at your business as a whole and build strategies designed to support its long-term success.")]
    bh = "".join(f'<div class="card rv" style="padding:32px;border-radius:22px;gap:12px"><span class="num" style="font-size:2.5rem">{n}</span><span class="h3" style="font-size:1.375rem">{t}</span><p>{p}</p></div>' for n, t, p in beliefs)
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap" style="padding-bottom:96px"><div class="stack g24" style="max-width:960px">
<span class="eyebrow rv">About SEOLVIT</span>
<h1 class="h1 m rv" style="font-size:clamp(2.4rem,5.6vw,4.25rem)">We know what it takes to build something from nothing. <em>Because we’ve done it, too.</em></h1>
<p class="lead rv" style="max-width:620px">Behind every business is someone who took a chance, made sacrifices and believed they could build something bigger. Someone who deserves to see their hard work pay off.</p>
<p class="rv" style="font-size:1.25rem;line-height:1.6;color:#fff;font-weight:600;max-width:620px">At SEOLVIT, we believe your business deserves to be as successful as you’ve worked to make it.</p>
<div class="stats rv" style="gap:20px 0"><div style="padding-right:28px"><b class="r tnum" style="font-size:2.125rem;font-weight:800">$180M+</b><span>in client results</span></div><div style="padding-right:28px"><b class="tnum" style="font-size:2.125rem;font-weight:800">500+</b><span>brands helped</span></div><div style="padding-right:28px"><b style="font-size:2.125rem;font-weight:800">Gold</b><span>award-winning agency</span></div></div></div></div></section>
{sec(f'<div class="row top" style="gap:56px"><div class="fx1 stack g16" style="flex-basis:380px;align-self:flex-start"><span class="eyebrow" style="font-weight:700;letter-spacing:.14em;font-size:.8125rem">A message from our founder</span><div style="position:relative;border-radius:28px;overflow:hidden;aspect-ratio:1/1;background:radial-gradient(ellipse at 50% 40%,rgba(236,0,42,.55),rgba(236,0,42,.12) 50%,#0B0B0C 78%);border:1px solid var(--line)"><img src="../img/mark.png" alt="" aria-hidden="true" style="position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);width:90%;opacity:.12"><img src="../img/monica.webp" alt="Monica Tuccella, Founder and CEO of SEOLVIT" style="position:relative;width:100%;height:100%;object-fit:contain;object-position:bottom" width="1000" height="1000" loading="lazy"></div><span style="font-family:var(--fh);font-weight:800;font-size:2.125rem;line-height:1.05;letter-spacing:-.03em;color:#fff;padding-top:6px">Monica Tuccella</span><span class="mute">Founder &amp; CEO · Marketing Strategist, Speaker &amp; Author</span></div><div class="fx2 stack g20" style="font-size:1.1875rem;line-height:1.7;color:#D4D4D8"><p>I came to the United States from Venezuela with big dreams and the determination to make them happen. After graduating with honors in Marketing from Bentley University, I founded SEOLVIT in 2021 with a clear purpose: to help business owners turn their hard work into real growth.</p><p>Over the years, I’ve met incredibly talented entrepreneurs who deliver exceptional work but struggle to attract the customers they deserve. Not because they aren’t good enough, but because not enough people know about them.</p><p style="font-family:var(--fh);font-weight:700;font-size:1.625rem;line-height:1.3;color:#fff">That’s something I wanted to change.</p><p>I built SEOLVIT to be the kind of partner I would want by my side as a business owner. A team that understands the responsibility of running a business, respects every dollar you invest and cares about what happens after you become a client.</p><p>Today, we’ve helped hundreds of businesses grow, generating over $180 million in client results. But what drives me most is knowing that behind those numbers are families, employees, dreams and lives that are changing for the better.</p><p class="r" style="font-family:var(--fh);font-weight:700;font-size:1.5rem;line-height:1.35">Your success means something to us. It always will.</p><div style="padding-top:12px"><span style="font-family:\'Mrs Saint Delafield\',\'Brush Script MT\',cursive;font-size:4.5rem;line-height:1;color:#fff;transform:rotate(-4deg);transform-origin:left;display:inline-block">Monica Tuccella</span><br><span class="mute" style="font-size:.95rem;padding:6px 40px 0 0;border-top:1px solid #3A3A40;display:inline-block">Founder &amp; CEO, SEOLVIT</span></div></div></div>', "alt")}
{sec(f'<h2 class="h2 s rv">What we <span class="r">believe in</span></h2><div class="grid c4" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr))">{bh}</div>')}
{sec(f'<div class="row" style="gap:48px"><div class="fx1 stack g20" style="flex-basis:460px"><h2 class="h2 s rv">Real people. Shared ambition. <span class="r">One mission.</span></h2><p class="lead" style="font-size:1.125rem;line-height:1.65">We’re a women-led, bilingual marketing agency based in Revere, Massachusetts, bringing together strategists, designers, advertising specialists and automation experts who genuinely love helping businesses grow.</p><p class="body" style="font-size:1.125rem">We speak your language, understand your challenges and believe that exceptional marketing should never be reserved for big corporations.</p><p class="w" style="font-size:1.125rem;line-height:1.65;font-weight:600">We’re not here to simply provide a service. We’re here to become the team you can count on as your business enters its next chapter.</p></div><div class="fx1 photo-fx rv" style="flex-basis:460px;aspect-ratio:1344/756"><img src="../img/team-work.webp" alt="The SEOLVIT marketing team in Revere, MA, reviewing results on a dashboard" loading="lazy" width="1280" height="720"></div></div>', "alt")}
<section class="sec gold-sec"><div class="wrap"><div class="grid c2" style="gap:56px;align-items:center"><div class="stack g20 rv"><span class="eyebrow gold">2024 dotCOMM Awards Gold Winner</span><h2 class="h2 s" style="font-size:clamp(2rem,4vw,3rem)">Recognized for our work. <span class="gd">Driven by yours.</span></h2><p class="lead">Our work was internationally recognized for Website Creativity and Design through The SEOLVIT Journey.</p><p class="body" style="font-size:1.125rem">We’re proud of that recognition, but our greatest achievement will always be the success of the businesses that trust us.</p><p class="w" style="font-size:1.125rem;font-weight:600;line-height:1.6">The same creativity, strategy and attention to detail that earned us this award go into every project we take on.</p><div class="chips"><span class="pill gold">2024 Gold Winner</span><span class="pill">Website Creativity &amp; Design</span></div></div><div class="photo-fx gold rv" style="aspect-ratio:1400/788"><img src="../img/award-dotcomm.webp" alt="SEOLVIT dotCOMM Awards 2024 Gold Winner trophy, Website Creativity and Design" loading="lazy" width="1400" height="788"></div></div></div></section>
{cta(d, "Let’s make your business unforgettable.", "Let’s build a brand that reflects the quality of your work, earns the trust of your customers and creates the opportunities your business deserves.", "Let’s Talk About Your Business →", kicker="You’ve worked too hard to be overlooked.", h2_after=True)}'''
    extra = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mrs+Saint+Delafield&display=swap">'
    write(ROUTES["about"], page(d, "about", "About SEOLVIT | Women-led, bilingual marketing agency in Revere, MA",
          "Founded in 2021 by Monica Tuccella, SEOLVIT is a women-led bilingual agency in Revere, MA that has generated over $180M in client results.", body, extra_head=extra))

# ====================================================================
# PRICING
# ====================================================================
def pricing():
    d = 1
    P = [("01 · Build your foundation", "Launch", "Build credibility. Get discovered. Make the right first impression.", "$1,997", "/project", ["Brand identity &amp; positioning", "Professional website design", "Google Business optimization", "Lead capture &amp; CRM integration", "Business automation essentials"], "Ongoing support and maintenance available.", "Build My Presence →", False),
         ("02 · Accelerate your growth", "Growth", "Attract more customers. Generate more opportunities. Grow with confidence.", "$1,497", "/month", ["Customer acquisition strategy", "Paid advertising", "Search engine optimization", "Conversion-focused funnels", "CRM &amp; lead nurturing automation", "Performance tracking &amp; optimization"], "Initial implementation and ad spend are separate.", "Accelerate My Growth →", True),
         ("03 · Lead your market", "Scale", "Expand your reach. Strengthen your brand. Build a business that keeps growing.", "$3,997", "/month", ["Comprehensive marketing strategy", "Multichannel customer acquisition", "Advanced SEO &amp; AI search visibility", "Brand &amp; content development", "Advanced AI &amp; business automation", "Dedicated strategic support"], "Initial implementation and ad spend are separate.", "Scale My Business →", False)]
    ph = ""
    for kick, t, s, pr, u, feats, note, b, hot in P:
        pop = '<span class="popular">Most popular</span>' if hot else ""
        ph += f'<div class="plan rv{" hot" if hot else ""}"><div style="display:flex;justify-content:space-between;gap:12px;align-items:center"><span class="eyebrow red" style="font-size:.75rem">{kick}</span>{pop}</div><div class="stack g8" style="margin-top:-6px"><span class="tier">{t}</span><span style="color:var(--soft);line-height:1.5">{s}</span></div><div class="price"><small>Starting at</small><div><b class="tnum">{pr}</b><span>{u}</span></div></div><ul>{"".join(f"<li>{x}</li>" for x in feats)}</ul><p class="note">{note}</p><a class="{"btn" if hot else "ghost"}" style="font-weight:700" href="{link("contact", d)}">{b}</a></div>'
    ai_chips = "".join(f'<span class="pill" style="background:#111113;color:#fff">{x}</span>' for x in ["AI Voice Agents", "Custom AI Agents", "AI Chatbots", "AI Sales Agents", "Business Automation", "Intelligent Reporting"])
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap stack g24">
<span class="eyebrow rv">Pricing</span>
<h1 class="h1 rv" style="max-width:980px">Different stages. <em>Bigger ambitions.</em></h1>
<p class="lead rv" style="max-width:720px">From building your digital presence to becoming a market leader, our solutions are designed to grow with your business.</p></div></section>
<section><div class="wrap" style="padding-bottom:100px"><div class="grid c3" style="align-items:stretch">{ph}</div>
<div class="rv" style="margin-top:28px;border:1px solid var(--lime);border-radius:28px;padding:clamp(28px,5vw,48px);background:radial-gradient(ellipse at 85% 20%,rgba(187,232,21,.14),rgba(11,11,12,0) 55%),#0B0B0C;display:flex;flex-wrap:wrap;gap:40px;align-items:center;justify-content:space-between"><div class="stack g20" style="flex:1 1 560px;min-width:0"><span class="eyebrow" style="font-weight:700;letter-spacing:.14em;font-size:.8125rem">AI &amp; Business Automation</span><h2 class="h2 s" style="font-size:clamp(1.9rem,3.4vw,2.75rem);line-height:1.05">Your business doesn’t have to stop <span class="l">when you do.</span></h2><p class="lead" style="max-width:640px;font-size:1.125rem">Turn missed calls into opportunities, automate repetitive tasks and give your business an AI-powered workforce that operates around the clock.</p><div class="chips" style="gap:10px">{ai_chips}</div></div>
<div class="card" style="flex:0 1 340px;min-width:280px;padding:28px;border-radius:22px;gap:14px"><span class="mute" style="font-size:.8125rem;font-weight:600;text-transform:uppercase;letter-spacing:.08em">Starting at</span><span style="font-family:var(--fh);font-weight:800;font-size:3.5rem;line-height:1;letter-spacing:-.03em;color:#fff">$997</span><p style="font-size:.875rem;color:#8A8A93;line-height:1.55">Custom pricing based on complexity, integrations and usage. Ongoing management and usage fees may apply.</p><a class="btn-lime" href="{link("contact", d)}">Build My AI Solution →</a></div></div></div></section>
<section class="sec alt"><div class="wrap"><div class="row" style="gap:48px"><div class="fx1 stack g24" id="calc" style="flex-basis:440px"><h2 class="h2 s" style="font-size:clamp(1.9rem,3.4vw,3rem)">What are missed leads costing you?</h2>
<div class="stack g8"><label for="r1" style="display:flex;justify-content:space-between;color:#D4D4D8"><span>Missed calls &amp; messages per week</span><b class="w tnum" id="v1">5</b></label><input id="r1" type="range" min="1" max="30" step="1" value="5"></div>
<div class="stack g8"><label for="r2" style="display:flex;justify-content:space-between;color:#D4D4D8"><span>Average job value</span><b class="w tnum" id="v2">$3,000</b></label><input id="r2" type="range" min="100" max="20000" step="100" value="3000"></div>
<div class="stack g8"><label for="r3" style="display:flex;justify-content:space-between;color:#D4D4D8"><span>How many you’d normally close</span><b class="w tnum" id="v3">30%</b></label><input id="r3" type="range" min="5" max="80" step="5" value="30"></div></div>
<div class="fx1" style="flex-basis:380px;background:var(--red);border-radius:28px;padding:clamp(28px,4vw,44px);display:flex;flex-direction:column;gap:10px"><span style="font-weight:500">You could be leaving on the table</span><span class="tnum" id="lost" aria-live="polite" style="font-family:var(--fh);font-weight:800;font-size:clamp(3rem,6vw,4rem);line-height:1;letter-spacing:-.03em">$0</span><span>every month</span><span style="font-size:.8125rem;padding-top:14px;border-top:1px solid rgba(255,255,255,.35);margin-top:8px">Estimate: missed per week × 4.3 × close rate × job value.</span></div></div></div></section>
<section class="ctaband" style="padding-top:clamp(64px,9vw,100px)"><div class="cta rv" style="background:var(--bg3);border:1px solid var(--line)"><div class="tx"><h2 style="font-size:clamp(1.9rem,3.6vw,2.75rem)">Not sure which plan?</h2><p style="color:var(--mute)">The free audit ends with a clear recommendation. If you only need one tool, we’ll say so.</p></div><div class="sub"><a class="btn" href="{link("contact", d)}">Get my free audit →</a></div></div></section>'''
    write(ROUTES["pricing"], page(d, "pricing", "Pricing | Launch, Growth and Scale plans | SEOLVIT",
          "Launch from $1,997, Growth from $1,497 a month, Scale from $3,997 a month and AI automation from $997. Plans that grow with your business.", body))

# ====================================================================
# CONTACT / FREE AUDIT
# ====================================================================
def contact():
    d = 1
    pts = ["Where you rank on Google and Maps vs. your top 3 competitors", "What your website loses on speed, mobile and conversion", "How many leads you miss after hours, and what they’re worth", "Your top 3 fixes, in order of money"]
    ph = "".join(f'<div style="display:flex;gap:18px;padding:20px 0;border-bottom:1px solid var(--line)"><b class="r" style="font-family:var(--fh);width:28px;flex:none">0{i+1}</b><span style="font-size:1.0625rem;color:#D4D4D8;line-height:1.5">{t}</span></div>' for i, t in enumerate(pts))
    body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap" style="padding-bottom:120px"><div class="row top" style="gap:56px">
<div class="fx1 stack g24" style="flex-basis:480px"><span class="eyebrow rv">Free growth audit</span>
<h1 class="h1 rv" style="font-size:clamp(2.5rem,5.4vw,4rem)">Find out where your customers are <em>slipping away.</em></h1>
<p class="lead rv" style="font-size:1.1875rem">30 minutes. No pitch deck. You leave with a written plan, whether you hire us or not.</p>
<div style="border-top:1px solid var(--line)">{ph}</div>
<div class="stack g8" style="font-size:1rem;color:var(--mute)"><span>Prefer to talk now?</span><a href="tel:{TEL}" style="font-family:var(--fh);font-weight:700;font-size:1.75rem;color:#fff;text-decoration:none">{PHONE}</a><a href="mailto:{MAIL}" style="color:#D4D4D8">{MAIL}</a><span>Revere, MA · English &amp; Español</span>
<div class="stack g16" style="margin-top:8px"><a class="gcard" href="{GMAPS}" target="_blank" rel="noopener"><b>5.0</b><span class="stack" style="gap:2px"><span style="color:#FBBC04;letter-spacing:2px">★★★★★</span><span style="font-size:.8125rem;color:var(--mute)">Rated 5 stars on Google · Read our reviews →</span></span></a>
<div class="mapbox"><iframe title="SEOLVIT on Google Maps" src="https://www.google.com/maps?q=SEOLVIT%2C%20Revere%2C%20MA&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></div></div>
<form class="fx1 form rv" style="flex-basis:460px" data-preview novalidate><span style="font-family:var(--fh);font-weight:700;font-size:1.5rem;color:#fff">Book my free audit</span>
<div class="fg"><div class="fld"><label for="n">Your name</label><input id="n" class="f" type="text" autocomplete="name" required></div><div class="fld"><label for="b">Business name</label><input id="b" class="f" type="text" autocomplete="organization"></div><div class="fld"><label for="p">Phone</label><input id="p" class="f" type="tel" autocomplete="tel" required></div><div class="fld"><label for="e">Email</label><input id="e" class="f" type="email" autocomplete="email" required></div></div>
<div class="fld"><label for="w">Website (if you have one)</label><input id="w" class="f" type="url" placeholder="https://"></div>
<div class="fld"><label for="g">Your biggest headache right now</label><select id="g" class="f"><option>Not enough calls or leads</option><option>Leads don’t turn into jobs</option><option>Not showing up on Google</option><option>Website looks outdated</option><option>Too few reviews</option><option>Not sure, that’s why I’m here</option></select></div>
<fieldset><legend style="padding:0 0 8px">Preferred language</legend><div class="rad"><label><input type="radio" name="lang" checked>English</label><label><input type="radio" name="lang">Español</label></div></fieldset>
<button class="btn" type="submit" style="font-size:1.125rem;padding:20px;margin-top:6px">Book my free audit →</button>
<div class="ok" tabindex="-1" role="status">Thanks! This is a concept preview, so nothing was sent. In the live site this goes to the SEOLVIT team.</div>
<span style="font-size:.8125rem;color:#8A8A93;text-align:center">We reply within 1 business day. No spam, ever.</span></form></div></div></section>'''
    write(ROUTES["contact"], page(d, "contact", "Free growth audit | SEOLVIT, Revere MA",
          "Book a free 30-minute growth audit. See where you rank on Google, what your website loses and your top 3 fixes. English and Spanish.", body))

GROUPS = {"found": ("01 / Visibility", "Get found"), "booked": ("02 / Conversion", "Get booked"), "remembered": ("03 / Brand &amp; Loyalty", "Get remembered"), "ai": ("04 / Intelligent Operations", "AI &amp; Automation")}
ICON_OF = {"Technical SEO": "code", "AI Search": "spark", "SEO Audits": "search", "Google Ads": "target", "Meta Ads": "mega", "Social Media": "share", "Vehicle Branding": "truck", "Content Writing": "pen",
           "Website Design": "screen", "Sales Funnels": "funnel", "CRM & Pipeline": "kanban", "Online Booking": "cal", "Lead Nurturing": "loop", "Call Tracking": "phone", "Branding": "gem",
           "Personal Branding": "user", "Photo & Video": "camera", "Email & SMS": "mail", "Reputation": "star", "AI Voice Agents": "mic", "Custom AI Agents": "bot", "AI Sales Agents": "trend",
           "Business Automation": "bolt", "Intelligent Reporting": "bars"}
def service_pages():
    d = 1
    steps = [("Listen", "A short call to understand your business, your area and your goals."), ("Plan", "We recommend what to do first and what it should deliver."),
             ("Build", "We set it up, connect your tools and test everything."), ("Improve", "We review the numbers with you and keep optimizing.")]
    sh = "".join(f'<div class="tcols rv"><small>STEP {i+1}</small><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(steps))
    for slug, grp, title, tag, h1a, h1b, lead, feats, ctat in SERVICE_PAGES:
        gnum, gname = GROUPS[grp]
        lime = grp == "ai"
        fh = "".join(f'<div class="card k rv sm" style="gap:8px;border-radius:18px;padding:24px"><span class="w" style="font-weight:600;font-size:1.125rem">{a}</span><p style="font-size:.95rem">{b}</p></div>' for a, b in feats)
        others = [x for x in SERVICE_PAGES if x[1] == grp and x[0] != slug][:3]
        oh = "".join(f'<a class="card sm rv" href="{link(x[0], d)}">{ico(ICON_OF[x[2].replace("&amp;", "&")], lime)}<span class="h3" style="font-size:1.3rem">{x[2]}</span><p>{x[3]}</p><span class="more">Learn more →</span></a>' for x in others)
        body = f'''<section class="hero page">{hero_bg(d)}<div class="wrap stack g24" style="align-items:flex-start">
<nav class="crumb" aria-label="Breadcrumb"><a href="{link("services", d)}">Services</a> / <a href="{link("services", d, "#" + grp)}">{gname}</a> / <span class="w">{title}</span></nav>
<span class="eyebrow{"" if lime else " red"}">{gnum}</span>
<h1 class="h1 m" style="max-width:1040px">{h1a} <em{' style="color:var(--lime)"' if lime else ""}>{h1b}</em></h1>
<p class="lead" style="max-width:720px">{lead}</p>
<div class="btnrow"><a class="{"btn-lime" if lime else "btn"}" href="{link("contact", d)}">{ctat} →</a><a class="ghost" href="{link("pricing", d)}">See plans &amp; pricing</a></div></div></section>
{sec(f'<div class="row top" style="gap:56px"><div class="fx1 stack g16" style="flex-basis:380px"><h2 class="h2 s">What you get</h2><p class="body">{tag}</p></div><div class="fx2 grid" style="flex-basis:600px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px">{fh}</div></div>', "alt")}
{sec(f'<h2 class="h2 s rv">How it works</h2><div class="grid c4" style="gap:18px">{sh}</div>')}
{sec(f'<div class="row end"><h2 class="h2 s rv fx2">Works even better <span class="r">together.</span></h2><a class="ghost" href="{link("system", d)}">See the Growth System →</a></div><div class="grid c3">{oh}</div>', "alt")}
{cta(d, "Not sure if this is what you need?", "Book a free 30-minute growth audit. We will show you where you are missing opportunities and what to fix first. No pitch deck, no pressure.", "Get my free growth audit →")}'''
        svc = {"@context": "https://schema.org", "@type": "Service", "name": html.unescape(title), "provider": {"@type": "ProfessionalService", "name": "SEOLVIT", "telephone": PHONE}, "areaServed": "Greater Boston, MA and the United States", "description": html.unescape(tag)}
        write(ROUTES[slug], page(d, slug, f"{html.unescape(title)} | SEOLVIT, Revere MA", f"{html.unescape(tag)} {html.unescape(lead)}"[:300], body, [svc]))

if __name__ == "__main__":
    for f in (home, services, system, seo, chatbot, results, about, pricing, contact, service_pages): f()
    # redirects map for the migration (301s to configure on the live host)
    open(os.path.join(ROOT, "REDIRECTS.md"), "w").write("""# SEOLVIT redirects (from the approved sitemap)

Rule: if a page already exists keep its URL; redirect only when a page disappears.

| From | To | Type |
|---|---|---|
| /strategy-audit/ | /seo-audit/ | 301 |
| /growth-marketing-consulting/ | /growth-system/ | 301 |
| /contacto/ | /contact/ | 301 |

URLs kept with the new design: /, /search-engine-optimization/, /custom-web-development-services/, /google-advertising/,
/social-media-advertising/, /success-stories/, /about-us/, /schedule-a-free-growth-session/, /contact/, /blog/, /careers/,
/privacy-policy/, /terms-of-use/ and all landing pages, lead magnets, client forms and thank-you pages.
""")
    print("built")
