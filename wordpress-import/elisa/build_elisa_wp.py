#!/usr/bin/env python3
"""Genera el XML de importacion de WordPress (Elementor gratis + Yoast SEO) para Elisa Home Solution.
Lee las paginas ya generadas en ../../elisa-home-solution/ (1 widget HTML por pagina, plantilla Elementor Canvas).
Uso: python3 build_elisa_wp.py            -> elisa-home-solution-solo-importar.xml (estilos y JS dentro de cada pagina)"""
import re, sys, json, csv, pathlib, posixpath
from xml.sax.saxutils import escape

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent.parent / 'elisa-home-solution'
ORIGIN = 'https://techteamseolvit-cell.github.io/website-proposal/elisa-home-solution/img/'   # de aqui descarga WordPress las fotos
UP = '/wp-content/uploads/2026/12/'
DATE = '2026-12-19 12:00:00'
PDATE = '2026-12-01 12:00:00'   # paginas con fecha pasada: se publican de inmediato (con fecha futura WordPress las deja programadas)
WRAP = 'v-elisa-home-solution'

TITLE_MAX = 60 - 5      # Yoast: 60 caracteres; se piden 5 menos
DESC_MIN, DESC_MAX = 120, 156 - 5   # Yoast: 120-156; se piden 5 menos
KW_MAX_WORDS = 6

# ruta origen, slug WP, nombre en la lista de Paginas, palabra clave, metatitulo, metadescripcion
PAGES = [
 ('index.html', 'roofing-contractor-brockton', 'Home', 'roofing contractor Brockton',
  'Roofing Contractor Brockton | Elisa Home Solution',
  'Roofing contractor Brockton homeowners trust for roof installation, repair, replacement, siding and gutters. Woman-led crew. Call (774) 606-4210.'),
 ('about-us/index.html', 'about-elisa-home-solution', 'About Us', 'about Elisa Home Solution',
  'About Elisa Home Solution | Roofing in Brockton, MA',
  'About Elisa Home Solution: a woman-led roofing, siding and gutter company in Brockton, MA with 10 years of experience and a workmanship warranty.'),
 ('projects/index.html', 'roofing-projects-brockton', 'Projects', 'roofing projects Brockton',
  'Roofing Projects Brockton | Elisa Home Solution',
  'Roofing projects Brockton homeowners can see: real roof installations, replacements and siding work by Elisa Home Solution. Browse the photo gallery.'),
 ('contact-us/index.html', 'contact-elisa-home-solution', 'Contact Us', 'contact Elisa Home Solution',
  'Contact Elisa Home Solution | Get a Quote in Brockton',
  'Contact Elisa Home Solution to get a quote for roofing, siding or gutters in Brockton, MA. Call (774) 606-4210 or send us a message today.'),
 ('services/roof-installation/index.html', 'roof-installation-brockton', 'Roof Installation', 'roof installation Brockton',
  'Roof Installation Brockton | Elisa Home Solution',
  'Roof installation Brockton homeowners rely on: quality asphalt shingles, underlayment, flashing and ventilation done right. Get a quote today.'),
 ('services/roof-repair/index.html', 'roof-repair-brockton', 'Roof Repair', 'roof repair Brockton',
  'Roof Repair Brockton | Elisa Home Solution',
  'Roof repair Brockton homeowners can count on for leaks, damaged shingles and worn flashing. Honest advice and careful work. Get a quote today.'),
 ('services/roof-replacement/index.html', 'roof-replacement-brockton', 'Roof Replacement', 'roof replacement Brockton',
  'Roof Replacement Brockton | Elisa Home Solution',
  'Roof replacement Brockton homeowners trust when repairs are no longer enough: full tear-off, deck check and a new roof. Get a quote today.'),
 ('services/siding-installation/index.html', 'siding-installation-brockton', 'Siding Installation', 'siding installation Brockton',
  'Siding Installation Brockton | Elisa Home Solution',
  'Siding installation Brockton homes love: durable siding and clean trim that protect your walls and refresh your home. Get a quote today.'),
 ('services/pvc-trim/index.html', 'pvc-trim-installation-brockton', 'PVC Trim', 'PVC trim installation Brockton',
  'PVC Trim Installation Brockton | Elisa Home Solution',
  'PVC trim installation Brockton homeowners choose to resist rot, moisture and peeling paint around windows, doors and eaves. Get a quote today.'),
 ('services/gutters/index.html', 'gutter-installation-brockton', 'Gutters', 'gutter installation Brockton',
  'Gutter Installation Brockton | Elisa Home Solution',
  'Gutter installation Brockton homeowners need to guide water away from the roof and foundation. Clean work and honest advice. Get a quote today.'),
]
# ajustes de texto solo para WordPress (para que el H1 lleve la palabra clave)
H1_FIX = {'projects/index.html': ('Our Projects in <em>Brockton, MA</em>', 'Our Roofing Projects in <em>Brockton, MA</em>')}

# ---- reglas SEO
errors = []
for f, slug, name, kw, title, desc in PAGES:
    if len(title) > TITLE_MAX: errors.append(f'{f}: titulo {len(title)} > {TITLE_MAX}')
    if not title.lower().startswith(kw.lower()): errors.append(f'{f}: el titulo no empieza por la palabra clave')
    if not (DESC_MIN <= len(desc) <= DESC_MAX): errors.append(f'{f}: descripcion {len(desc)} fuera de {DESC_MIN}-{DESC_MAX}')
    if not desc.lower().startswith(kw.lower()): errors.append(f'{f}: la descripcion no empieza por la palabra clave')
    if len(kw.split()) > KW_MAX_WORDS: errors.append(f'{f}: palabra clave con mas de {KW_MAX_WORDS} palabras')
    if re.sub(r'[^a-z0-9]+', '-', kw.lower()).strip('-') != slug: errors.append(f'{f}: slug distinto a la palabra clave')
    if re.search('[\u2014\u2013]', title + desc): errors.append(f'{f}: raya larga')
if errors: sys.exit('\n'.join(errors))

PATHSLUG = {}   # 'about-us/' -> slug
for f, slug, *_ in PAGES:
    d = posixpath.dirname(f)
    PATHSLUG[(d + '/') if d else ''] = slug

def wp_link(href, page):
    if re.match(r'(https?:|mailto:|tel:|#|data:|javascript:)', href) or not href: return href
    m = re.fullmatch(r'([^#?]*)(#.*)?', href); path, frag = m.group(1), m.group(2) or ''
    base = posixpath.dirname(page)
    full = posixpath.normpath(posixpath.join(base, path)) if path else base
    full = '' if full in ('.', '') else full.rstrip('/') + '/'
    if full not in PATHSLUG: raise SystemExit(f'enlace a pagina inexistente: {href} en {page}')
    return '/' + (PATHSLUG[full] + '/' if full else '') + frag if full else '/' + frag

IMG_RE = re.compile(r'(?:\.\./)*img/([\w.-]+\.(?:webp|png|jpe?g))')
images = set()
def img_sub(m):
    images.add(m.group(1)); return UP + m.group(1)

def convert(page, raw):
    body = raw[raw.index('<body'):]
    body = body[body.index('>') + 1: body.rindex('</body>')]
    body = re.sub(r'<script src="[^"]*site\.js"[^>]*></script>', '', body)
    body = re.sub(r'href="([^"]*)"', lambda m: f'href="{wp_link(m.group(1), page)}"', body)
    body = IMG_RE.sub(img_sub, body)
    if page in H1_FIX:
        a, b = H1_FIX[page]; assert a in body; body = body.replace(a, b)
    body = body.replace('<p class="formnote">Design preview: this form is not connected yet.</p>', '')
    schema = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', raw, re.S))
    schema = re.sub(r'"image": "[^"]*img/([\w.-]+)"', lambda m: (images.add(m.group(1)) or f'"image": "{UP}{m.group(1)}"'), schema)
    return f'<div class="{WRAP}">' + schema + body.strip() + '</div>'

css = (SRC / 'assets/site.css').read_text(encoding='utf-8')
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
css = re.sub(r'url\((?:\.\./)+img/([\w.-]+)\)', lambda m: (images.add(m.group(1)) or f'url({UP}{m.group(1)})'), css)
css = re.sub(r'\n\s*\n+', '\n', css)
FULLWIDTH = ("\n.elementor-element.e-con{--content-width:100%!important;--container-max-width:100%!important;max-width:100%!important;width:100%!important;padding:0!important;margin:0!important}"
             "\n.elementor-element.e-con>.e-con-inner{max-width:100%!important;padding:0!important}"
             "\n.elementor-widget-html,.elementor-widget-html>.elementor-widget-container{width:100%;max-width:100%}\n")
REV_CSS = ("\n.v-elisa-home-solution .rv,.v-elisa-home-solution .rv.in{opacity:1!important;transform:none!important;filter:none!important;transition:none!important}\n.ez-reviews-top{padding-top:clamp(2rem,3.5vw,3rem)!important;padding-bottom:1rem!important}\n"
           ".elementor-widget-shortcode.ez-rev-wp{width:100%;max-width:100%;background:#fff;padding:0 1.25rem clamp(3.5rem,7vw,6rem)}\n"
           ".elementor-widget-shortcode.ez-rev-wp>.elementor-widget-container{max-width:1200px;margin:0 auto}\n")
SHORTCODE = '[trustindex no-registration=google]'
FONTS = "@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');\n"
css_out = FONTS + css + FULLWIDTH + REV_CSS

js = (SRC / 'assets/site.js').read_text(encoding='utf-8')
# el formulario de la propuesta no envia nada: en WordPress se pide llamar hasta conectar un formulario real
js = js.replace("<h3>Thank you!</h3><p>This is a design preview \u2014 the form is not connected yet.</p>", "<h3>Please call us</h3><p>Our online form is being connected. Call (774) 606-4210 and we will help you right away.</p>")
assert '\u2014' not in js
INLINE_JS = "<script>document.documentElement.classList.add('js');\n" + js.replace('</script', '<\\/script') + "\n</script>"

def cdata(s): return '<![CDATA[' + s.replace(']]>', ']]]]><![CDATA[>') + ']]>'
def meta(k, v): return f'<wp:postmeta><wp:meta_key>{cdata(k)}</wp:meta_key><wp:meta_value>{cdata(v)}</wp:meta_value></wp:postmeta>'
def container(widgets):
    return [{"id": "a1b2c3d4", "elType": "container",
             "settings": {"content_width": "full", "width": {"unit": "%", "size": 100, "sizes": []}, "boxed_width": {"unit": "px", "size": 3000, "sizes": []},
                          "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}, "flex_gap": {"unit": "px", "size": 0, "column": "0", "row": "0"}},
             "elements": widgets, "isInner": False}]

def html_widget(wid, html_text):
    return {"id": wid, "elType": "widget", "widgetType": "html", "settings": {"html": html_text}, "elements": []}

REV_RE = re.compile(r'<section class="ez-sec ez-reviews[^"]*"[^>]*>.*?<!--ez-reviews-->', re.S)
HEAD_RE = re.compile(r'<div class="ez-head rv"><div><span class="ez-kick">Reviews</span>.*?</p></div>', re.S)

def widgets_for(body):
    """Paginas con reseñas: HTML + widget Shortcode de Elementor (el widget HTML no ejecuta shortcodes) + HTML."""
    m = REV_RE.search(body)
    style = '<style>' + css_out + '</style>\n'
    if not m:
        return [html_widget('e5f6a7b8', style + body + '\n' + INLINE_JS)]
    head = HEAD_RE.search(m.group(0)).group(0)
    before = body[:m.start()] + '</main></div>'
    mid = f'<div class="{WRAP}"><section class="ez-sec ez-reviews ez-reviews-top" id="reviews"><div class="wrap">{head}</div></section></div>'
    after = f'<div class="{WRAP}"><main>' + body[m.end():]
    return [html_widget('e5f6a7b8', style + before + '\n' + INLINE_JS), html_widget('c1d2e3f4', mid),
            {"id": "b9c8d7e6", "elType": "widget", "widgetType": "shortcode", "settings": {"shortcode": SHORTCODE, "_css_classes": "ez-rev-wp"}, "elements": []},
            html_widget('f0a1b2c3', after)]

items, report = [], []
bodies = [(f, convert(f, (SRC / f).read_text(encoding='utf-8'))) for f, *_ in PAGES]   # primero, para reunir las imagenes
for n, ((f, slug, name, kw, title, desc), (_, body)) in enumerate(zip(PAGES, bodies)):
    data = json.dumps(container(widgets_for(body)), ensure_ascii=False, separators=(',', ':')); json.loads(data)
    pid = 101 + n
    metas = [('_wp_page_template', 'elementor_canvas'), ('_elementor_edit_mode', 'builder'), ('_elementor_template_type', 'wp-page'), ('_elementor_version', '3.25.0'), ('_elementor_data', data),
             ('_yoast_wpseo_focuskw', kw), ('_yoast_wpseo_title', title), ('_yoast_wpseo_metadesc', desc),
             ('rank_math_focus_keyword', kw), ('rank_math_title', title), ('rank_math_description', desc)]
    link = f'https://example.com/{slug}/'
    items.append(f'''<item><title>{escape(name)}</title><link>{link}</link><pubDate>Tue, 01 Dec 2026 12:00:00 +0000</pubDate><dc:creator>{cdata("admin")}</dc:creator><guid isPermaLink="false">https://example.com/?page_id={pid}</guid><description></description><content:encoded>{cdata("")}</content:encoded><excerpt:encoded>{cdata("")}</excerpt:encoded><wp:post_id>{pid}</wp:post_id><wp:post_date>{cdata(PDATE)}</wp:post_date><wp:post_date_gmt>{cdata(PDATE)}</wp:post_date_gmt><wp:post_modified>{cdata(PDATE)}</wp:post_modified><wp:post_modified_gmt>{cdata(PDATE)}</wp:post_modified_gmt><wp:comment_status>{cdata("closed")}</wp:comment_status><wp:ping_status>{cdata("closed")}</wp:ping_status><wp:post_name>{cdata(slug)}</wp:post_name><wp:status>{cdata("publish")}</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>{n}</wp:menu_order><wp:post_type>{cdata("page")}</wp:post_type><wp:post_password>{cdata("")}</wp:post_password><wp:is_sticky>0</wp:is_sticky>{"".join(meta(k, v) for k, v in metas)}</item>''')
    report.append((f, name, slug, kw, title, len(title), desc, len(desc)))

for i, name in enumerate(sorted(images)):
    if not (SRC / 'img' / name).exists(): sys.exit('falta imagen ' + name)
    aid = 201 + i; url = ORIGIN + name; stem = name.rsplit('.', 1)[0]
    items.append(f'''<item><title>{escape(stem)}</title><link>{url}</link><pubDate>Sat, 19 Dec 2026 12:00:00 +0000</pubDate><dc:creator>{cdata("admin")}</dc:creator><guid isPermaLink="false">{url}</guid><description></description><content:encoded>{cdata("")}</content:encoded><excerpt:encoded>{cdata("")}</excerpt:encoded><wp:post_id>{aid}</wp:post_id><wp:post_date>{cdata(DATE)}</wp:post_date><wp:post_date_gmt>{cdata(DATE)}</wp:post_date_gmt><wp:post_modified>{cdata(DATE)}</wp:post_modified><wp:post_modified_gmt>{cdata(DATE)}</wp:post_modified_gmt><wp:comment_status>{cdata("closed")}</wp:comment_status><wp:ping_status>{cdata("closed")}</wp:ping_status><wp:post_name>{cdata(stem)}</wp:post_name><wp:status>{cdata("inherit")}</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>0</wp:menu_order><wp:post_type>{cdata("attachment")}</wp:post_type><wp:post_password>{cdata("")}</wp:post_password><wp:is_sticky>0</wp:is_sticky><wp:attachment_url>{cdata(url)}</wp:attachment_url></item>''')

site = 'https://example.com'
xml = f'''<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel><title>Elisa Home Solution</title><link>{site}</link><description></description><pubDate>Sat, 19 Dec 2026 12:00:00 +0000</pubDate><language>en-US</language><wp:wxr_version>1.2</wp:wxr_version><wp:base_site_url>{site}</wp:base_site_url><wp:base_blog_url>{site}</wp:base_blog_url>
<wp:author><wp:author_id>1</wp:author_id><wp:author_login>{cdata("admin")}</wp:author_login><wp:author_email>{cdata("admin@example.com")}</wp:author_email><wp:author_display_name>{cdata("admin")}</wp:author_display_name></wp:author>
<generator>build_elisa_wp.py</generator>
{chr(10).join(items)}
</channel></rss>
'''
out = HERE / 'elisa-home-solution-solo-importar.xml'
out.write_text(xml, encoding='utf-8')
with open(HERE / 'seo-elisa-home-solution.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['Archivo', 'Pagina', 'Slug', 'Palabra clave', 'Metatitulo', 'Car. titulo', 'Metadescripcion', 'Car. descripcion']); w.writerows(report)
print(f'{len(PAGES)} paginas, {len(images)} imagenes -> {out.name} ({out.stat().st_size // 1024} KB)')
