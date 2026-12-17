#!/usr/bin/env python3
"""Genera el XML de importacion de WordPress (Elementor + Yoast) para Premier Electric.
Uso:  python3 build_wp_import.py                      -> version definitiva (solo rutas)
      python3 build_wp_import.py https://pruebas.dominio.com   -> version de pruebas (dominio delante)"""
import re, sys, json, html, pathlib, csv
from xml.sax.saxutils import escape

SRC = pathlib.Path(__file__).resolve().parent.parent / 'premier-electric'
OUT = pathlib.Path(__file__).resolve().parent
ORIGIN = 'https://techteamseolvit-cell.github.io/website-proposal/premier-electric/img/'   # donde WordPress descargara las fotos
UP = '/wp-content/uploads/2026/12/'      # ruta de la mediateca (ano/mes del archivo importado)
DATE = '2026-12-14 12:00:00'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
DOMAIN = args[0].rstrip('/') if args else ''
INLINE_CSS = '--css-dentro' in sys.argv   # version "solo importar": los estilos van dentro de cada pagina

# file, slug, keyword, SEO title, meta description
PAGES = [
 ('index.html','electrician-oklahoma-city','electrician Oklahoma City','Electrician Oklahoma City | Premier Electric LLC',
  'Electrician Oklahoma City homeowners trust for installation, panel upgrades, lighting, EV chargers and remodels. Licensed and insured. Get an estimate.'),
 ('about.html','about-premier-electric','about Premier Electric','About Premier Electric | Local Oklahoma City Electricians',
  'About Premier Electric: a locally owned Oklahoma City residential electrical contractor built on quality workmanship and personal service.'),
 ('projects.html','electrical-projects-oklahoma-city','electrical projects Oklahoma City','Electrical Projects Oklahoma City | Premier Electric',
  'Electrical projects Oklahoma City homeowners can see: custom lighting, panel work, remodels and new construction by Premier Electric. See the gallery.'),
 ('contact.html','contact-premier-electric','contact Premier Electric','Contact Premier Electric | Request an Estimate in OKC',
  'Contact Premier Electric to request an estimate for residential electrical work in Oklahoma City. Call (405) 856-3404 or send us a message today.'),
 ('svc-residential.html','residential-electrician-oklahoma-city','residential electrician Oklahoma City','Residential Electrician Oklahoma City | Premier Electric',
  'Residential electrician Oklahoma City families rely on for outlets, switches, fans and wiring done right. Licensed and insured. Get an estimate.'),
 ('svc-new-construction.html','new-construction-electrical-oklahoma-city','new construction electrical Oklahoma City','New Construction Electrical Oklahoma City | Premier Electric',
  'New construction electrical Oklahoma City builders trust: clean rough-in, code-compliant wiring and finish work through final trim. Get an estimate.'),
 ('svc-remodels.html','remodel-electrician-oklahoma-city','remodel electrician Oklahoma City','Remodel Electrician Oklahoma City | Premier Electric',
  'Remodel electrician Oklahoma City homeowners count on for kitchens, baths and living spaces, including panel upgrades. Request an estimate today.'),
 ('svc-lighting.html','lighting-installation-oklahoma-city','lighting installation Oklahoma City','Lighting Installation Oklahoma City | Premier Electric',
  'Lighting installation Oklahoma City homes love: recessed, cove, pendant and chandelier lighting designed to transform your space. Request an estimate.'),
 ('svc-ev-chargers.html','ev-charger-installation-oklahoma-city','EV charger installation Oklahoma City','EV Charger Installation Oklahoma City | Premier Electric',
  'EV charger installation Oklahoma City drivers rely on: safe, code-compliant Level 2 home charging with the right circuit and panel. Get an estimate.'),
 ('svc-repair.html','electrical-repair-oklahoma-city','electrical repair Oklahoma City','Electrical Repair Oklahoma City | Premier Electric',
  'Electrical repair Oklahoma City homeowners can trust: fast troubleshooting, fixes and maintenance for outlets, panels and wiring. Get an estimate.'),
]
SLUG = {p[0]: p[1] for p in PAGES}
TITLES = {}
for f,_,_,_,_ in PAGES:
    TITLES[f] = re.search(r'<h1[^>]*>(.*?)</h1>', (SRC/f).read_text(), re.S).group(1)

# ---- reglas de SEO (Yoast: descripcion 120-156; el cliente pide 5 menos => max 151; titulo max 60)
errors = []
for f,slug,kw,title,desc in PAGES:
    if len(title) > 60: errors.append(f'{f}: titulo {len(title)} > 60')
    if not title.lower().startswith(kw.lower()): errors.append(f'{f}: titulo no empieza por la palabra clave')
    if not (120 <= len(desc) <= 151): errors.append(f'{f}: descripcion {len(desc)} fuera de 120-151')
    if not desc.lower().startswith(kw.lower()): errors.append(f'{f}: descripcion no empieza por la palabra clave')
    if len(kw.split()) > 6: errors.append(f'{f}: palabra clave de mas de 6 palabras')
    if re.sub(r'[^a-z0-9]+','-',kw.lower()).strip('-') != slug: errors.append(f'{f}: slug distinto a la palabra clave')
    if '—' in title+desc or '–' in title+desc: errors.append(f'{f}: raya larga')
if errors: sys.exit('\n'.join(errors))

def rename(t):
    # Hello Elementor da estilo propio a .site-header y .site-footer (caja de 1140 px): usamos otros nombres
    return re.sub(r'\bsite-(header|footer)\b', r'pe-\1', t)

def wp_path(href):
    """pagina.html#x -> /slug/#x"""
    m = re.fullmatch(r'([\w-]+\.html)(#[\w-]*)?', href)
    if not m: return None
    f, frag = m.group(1), m.group(2) or ''
    if f == 'index.html': return DOMAIN + '/' + frag
    if f not in SLUG: raise SystemExit('enlace a pagina inexistente: ' + href)
    return f'{DOMAIN}/{SLUG[f]}/{frag}'

logo = re.sub(r'<\?xml[^>]*\?>\s*', '', (SRC/'img/logo-dark.svg').read_text()).strip()
logo = logo.replace('<svg ', '<svg width="150" height="133" ', 1)

images = set()
def convert_body(raw):
    body = raw[raw.index('<body>')+6: raw.rindex('</body>')]
    body = re.sub(r'<script src="js/main\.js[^"]*"></script>', '', body)
    body = re.sub(r'<img src="img/logo-dark\.svg"[^>]*>', lambda m: logo, body)
    body = re.sub(r'href="([^"]*)"', lambda m: f'href="{wp_path(m.group(1)) or m.group(1)}"', body)
    def img(m):
        images.add(m.group(1)); return DOMAIN + UP + m.group(1)
    body = re.sub(r'(?<![\w/.-])img/([\w.-]+\.webp)', img, body)
    head_schema = re.search(r'<script type="application/ld\+json">.*?</script>', raw, re.S)
    if head_schema:
        sc = head_schema.group(0)
        # schema.org pide direccion absoluta: con dominio se usa la mediateca, sin dominio se quita (se puede anadir luego en Yoast)
        sc = re.sub(r',"image":"img/([\w.-]+)"', (lambda m: (images.add(m.group(1)) or f',"image":"{DOMAIN}{UP}{m.group(1)}"')) if DOMAIN else '', sc)
        body = sc + body
    return rename(body.strip())

JS = rename((SRC/'js/main.js').read_text())
INLINE_JS = "<script>document.documentElement.classList.add('js');\n" + JS.replace('</script', '<\\/script') + "\n</script>"

def container(html_text):
    return [{
      "id": "a1b2c3d4", "elType": "container",
      "settings": {"content_width": "full", "width": {"unit":"%","size":100,"sizes":[]}, "boxed_width": {"unit":"px","size":3000,"sizes":[]}, "padding": {"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":True}, "flex_gap": {"unit":"px","size":0,"column":"0","row":"0"}},
      "elements": [{"id": "e5f6a7b8", "elType": "widget", "widgetType": "html", "settings": {"html": html_text}, "elements": []}],
      "isInner": False}]

def cdata(s):
    return '<![CDATA[' + s.replace(']]>', ']]]]><![CDATA[>') + ']]>'
def meta(k, v): return f'<wp:postmeta><wp:meta_key>{cdata(k)}</wp:meta_key><wp:meta_value>{cdata(v)}</wp:meta_value></wp:postmeta>'

# imagenes tambien usadas por el CSS
css = rename((SRC/'css/style.css').read_text())
for m in re.finditer(r'url\(\.\./img/([\w.-]+\.webp)\)', css): images.add(m.group(1))
FULLWIDTH = "\n/* Elementor: que el contenedor de la pagina ocupe todo el ancho (sin caja de 1140 px) */\n.elementor-element.e-con{--content-width:100%!important;--container-max-width:100%!important;max-width:100%!important;width:100%!important;padding:0!important;margin:0!important}\n.elementor-element.e-con>.e-con-inner{max-width:100%!important;padding:0!important}\n.elementor-widget-html,.elementor-widget-html>.elementor-widget-container{width:100%;max-width:100%}\n"
css_out = "@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Condensed:wght@500;600;700;800&display=swap');\n" + re.sub(r'url\(\.\./img/([\w.-]+)\)', lambda m: f'url({DOMAIN}{UP}{m.group(1)})', css) + FULLWIDTH

items, report = [], []
for n,(f,slug,kw,title,desc) in enumerate(PAGES):
    body = (('<style>' + css_out + '</style>\n') if INLINE_CSS else '') + convert_body((SRC/f).read_text()) + '\n' + INLINE_JS
    data = json.dumps(container(body), ensure_ascii=False, separators=(',',':'))
    json.loads(data)
    pid = 101 + n
    NOMBRES = {'index.html':'Home','about.html':'About Us','projects.html':'Projects','contact.html':'Contact',
               'svc-residential.html':'Residential Electrical','svc-new-construction.html':'New Construction','svc-remodels.html':'Remodels & Upgrades',
               'svc-lighting.html':'Lighting Installation','svc-ev-chargers.html':'EV Charger Installation','svc-repair.html':'Repairs & Maintenance'}
    name = NOMBRES[f]   # nombre que se ve en la lista de Paginas de WordPress
    metas = [('_wp_page_template','elementor_canvas'),('_elementor_edit_mode','builder'),('_elementor_template_type','wp-page'),('_elementor_version','3.25.0'),('_elementor_data',data),
             ('_yoast_wpseo_focuskw',kw),('_yoast_wpseo_title',title),('_yoast_wpseo_metadesc',desc),
             ('rank_math_focus_keyword',kw),('rank_math_title',title),('rank_math_description',desc)]
    items.append(f'''<item><title>{escape(name)}</title><link>{DOMAIN or "https://example.com"}/{slug}/</link><pubDate>Mon, 14 Dec 2026 12:00:00 +0000</pubDate><dc:creator>{cdata("admin")}</dc:creator><guid isPermaLink="false">{DOMAIN or "https://example.com"}/?page_id={pid}</guid><description></description><content:encoded>{cdata("")}</content:encoded><excerpt:encoded>{cdata("")}</excerpt:encoded><wp:post_id>{pid}</wp:post_id><wp:post_date>{cdata(DATE)}</wp:post_date><wp:post_date_gmt>{cdata(DATE)}</wp:post_date_gmt><wp:post_modified>{cdata(DATE)}</wp:post_modified><wp:post_modified_gmt>{cdata(DATE)}</wp:post_modified_gmt><wp:comment_status>{cdata("closed")}</wp:comment_status><wp:ping_status>{cdata("closed")}</wp:ping_status><wp:post_name>{cdata(slug)}</wp:post_name><wp:status>{cdata("publish")}</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>{n}</wp:menu_order><wp:post_type>{cdata("page")}</wp:post_type><wp:post_password>{cdata("")}</wp:post_password><wp:is_sticky>0</wp:is_sticky>{"".join(meta(k,v) for k,v in metas)}</item>''')
    report.append((f,name,slug,kw,title,len(title),desc,len(desc)))

for i,name in enumerate(sorted(images)):
    if not (SRC/'img'/name).exists(): sys.exit('falta imagen ' + name)
    aid = 201 + i; url = ORIGIN + name
    items.append(f'''<item><title>{escape(name.rsplit(".",1)[0])}</title><link>{url}</link><pubDate>Mon, 14 Dec 2026 12:00:00 +0000</pubDate><dc:creator>{cdata("admin")}</dc:creator><guid isPermaLink="false">{url}</guid><description></description><content:encoded>{cdata("")}</content:encoded><excerpt:encoded>{cdata("")}</excerpt:encoded><wp:post_id>{aid}</wp:post_id><wp:post_date>{cdata(DATE)}</wp:post_date><wp:post_date_gmt>{cdata(DATE)}</wp:post_date_gmt><wp:post_modified>{cdata(DATE)}</wp:post_modified><wp:post_modified_gmt>{cdata(DATE)}</wp:post_modified_gmt><wp:comment_status>{cdata("closed")}</wp:comment_status><wp:ping_status>{cdata("closed")}</wp:ping_status><wp:post_name>{cdata(name.rsplit(".",1)[0])}</wp:post_name><wp:status>{cdata("inherit")}</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>0</wp:menu_order><wp:post_type>{cdata("attachment")}</wp:post_type><wp:post_password>{cdata("")}</wp:post_password><wp:is_sticky>0</wp:is_sticky><wp:attachment_url>{cdata(url)}</wp:attachment_url></item>''')

site = DOMAIN or 'https://example.com'
xml = f'''<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel><title>Premier Electric</title><link>{site}</link><description></description><pubDate>Mon, 14 Dec 2026 12:00:00 +0000</pubDate><language>en-US</language><wp:wxr_version>1.2</wp:wxr_version><wp:base_site_url>{site}</wp:base_site_url><wp:base_blog_url>{site}</wp:base_blog_url>
<wp:author><wp:author_id>1</wp:author_id><wp:author_login>{cdata("admin")}</wp:author_login><wp:author_email>{cdata("admin@example.com")}</wp:author_email><wp:author_display_name>{cdata("admin")}</wp:author_display_name></wp:author>
<generator>build_wp_import.py</generator>
{chr(10).join(items)}
</channel></rss>
'''
tag = ('pruebas' if DOMAIN else 'final') + ('-solo-importar' if INLINE_CSS else '')
(OUT/f'premier-electric-{tag}.xml').write_text(xml, encoding='utf-8')
(OUT/'premier-electric-css-adicional.css').write_text(css_out, encoding='utf-8')
with open(OUT/'seo-premier-electric.csv','w',newline='',encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['Archivo','Pagina','Slug','Palabra clave','Metatitulo','Car. titulo','Metadescripcion','Car. descripcion']); w.writerows(report)
print(f'{len(PAGES)} paginas, {len(images)} imagenes ->', f'premier-electric-{tag}.xml')
