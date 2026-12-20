"""Paginas extra de Shiny Construction: Offer y Request Received.
Contenido tomado tal cual del export de WordPress (scratchpad/offer/*.json).
Hero y secciones rehechos en HTML/CSS propio; pie de pagina identico al del resto del sitio."""
import json, re, shutil, html as htmlmod
import build_shiny as B
from PIL import Image

OFF = B.SCR / 'offer'
IMG_SRC = OFF / 'img'
ASSETS = B.ASSETS

PHOTOS = {
    'magnific_gorgeous-custom-backyard-_xgfecuFjfW.png': 'offer-hero.webp',
    'magnific_wideangle-view-of-a-compl_dIAOlnDXSL.png': 'offer-cta.webp',
    'magnific_a-clear-realistic-closeup_gJF8VFDSXO.png': 'offer-problem.webp',
    'magnific_premium-daytime-photo-of-_MX3U18bDCm.png': 'offer-solution.webp',
    'magnific_professional-carpenter-in_Te6gkm5VNR.png': 'offer-about.webp',
}

def prep_assets():
    for src, dst in PHOTOS.items():
        out = ASSETS / dst
        if not out.exists(): Image.open(IMG_SRC / src).convert('RGB').save(out, 'WEBP', quality=82, method=6)
    out = ASSETS / 'offer-logo.jpg'
    if not out.exists(): shutil.copy(IMG_SRC / 'logo-e1781913951757.jpg', out)

def U(name): return B.UP + name
def load(name): return json.load(open(OFF / f'{name}.json'))
def walk(n):
    for e in n:
        yield e
        yield from walk(e.get('elements', []))
def clean(h): return re.sub(r'\s(class|style|id)="[^"]*"', '', h)

class Src:
    def __init__(self, data): self.els = list(walk(data))
    def text(self, start):
        for e in self.els:
            if e.get('widgetType') == 'text-editor':
                h = e['settings']['editor']
                if re.sub(r'<[^>]+>', '', h).strip().startswith(start):
                    h = clean(h)
                    return h if '<p' in h else f'<p>{h.strip()}</p>'
        raise KeyError(start)
    def head(self, start):
        for e in self.els:
            if e.get('widgetType') == 'heading' and e['settings']['title'].strip().startswith(start):
                return htmlmod.escape(e['settings']['title'].strip(), quote=False)
        raise KeyError(start)
    def box(self, start):
        for e in self.els:
            if e.get('widgetType') == 'icon-box' and e['settings'].get('title_text', '').startswith(start):
                return htmlmod.escape(e['settings']['title_text'], quote=False), htmlmod.escape(e['settings']['description_text'], quote=False)
        raise KeyError(start)
    def faq(self):
        for e in self.els:
            if e.get('widgetType') == 'nested-accordion':
                out = []
                for it, c in zip(e['settings']['items'], e['elements']):
                    t = [w for w in walk([c]) if w.get('widgetType') == 'text-editor'][0]['settings']['editor']
                    out.append((htmlmod.escape(it['item_title'], quote=False), clean(t)))
                return out

def ic(name): return f'<i class="icon icon-{name}" aria-hidden="true"></i>'
AWARD = ('<svg class="so-svg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="6" fill="none" stroke="currentColor" stroke-width="2"/>'
         '<path d="M8.5 14 7 22l5-3 5 3-1.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>')

def form(idx, h):
    fid = '6BCdSqJK7YbyUboqUsR7'
    iid = f'inline-{fid}' + ('' if idx == 0 else f'-{idx}')
    return (f'<iframe src="https://api.leadconnectorhq.com/widget/form/{fid}" style="width:100%;height:{h}px;border:none;border-radius:8px" id="{iid}" '
            f'data-layout="{{\'id\':\'INLINE\'}}" data-trigger-type="alwaysShow" data-trigger-value="" data-activation-type="alwaysActivated" data-activation-value="" '
            f'data-deactivation-type="neverDeactivate" data-deactivation-value="" data-form-name="Contact form 2" data-height="601" data-layout-iframe-id="{iid}" '
            f'data-form-id="{fid}" title="Contact form 2"></iframe>')

CSS = r"""
.so{--navy:#003876;--blue:#117DBF;--sky:#DAEDFB;--orange:#F99E1F;--ink:#0D0D0D;--mute:#505050;--g1:#F2F2F2;--g2:#EAEDF1;
 font-family:'DM Sans',system-ui,sans-serif;color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
.so *,.so *::before,.so *::after{box-sizing:border-box}
.so h1,.so h2,.so h3{font-family:'Outfit','DM Sans',sans-serif;text-transform:none;margin:0;line-height:1.12;letter-spacing:-.01em;color:var(--ink)}
.so p{margin:0 0 1em}.so p:last-child{margin-bottom:0}
.so img{display:block;max-width:100%;height:auto}
.so a{text-decoration:none}
.so-wrap{width:min(1200px,100% - 48px);margin-inline:auto}
.so-sec{padding:84px 0}
.so-h2{font-size:clamp(28px,3.4vw,42px);font-weight:700}
.so-pill{display:inline-flex;align-items:center;gap:10px;padding:7px 16px;border-radius:99px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);color:#fff;font-weight:500;font-size:17px}
.so-pill::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--orange)}
.so-pill--lt{background:#fff;border-color:var(--g2);color:var(--ink)}
.so-hero{position:relative;isolation:isolate;color:#fff;padding:56px 0 64px;background:#0b2a4d}
.so-hero__bg{position:absolute;inset:0;z-index:-2;background-size:cover;background-position:center right}
.so-hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(0,40,86,.94) 0%,rgba(0,40,86,.86) 45%,rgba(0,40,86,.55) 100%)}
.so-hero__grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:56px;align-items:center}
.so-logo{display:inline-block;background:#fff;border-radius:14px;padding:8px 12px;margin-bottom:28px;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.so-logo img{width:150px}
.so .so-hero h1{color:#fff;font-size:clamp(34px,4.4vw,56px);font-weight:700;margin:22px 0 20px;letter-spacing:-.02em}
.so-hero__lead{font-size:clamp(17px,1.6vw,20px);color:#E8EEF5;max-width:34em}
.so-card{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.28);border-radius:20px;padding:28px 24px;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);box-shadow:0 24px 60px rgba(0,0,0,.25)}
.so .so-card h2{color:#fff;font-size:26px;font-weight:700;text-align:center;margin-bottom:16px}
.so-card iframe{display:block;background:#fff;border-radius:8px;min-height:601px}
.so-card small{display:block;text-align:center;color:#E8EEF5;font-size:13px;margin-top:12px}
.so-trust{padding:44px 0;background:#fff}
.so-trust__grid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
.so-trust__item{display:flex;gap:18px;align-items:flex-start}
.so-ico{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:var(--sky);color:var(--blue);font-size:26px}
.so-ico .so-svg{width:28px;height:28px}
.so h3{font-size:20px;font-weight:600;margin-bottom:6px}
.so-trust p{color:var(--mute);font-size:16px}
.so-problem{background:var(--g1)}
.so-two{display:grid;grid-template-columns:1.2fr 1fr;gap:56px;align-items:center}
.so-two--rev{grid-template-columns:1fr 1fr}
.so-copy p{color:var(--mute);font-size:18px;margin-bottom:1.1em}
.so-copy .so-h2{margin-bottom:22px}
.so-photo{position:relative;border-radius:20px;overflow:hidden;box-shadow:0 18px 44px rgba(0,30,70,.18)}
.so-photo img{width:100%;aspect-ratio:1/1;object-fit:cover}
.so-photo .so-pill{position:absolute;left:16px;bottom:16px;background:rgba(255,255,255,.92);color:var(--ink);border-color:transparent}
.so-ben-list{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px}
.so-ben{display:flex;gap:14px;align-items:flex-start}
.so-ben h3{font-size:18px}
.so-copy .so-ben p{font-size:15px;margin:0;color:var(--mute)}
.so-caps{background:var(--g2)}
.so-caps .so-h2{text-align:center;margin-bottom:40px}
.so-grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.so-cap{background:#fff;border-radius:18px;padding:28px 24px;box-shadow:0 6px 22px rgba(0,30,70,.06)}
.so-cap .so-ico{margin-bottom:18px}
.so-cap p{font-size:16px;color:var(--mute);margin:0}
.so-how{background:var(--blue);color:#fff}
.so .so-how .so-h2{color:#fff;text-align:center;margin-bottom:44px}
.so-step{padding:6px 4px}
.so-step .so-ico{background:rgba(255,255,255,.16);color:#fff;margin-bottom:16px}
.so .so-step h3{color:#fff}.so-step p{color:#EAF4FB;font-size:16px;margin:0}
.so-about{background:var(--g1)}
.so .so-about .so-h2+.so-h2{color:var(--blue);margin:-8px 0 22px}
.so-why{background:#F6F5F4;padding:0 0 84px}
.so-grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.so-why__c{background:#fff;border-radius:18px;padding:28px 24px;box-shadow:0 6px 22px rgba(0,30,70,.06)}
.so-why__c .so-ico{margin-bottom:16px}.so-why__c p{font-size:16px;color:var(--mute);margin:0}
.so-test{background:var(--sky)}
.so-hd{text-align:center;margin-bottom:40px}
.so-hd .so-pill{margin-bottom:14px}
.so-grid2{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.so-q{background:#fff;border-radius:18px;padding:30px 28px;box-shadow:0 8px 26px rgba(0,30,70,.08)}
.so-stars{display:flex;gap:4px;color:var(--orange);font-size:20px;align-items:center;margin-bottom:14px}
.so-stars .so-quote{margin-left:auto;color:var(--blue);font-size:30px;opacity:.5}
.so .so-q blockquote{margin:0 0 18px;padding:0;border:0;quotes:none;font-style:normal;font-size:17px;color:#2b2b2b}
.so-q h3{font-size:18px;margin:0}.so-q small{color:var(--mute);font-size:15px}
.so-faq{background:var(--g1)}
.so-faq__list{max-width:860px;margin:0 auto;display:grid;gap:12px}
.so-faq details{background:#fff;border-radius:14px;border:1px solid var(--g2);overflow:hidden}
.so-faq summary{cursor:pointer;list-style:none;padding:20px 56px 20px 24px;font:600 18px/1.35 'Outfit','DM Sans',sans-serif;position:relative}
.so-faq summary::-webkit-details-marker{display:none}
.so-faq summary::after{content:"+";position:absolute;right:22px;top:50%;transform:translateY(-50%);font-size:26px;color:var(--blue);font-weight:400}
.so-faq details[open] summary::after{content:"\2212"}
.so-faq details>div{padding:0 24px 22px;color:var(--mute);font-size:17px}
.so-cta{position:relative;isolation:isolate;color:#fff;padding:84px 0;background:#0b2a4d}
.so-cta__bg{position:absolute;inset:0;z-index:-2;background-size:cover;background-position:center}
.so-cta::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(0,40,86,.94),rgba(0,40,86,.78))}
.so .so-cta h2{color:#fff;font-size:clamp(30px,3.8vw,48px);font-weight:700;margin-bottom:20px}
.so .so-cta .so-card h2{font-size:26px;margin-bottom:6px}
.so-cta .so-copy p{color:#E8EEF5}
.so-cta .so-sub{display:block;text-align:center;color:#E8EEF5;margin-bottom:14px;font-size:16px}
.so-thanks{position:relative;isolation:isolate;min-height:78vh;display:grid;place-items:center;padding:60px 20px;background:#0b2a4d}
.so-thanks__bg{position:absolute;inset:0;z-index:-2;background-size:cover;background-position:center}
.so-thanks::after{content:"";position:absolute;inset:0;z-index:-1;background:rgba(0,40,86,.7)}
.so-thanks__card{background:#fff;border-radius:22px;padding:44px 40px;width:min(640px,100%);text-align:center;box-shadow:0 24px 60px rgba(0,0,0,.3)}
.so-thanks__card img{width:min(260px,70%);margin:0 auto 26px}
.so-thanks__card h1{font-size:clamp(28px,4vw,40px);font-weight:700;margin-bottom:14px}
.so-thanks__card p{font-size:18px;color:var(--mute)}
.so i.icon::before{font-family:elementskit!important;font-style:normal;font-weight:400;font-variant:normal;text-transform:none;line-height:1;-webkit-font-smoothing:antialiased}
.so i.icon{font-style:normal;display:inline-block;line-height:1}
.so-root{display:block}
.so-root footer.elementor-location-footer{display:block;margin:0;width:100%}
@media(max-width:1024px){
 .so-hero__grid,.so-two,.so-two--rev{grid-template-columns:1fr;gap:36px}
 .so-grid4{grid-template-columns:repeat(2,1fr)}
 .so-trust__grid,.so-grid3,.so-grid2{grid-template-columns:1fr}
 .so-sec{padding:64px 0}
}
@media(max-width:640px){
 .so-wrap{width:calc(100% - 32px)}
 .so-hero{padding:32px 0 44px}.so-hero__copy{text-align:center}.so-hero__lead{margin-inline:auto}
 .so-logo{margin-bottom:20px}.so-logo img{width:120px}
 .so-hero::after,.so-cta::after{background:linear-gradient(180deg,rgba(0,40,86,.9),rgba(0,40,86,.82))}
 .so-card{padding:20px 14px;border-radius:16px}
 .so-grid4,.so-ben-list{grid-template-columns:1fr}
 .so-sec{padding:52px 0}.so-why{padding-bottom:52px}
 .so-thanks__card{padding:32px 22px}
 .so-faq summary{font-size:17px}
 .so-q{padding:24px 20px}
}
"""

def offer_body(t):
    trust = ''.join(f'<div class="so-trust__item"><span class="so-ico">{i}</span><div><h3>{h}</h3><p>{p}</p></div></div>'
        for i, (h, p) in [(ic('Consultancy'), t.box('15+ Years')), (AWARD, t.box('Solid Workmanship')), (ic('shield'), t.box('Licensed'))])
    ben = ''.join(f'<div class="so-ben"><span class="so-ico">{ic(i)}</span><div><h3>{t.head(h)}</h3>{t.text(p)}</div></div>'
        for i, h, p in [('customer-service', 'Guaranteed Structural Safety', 'We eliminate weak'), ('eye3', 'Enhanced Visual', 'High-end finish'),
                        ('stats-3', 'Boosted Property', 'Professionally executed'), ('Family', 'Worry-Free', 'Every layout')])
    caps = ''.join(f'<div class="so-cap"><span class="so-ico">{ic("checkmark")}</span><h3>{t.head(h)}</h3>{t.text(p)}</div>'
        for h, p in [('Structural Carpentry', 'Precision skeletal'), ('Wood Rot', 'Full removal'), ('Custom Deck', 'High-end exterior'), ('Premium Finish', 'Master-level')])
    steps = ''.join(f'<div class="so-step"><span class="so-ico">{ic(i)}</span><h3>{t.head(h)}</h3>{t.text(p)}</div>'
        for i, h, p in [('house-1', 'On-Site Evaluation', 'We meet you'), ('document', 'Transparent Free', 'We provide a clear'), ('tools', 'Precision Installation', 'Our seasoned crew'), ('badge', 'Quality Sign-Off', 'We perform a meticulous')])
    whys = ''.join(f'<div class="so-why__c"><span class="so-ico">{ic("checkmark")}</span><h3>{t.head(h)}</h3>{t.text(p)}</div>'
        for h, p in [('Doing the Job', 'We focus heavily'), ('Deep Local', 'We are fully insured'), ('Double-Layered', 'Our robust')])
    stars = ''.join(ic('star-1') for _ in range(5)) + f'<span class="so-quote">{ic("quote")}</span>'
    q1 = re.sub(r'</?p>', '', t.text('"We had severe')); q2 = re.sub(r'</?p>', '', t.text('"They built'))
    faq = ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in t.faq())
    return f'''
<section class="so-hero"><div class="so-hero__bg" style="background-image:url({U('offer-hero.webp')})"></div>
 <div class="so-wrap so-hero__grid">
  <div class="so-hero__copy">
   <a class="so-logo" href="/" aria-label="Shiny Construction LLC"><img src="{U('offer-logo.jpg')}" alt="Shiny Construction LLC" width="817" height="331"></a><br>
   <span class="so-pill">New Haven County</span>
   <h1>{t.head('Restore the Strength')}</h1>
   <div class="so-hero__lead">{t.text('Expert structural framing')}</div>
  </div>
  <aside class="so-card" id="request"><h2>{t.head('Request your free inspection')}</h2>{form(0, 601)}<small>We don't spam. We will contact you to inform you about our services</small></aside>
 </div></section>

<section class="so-trust"><div class="so-wrap so-trust__grid">{trust}</div></section>

<section class="so-sec so-problem"><div class="so-wrap so-two">
 <div class="so-copy"><h2 class="so-h2">{t.head('Tired of dealing')}</h2>{t.text('Your home is your biggest')}</div>
 <div class="so-photo"><img src="{U('offer-problem.webp')}" alt="" width="1024" height="1024" loading="lazy"><span class="so-pill">Don't wait any longer</span></div>
</div></section>

<section class="so-sec"><div class="so-wrap so-two so-two--rev">
 <div class="so-photo"><img src="{U('offer-solution.webp')}" alt="" width="1024" height="1024" loading="lazy"></div>
 <div class="so-copy"><h2 class="so-h2">{t.head('Professional Residential Carpentry')}</h2>{t.text('At Shiny Construction')}<div class="so-ben-list">{ben}</div></div>
</div></section>

<section class="so-sec so-caps"><div class="so-wrap"><h2 class="so-h2">{t.head('Our Dedicated')}</h2><div class="so-grid4">{caps}</div></div></section>

<section class="so-sec so-how"><div class="so-wrap"><h2 class="so-h2">{t.head('How We Work')}</h2><div class="so-grid4">{steps}</div></div></section>

<section class="so-sec so-about"><div class="so-wrap so-two so-two--rev">
 <div class="so-photo"><img src="{U('offer-about.webp')}" alt="" width="1024" height="1024" loading="lazy"></div>
 <div class="so-copy"><h2 class="so-h2">{t.head('About Shiny')}</h2><h2 class="so-h2">{t.head('15+ Years')}</h2>{t.text('Led by Horacio')}</div>
</div></section>
<section class="so-why"><div class="so-wrap so-grid3">{whys}</div></section>

<section class="so-sec so-test"><div class="so-wrap"><div class="so-hd"><span class="so-pill so-pill--lt">Testimonials</span><h2 class="so-h2">{t.head('What Our Customers')}</h2></div>
 <div class="so-grid2">
  <div class="so-q"><div class="so-stars">{stars}</div><blockquote>{q1}</blockquote><h3>{t.head('Maria G.')}</h3><small>— New Haven County, CT</small></div>
  <div class="so-q"><div class="so-stars">{stars}</div><blockquote>{q2}</blockquote><h3>{t.head('James R.')}</h3><small>— New Haven, CT</small></div>
 </div></div></section>

<section class="so-sec so-faq"><div class="so-wrap"><div class="so-hd"><span class="so-pill so-pill--lt">FAQ</span><h2 class="so-h2">{t.head('Frequently Asked')}</h2></div><div class="so-faq__list">{faq}</div></div></section>

<section class="so-cta"><div class="so-cta__bg" style="background-image:url({U('offer-cta.webp')})"></div>
 <div class="so-wrap so-hero__grid">
  <div class="so-copy"><h2>{t.head('Give your home')}</h2>{t.text('Stop stressing')}</div>
  <aside class="so-card"><h2>{t.head('Request your free inspection.')}</h2><span class="so-sub">Fill in your details and we will contact you immediately.</span>{form(1, 601)}<small>We won't spam you. We will only contact you to offer you our services</small></aside>
 </div></section>
'''

def thanks_body(t):
    return f'''
<script>window.fbq&&fbq('track','Lead');</script>
<section class="so-thanks"><div class="so-thanks__bg" style="background-image:url({U('offer-hero.webp')})"></div>
 <div class="so-thanks__card"><img src="{U('offer-logo.jpg')}" alt="Shiny Construction LLC" width="817" height="331">
  <h1>{t.head('Thank you!')}</h1>{t.text('One of our experts')}</div></section>
'''

def make_pages(start_index, base_n):
    prep_assets()
    d, home_body, _ = B.convert_page('home')
    link_html, css = B.build_css(d['nodes'])
    i = home_body.find('<footer'); j = home_body.find('</footer>')
    footer = B.map_urls(home_body[i:j + 9])
    pages = [('offer', 'Offer', 'offer', offer_body, 'Residential Carpentry New Haven | Shiny Construction LLC',
              'Structural framing, wood rot repairs, custom decks and finish carpentry in New Haven County, CT. Request your free inspection from Shiny Construction LLC.'),
             ('request-received', 'Request Received', 'request-received', thanks_body, 'Request Received | Shiny Construction LLC',
              'Thank you! We have received your request. One of our experts will contact you shortly to confirm and schedule the service.')]
    items, seo = [], []
    for k, (src, name, slug, fn, title, desc) in enumerate(pages):
        body = fn(Src(load(src)))
        icons = B.icon_css(body + footer)
        gf = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
              '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=DM+Sans:wght@400;500;700&display=swap">')
        js = B.JS.replace('%BODYCLASS%', json.dumps(d['bodyClass'])).replace('%LOTTIE%', '')
        scripts = '<script src="https://link.msgsndr.com/js/form_embed.js"></script>' if 'leadconnectorhq' in body else ''
        widget = (link_html + gf + '<style>\n' + css + B.OVERRIDES + icons + CSS + '\n</style>\n<div class="pe-root so-root"><div class="so">' + body + '</div>' + footer + '</div>' + scripts +
                  '\n<script>' + js + '</script>')
        data = json.dumps([{"id": "a1b2c3d4", "elType": "container",
            "settings": {"content_width": "full", "width": {"unit": "%", "size": 100, "sizes": []}, "boxed_width": {"unit": "px", "size": 3000, "sizes": []}, "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}, "flex_gap": {"unit": "px", "size": 0, "column": "0", "row": "0"}},
            "elements": [{"id": "e5f6a7b8", "elType": "widget", "widgetType": "html", "settings": {"html": widget}, "elements": []}], "isInner": False}], ensure_ascii=False, separators=(',', ':'))
        json.loads(data)
        metas = [('_wp_page_template', 'elementor_canvas'), ('_elementor_edit_mode', 'builder'), ('_elementor_template_type', 'wp-page'), ('_elementor_version', '3.25.0'), ('_elementor_data', data),
                 ('_yoast_wpseo_title', title), ('_yoast_wpseo_metadesc', desc), ('rank_math_title', title), ('rank_math_description', desc)]
        items.append(B.item_xml(start_index + k, name, slug, 'page', base_n + k, metas, publish=True))
        seo.append((src, name, slug, title, len(title), desc, len(desc), len(widget)))
        (OFF / f'{slug}.widget.html').write_text(widget, encoding='utf-8')
    for n, f in enumerate(['offer-hero.webp', 'offer-cta.webp', 'offer-problem.webp', 'offer-solution.webp', 'offer-about.webp', 'offer-logo.jpg']):
        stem = f.rsplit('.', 1)[0]
        items.append(B.item_xml(800 + n, stem, stem, 'attachment', 0, [], url=B.ORIGIN + f))
    return items, seo
