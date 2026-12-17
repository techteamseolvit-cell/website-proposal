#!/usr/bin/env python3
"""Genera el XML de importacion de WordPress (Elementor, 1 widget HTML por pagina) a partir del
sitio vivo webproposal.oneempire.org (paginas ya renderizadas en oe2/*.json).
Uso: python3 build_shiny.py [--local]   (--local: imagenes apuntan a /wp-content/... sin hospedar)"""
import json, re, os, sys, subprocess, hashlib, html as htmlmod, csv
from pathlib import Path
from PIL import Image

SCR = Path('/tmp/claude-0/s/923141256833/scratchpad')
PAGES_DIR = SCR/'oe2'
CACHE = SCR/'oe_cache'; CACHE.mkdir(exist_ok=True)
REPO = Path('/home/user/website-proposal')
ASSETS = REPO/'shiny-construction'/'img'; ASSETS.mkdir(parents=True, exist_ok=True)
OUT = REPO/'wordpress-import'/'shiny'; OUT.mkdir(exist_ok=True)
SRC = 'https://webproposal.oneempire.org'
ORIGIN = 'https://techteamseolvit-cell.github.io/website-proposal/shiny-construction/img/'
UP = '/wp-content/uploads/2026/12/'
DATE = '2026-12-17 12:00:00'
VID_DIR = SCR/'videos-optimizados'

PAGES = [  # archivo json, slug en WP, nombre en la lista de paginas
    ('home', 'home', 'Home'),
    ('roofing-contractor-about-us-new-haven-ct', 'roofing-contractor-about-us-new-haven-ct', 'About Us'),
    ('construction-projects-new-haven-ct', 'construction-projects-new-haven-ct', 'Projects'),
    ('general-contractor-new-haven-2', 'general-contractor-new-haven-2', 'Contact'),
    ('additions-expansions', 'additions-expansions', 'Additions & Expansions'),
    ('concrete-new-haven', 'concrete-new-haven', 'Concrete'),
    ('paver-patios-new-haven-ct', 'paver-patios-new-haven-ct', 'Paver Patios'),
    ('remodeling-services-new-haven', 'remodeling-services-new-haven', 'Remodeling Services'),
    ('roofing-contractor-new-haven', 'roofing-contractor-new-haven', 'Roofing Services'),
    ('siding-installations-new-haven', 'siding-installations-new-haven', 'Siding Installations'),
    ('thanks-you', 'thanks-you', 'Thank You'),
]
SLUGMAP = {}  # url origen -> slug WP (para reescribir enlaces)
for f, slug, _ in PAGES:
    SLUGMAP[f] = slug

SKIP_IDS = {'godaddy-styles-css', 'wp-components-css', 'wp-theme-css', 'wp-emoji-styles-inline-css',
            'wp-img-auto-sizes-contain-inline-css', 'admin-bar-css', 'dashicons-css', 'wp-block-library-css'}
GFONTS_EXTRA = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
                '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap">')

def curl(url, binary=False):
    p = CACHE/hashlib.md5(url.encode()).hexdigest()
    if not p.exists():
        subprocess.run(['curl', '-s', '-L', '-m', '90', '-o', str(p), url], check=False)
    return p

# ------------------------------------------------------------------ imagenes
IMG_RE = re.compile(r'https?:(?:\\?/){2}webproposal\.oneempire\.org(?:\\?/)wp-content(?:\\?/)uploads(?:\\?/)([\w./%-]+?\.(?:jpe?g|png|webp|gif|svg|mp4|mov|webm|json))', re.I)
IMGMAP = {}   # base 'YYYY/MM/name.ext' -> nuevo nombre
NEWNAMES = {}
def base_of(rel):
    return re.sub(r'-\d+x\d+(\.\w+)$', r'\1', rel)

VARS = {}
def new_name_for(rel):
    b = base_of(rel)
    VARS.setdefault(b, set()).add(rel)
    if b in IMGMAP: return IMGMAP[b]
    stem, ext = os.path.splitext(os.path.basename(b))
    ext = ext.lower()
    if ext == '.mov': ext = '.mp4'
    elif ext in ('.jpg', '.jpeg', '.png'): ext = '.webp'
    stem = re.sub(r'-scaled$', '-lg', stem)  # WordPress renombra a '-scaled-1' los archivos que terminan en -scaled
    nm = stem + ext
    if nm in NEWNAMES and NEWNAMES[nm] != b:
        nm = b.split('/')[0] + '-' + b.split('/')[1] + '-' + nm
    NEWNAMES[nm] = b; IMGMAP[b] = nm
    return nm

def produce(b, nm):
    """Descarga el original y lo guarda optimizado en ASSETS."""
    dest = ASSETS/nm
    if dest.exists(): return
    ext = os.path.splitext(b)[1].lower()
    if ext in ('.mp4', '.mov'):
        vn = os.path.splitext(os.path.basename(b))[0] + '.mp4'
        src = VID_DIR/vn
        if not src.exists(): sys.exit('falta video optimizado ' + vn)
        dest.write_bytes(src.read_bytes()); return
    if ext == '.json':
        return
    f = curl(f'{SRC}/wp-content/uploads/{b}')
    if not f.exists() or f.stat().st_size < 100 or f.read_bytes()[:1] == b'<':
        f = None
        for v in sorted(VARS.get(b, []), key=lambda x: -len(x)):
            g = curl(f'{SRC}/wp-content/uploads/{v}')
            if g.exists() and g.stat().st_size > 100 and g.read_bytes()[:1] != b'<': f = g; break
        if f is None: return 'MISSING'
    raw = f.read_bytes()
    if ext in ('.gif', '.svg'):
        dest.write_bytes(raw); return
    im = Image.open(f)
    w, h = im.size
    if max(w, h) > 1920 or f.stat().st_size > 350_000 or ext != '.webp':
        if max(w, h) > 1920:
            r = 1920 / max(w, h); im = im.resize((round(w*r), round(h*r)), Image.LANCZOS)
        has_alpha = im.mode in ('RGBA', 'LA', 'P') and ('transparency' in im.info or im.mode in ('RGBA', 'LA'))
        im = im.convert('RGBA' if has_alpha else 'RGB')
        im.save(dest, 'WEBP', quality=80, method=6)
        # si no mejoro, conserva el original (si ya era webp)
        if ext == '.webp' and dest.stat().st_size >= f.stat().st_size and max(w, h) <= 1920:
            dest.write_bytes(raw)
    else:
        dest.write_bytes(raw)

def map_urls(text):
    def sub(m):
        rel = m.group(1)
        nm = new_name_for(rel)
        esc = '\\/' in m.group(0)
        out = (UP + nm)
        return out.replace('/', '\\/') if esc else out
    return IMG_RE.sub(sub, text)

# ------------------------------------------------------------------ CSS
def process_css(css, base_url):
    css = css.replace('@charset "UTF-8";', '')
    def url_sub(m):
        u = m.group(2).strip()
        if u.startswith('data:') or u.startswith('#'): return m.group(0)
        if not re.match(r'https?:', u):
            from urllib.parse import urljoin
            u = urljoin(base_url, u)
        u = re.sub(r'\?ver=[\w.]+', '', u) if 'webproposal' in u else u
        return f'url({m.group(1)}{u}{m.group(1)})'
    css = re.sub(r'url\((["\']?)([^)"\']+)\1\)', url_sub, css)
    css = map_urls(css)
    # recursos de plugins / temas / includes: se leen del propio WordPress de destino
    css = css.replace(SRC + '/', '/')
    return css

import base64
def icon_css(body):
    used = sorted(set(re.findall(r'icon icon-([A-Za-z0-9-]+)', body)))
    if not used: return ''
    css = curl(SRC + '/wp-content/plugins/elementskit-lite/modules/elementskit-icon-pack/assets/css/ekiticons.css?ver=4.5.0').read_text()
    from fontTools import subset
    from fontTools.ttLib import TTFont
    import io
    cps = []
    for n in used:
        m = re.search(r'\.icon\.icon-' + re.escape(n) + r'::before\{content:"\\([0-9a-f]+)"\}', css)
        if m: cps.append(int(m.group(1), 16))
    fp = curl(SRC + '/wp-content/plugins/elementskit-lite/modules/elementskit-icon-pack/assets/fonts/elementskit.woff?itek3h')
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = []; opts.name_IDs = []; opts.notdef_outline = True
    f = TTFont(str(fp)); sub = subset.Subsetter(opts); sub.populate(unicodes=cps); sub.subset(f)
    buf = io.BytesIO(); f.flavor = 'woff2'; f.save(buf)
    font = base64.b64encode(buf.getvalue()).decode()
    out = '@font-face{font-family:elementskit;src:url(data:font/woff2;base64,' + font + ') format("woff2");font-weight:400;font-style:normal;font-display:swap}'
    out += '.elementor-widget .icon::before{font-family:elementskit!important;font-style:normal;font-weight:400;font-variant:normal;text-transform:none;line-height:1;-webkit-font-smoothing:antialiased}'
    for n in used:
        m = re.search(r'\.icon\.icon-' + re.escape(n) + r'::before\{content:"(\\[0-9a-f]+)"\}', css)
        if m: out += '.icon.icon-%s::before{content:"%s"}' % (n, m.group(1))
        else: print('ICONO SIN REGLA', n)
    return out

def build_css(nodes):
    chunks, links = [], []
    seen = set()
    for n in nodes:
        nid = n.get('id', '')
        if nid in SKIP_IDS: continue
        if 'href' in n:
            h = n['href']
            if 'fonts.googleapis.com' in h:
                links.append(h); continue
            if 'google-fonts/css/montserrat' in h: continue
            if 'ekiticons' in h or 'godaddy' in h: continue
            f = curl(h); css = f.read_text(errors='ignore')
            chunks.append(process_css(css, h.split('?')[0]))
        else:
            css = n['css']
            if not css.strip(): continue
            chunks.append(process_css(css, SRC + '/'))
    link_html = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>' + \
        ''.join(f'<link rel="stylesheet" href="{htmlmod.escape(l)}">' for l in links) + \
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap">'
    return link_html, '\n'.join(chunks)

OVERRIDES = """
/* ---- ajustes para vivir dentro de un widget HTML de Elementor Canvas ---- */
.elementor-element-a1b2c3d4{--content-width:100%!important;--container-max-width:100%!important;--padding-top:0px!important;--padding-bottom:0px!important;--padding-left:0px!important;--padding-right:0px!important;max-width:100%!important;width:100%!important;padding:0!important;margin:0!important;--gap:0px!important}
.elementor-element-a1b2c3d4>.e-con-inner{max-width:100%!important;padding:0!important}
.elementor-element-a1b2c3d4 .elementor-element-e5f6a7b8{width:100%;max-width:100%;margin:0}
.elementor-widget-html,.elementor-widget-html>.elementor-widget-container{width:100%;max-width:100%}
.pe-root{width:100%}
.pe-root header.elementor-location-header{position:sticky;top:0;z-index:999}
.pe-root .elementor-sticky{position:static!important}
.pe-root .elementor-nav-menu--main .menu-item-has-children{position:relative}
.pe-root .elementor-nav-menu--main .menu-item-has-children>ul.sub-menu{display:none;position:absolute;left:0;top:100%;z-index:9999;width:max-content;min-width:14em}
.pe-root .elementor-nav-menu--main .menu-item-has-children.pe-open>ul.sub-menu{display:block}
.pe-root .elementor-nav-menu--dropdown.elementor-nav-menu__container{position:absolute}
.pe-root .elementor-menu-toggle{cursor:pointer}
/* ventana emergente del formulario (reemplaza el popup de Elementor Pro) */
.pe-pop{position:fixed;inset:0;z-index:100000;display:none;align-items:center;justify-content:center;background:rgba(0,0,0,.6);padding:16px}
.pe-pop.on{display:flex}
.pe-pop__box{position:relative;background:#fff;border-radius:14px;width:min(640px,100%);max-height:92vh;overflow:auto;padding:28px 18px 18px}
.pe-pop .pe-pop__x{position:absolute;right:10px;top:6px;border:0!important;background:none!important;box-shadow:none!important;font-size:32px;line-height:1;cursor:pointer;color:#222!important;padding:4px 10px!important;width:auto;height:auto;border-radius:0}
.pe-pop .elementor-location-popup{display:block!important;width:100%;min-height:0}
.pe-pop .elementor-location-popup .e-con,.pe-pop .elementor-location-popup .e-con-inner{width:100%;max-width:100%;height:auto;min-height:0}
.pe-pop .elementor-widget-html{width:100%}
.pe-pop__box .elementor-location-popup,.pe-pop__box .elementor-location-popup *{max-width:100%}
.pe-pop__box iframe{display:block;width:100%;height:640px!important;min-height:640px;border:0}
"""

JS = r"""
(function(){
var d=document,b=d.body;
var BC=%BODYCLASS%;
BC.split(' ').forEach(function(c){if(c&&!/^(ast-desktop|ast-mobile|ast-tablet|home|page-id-\d+|elementor-page-\d+|wp-theme-astra|e--ua-.*)$/.test(c))b.classList.add(c)});
b.classList.add(innerWidth>921?'ast-desktop':'ast-mobile');
var root=d.querySelector('.pe-root');if(!root)return;
/* menu: submenu en escritorio */
root.querySelectorAll('.elementor-nav-menu--main .menu-item-has-children').forEach(function(li){
 var a=li.querySelector(':scope>a');
 li.addEventListener('mouseenter',function(){if(innerWidth>1024)li.classList.add('pe-open')});
 li.addEventListener('mouseleave',function(){li.classList.remove('pe-open')});
 if(a)a.addEventListener('click',function(e){e.preventDefault();li.classList.toggle('pe-open')});
});
/* menu movil (hamburguesa) */
var tg=root.querySelector('.elementor-menu-toggle'),dd=root.querySelector('nav.elementor-nav-menu--dropdown');
function place(){if(!dd||!tg)return;var r=tg.getBoundingClientRect(),w=root.getBoundingClientRect();dd.style.width=innerWidth+'px';dd.style.left=(-(r.left-w.left))+'px';dd.style.top=tg.offsetHeight+'px'}
function setOpen(on){if(!tg||!dd)return;tg.classList.toggle('elementor-active',on);tg.setAttribute('aria-expanded',on);dd.setAttribute('aria-hidden',!on);place();dd.style.setProperty('--menu-height',on?dd.scrollHeight+'px':'0');}
if(tg){tg.addEventListener('click',function(){setOpen(!tg.classList.contains('elementor-active'))});
 tg.addEventListener('keydown',function(e){if(e.key=='Enter'||e.key==' '){e.preventDefault();tg.click()}})}
if(dd){dd.querySelectorAll('li.menu-item-has-children>a').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var li=a.parentNode;var sub=li.querySelector(':scope>ul');var open=li.classList.toggle('pe-sub');if(sub)sub.style.display=open?'block':'none';dd.style.setProperty('--menu-height',dd.scrollHeight+'px')})});
 dd.querySelectorAll('a[href]:not([href="#"])').forEach(function(a){a.addEventListener('click',function(){setOpen(false)})})}
addEventListener('resize',function(){if(tg&&tg.classList.contains('elementor-active'))place()});
/* ventana del formulario */
var pop=d.querySelector('.pe-pop');
if(pop){var close=function(){pop.classList.remove('on')};
 d.querySelectorAll('a[href*="elementor-action"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();pop.classList.add('on')})});
 pop.addEventListener('click',function(e){if(e.target===pop)close()});pop.querySelector('.pe-pop__x').addEventListener('click',close);
 d.addEventListener('keydown',function(e){if(e.key=='Escape')close()});}
/* animaciones al entrar en pantalla (Elementor las oculta hasta que hay JS) */
d.querySelectorAll('.elementor-invisible').forEach(function(e){e.classList.remove('elementor-invisible')});
/* lottie */
%LOTTIE%
})();
"""

LOTTIE_JS = r"""
var lw=root.querySelectorAll('.elementor-widget-lottie');
if(lw.length){var s=d.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js';s.onload=function(){
 var data=%LOTTIEDATA%;lw.forEach(function(w){var c=w.querySelector('.e-lottie__animation')||w;c.innerHTML='';lottie.loadAnimation({container:c,renderer:'svg',loop:true,autoplay:true,animationData:data})})};d.body.appendChild(s)}
"""

def convert_page(f):
    d = json.load(open(PAGES_DIR/f'{f}.json'))
    h = d['page']
    h = re.sub(r'^\s*<body[^>]*>', '', h); h = re.sub(r'</body>\s*$', '', h)
    # animaciones: Elementor oculta con 'elementor-invisible' hasta que corre su JS
    h = re.sub(r'\s(srcset|sizes)="[^"]*"', '', h)
    h = re.sub(r'(<nav class="elementor-nav-menu--dropdown[^>]*?) style="[^"]*"', r'\1', h)
    h = h.replace('class="elementor-sticky"', '').replace(' elementor-sticky', '')
    h = re.sub(r'\sdata-smartmenus-id="[^"]*"', '', h)
    # enlaces internos -> rutas relativas
    def link_sub(m):
        u = m.group(1).rstrip('/')
        slug = u.replace(SRC, '').strip('/')
        if slug == '': return 'href="/"'
        for k, v in SLUGMAP.items():
            if slug == k: return f'href="/{v}/"'
        return m.group(0)
    h = re.sub(r'href="(https://webproposal\.oneempire\.org(?:/[^"#?]*)?)"', link_sub, h)
    h = h.replace('href="https://webproposal.oneempire.org"', 'href="/"')
    popup = d.get('popup', '')
    if not popup:
        raw = (SCR/'oe'/'home.html').read_text()
        i = raw.find('<div data-elementor-type="popup"')
        j = raw.find('<script', i)
        popup = raw[i:j].strip()
    return d, h, popup

def main():
    local = '--local' in sys.argv
    items = []; seo = []
    lottie_json = None
    for n, (f, slug, name) in enumerate(PAGES):
        d, body, popup = convert_page(f)
        link_html, css = build_css(d['nodes']); css += icon_css(body)
        has_lottie = False  # el JSON del lottie da 404 en el sitio original: queda vacio igual que alli
        body = map_urls(body); popup = map_urls(popup)
        body = body.replace(UP + 'logof-Editado-scaled.webp', UP + 'shiny187.webp')  # el logo original da 404; se usa el logo del header
        popup = re.sub(r'\s(srcset|sizes)="[^"]*"', '', popup)
        popup_html = ''
        if popup:
            popup_html = '<div class="pe-pop"><div class="pe-pop__box"><button class="pe-pop__x" aria-label="Close">&times;</button>' + popup + '</div></div>'
        lot_js = ''
        if has_lottie:
            if lottie_json is None:
                lottie_json = json.dumps(json.load(open(curl(SRC + '/wp-content/uploads/2025/09/Mouse-Scroll.json'))), separators=(',', ':'))
            lot_js = LOTTIE_JS.replace('%LOTTIEDATA%', lottie_json)
        js = JS.replace('%BODYCLASS%', json.dumps(d['bodyClass'])).replace('%LOTTIE%', lot_js)
        widget = (link_html + '<style>\n' + css + OVERRIDES + '\n</style>\n<div class="pe-root">' + body + '</div>' + popup_html +
                  '\n<script>' + js + '</script>')
        data = json.dumps([{
            "id": "a1b2c3d4", "elType": "container",
            "settings": {"content_width": "full", "width": {"unit": "%", "size": 100, "sizes": []}, "boxed_width": {"unit": "px", "size": 3000, "sizes": []}, "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}, "flex_gap": {"unit": "px", "size": 0, "column": "0", "row": "0"}},
            "elements": [{"id": "e5f6a7b8", "elType": "widget", "widgetType": "html", "settings": {"html": widget}, "elements": []}],
            "isInner": False}], ensure_ascii=False, separators=(',', ':'))
        json.loads(data)
        title = re.sub(r'\s+', ' ', d['title']).strip(); desc = d.get('desc', '')
        pid = 101 + n
        metas = [('_wp_page_template', 'elementor_canvas'), ('_elementor_edit_mode', 'builder'), ('_elementor_template_type', 'wp-page'), ('_elementor_version', '3.25.0'),
                 ('_elementor_data', data), ('_yoast_wpseo_title', title), ('_yoast_wpseo_metadesc', desc), ('rank_math_title', title), ('rank_math_description', desc)]
        if d.get('robots', '').startswith('noindex'): metas.append(('rank_math_robots', 'a:1:{i:0;s:7:"noindex";}'))
        items.append(item_xml(pid, name, slug, 'page', n, metas, publish=True))
        seo.append((f, name, slug, title, len(title), desc, len(desc), len(widget)))
        print(f, 'widget KB', len(widget)//1024)
    # paginas extra: Offer y Request Received (build_offer.py)
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import build_offer
    extra_items, extra_seo = build_offer.make_pages(150, len(PAGES))
    items += extra_items; seo += extra_seo
    # archivos (imagenes y videos)
    missing = []
    for b, nm in sorted(IMGMAP.items(), key=lambda x: x[1]):
        if nm.endswith('.json'): continue
        if produce(b, nm) == 'MISSING': missing.append(b)
    print('MISSING', missing)
    for i, (b, nm) in enumerate(sorted(IMGMAP.items(), key=lambda x: x[1])):
        if nm.endswith('.json') or not (ASSETS/nm).exists(): continue
        url = ORIGIN + nm
        items.append(item_xml(201 + i, os.path.splitext(nm)[0], os.path.splitext(nm)[0], 'attachment', 0, [], url=url))
    site = 'https://example.com'
    xml = f'''<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel><title>Shiny Construction LLC</title><link>{site}</link><description></description><language>en-US</language><wp:wxr_version>1.2</wp:wxr_version><wp:base_site_url>{site}</wp:base_site_url><wp:base_blog_url>{site}</wp:base_blog_url>
<wp:author><wp:author_id>1</wp:author_id><wp:author_login>{cdata("admin")}</wp:author_login><wp:author_email>{cdata("admin@example.com")}</wp:author_email><wp:author_display_name>{cdata("admin")}</wp:author_display_name></wp:author>
<generator>build_shiny.py</generator>
{chr(10).join(items)}
</channel></rss>
'''
    (OUT/'shiny-construction-import.xml').write_text(xml, encoding='utf-8')
    with open(OUT/'seo-shiny-construction.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['Origen', 'Pagina', 'Slug', 'Titulo', 'Car', 'Descripcion', 'Car', 'KB widget']); w.writerows(seo)
    tot = sum(p.stat().st_size for p in ASSETS.iterdir())
    print(len(PAGES), 'paginas;', len(list(ASSETS.iterdir())), 'archivos', round(tot/1e6, 1), 'MB; xml', round(len(xml)/1e6, 1), 'MB')

def cdata(s): return '<![CDATA[' + s.replace(']]>', ']]]]><![CDATA[>') + ']]>'
def meta(k, v): return f'<wp:postmeta><wp:meta_key>{cdata(k)}</wp:meta_key><wp:meta_value>{cdata(v)}</wp:meta_value></wp:postmeta>'
def item_xml(pid, title, slug, typ, n, metas, publish=False, url=''):
    link = url or f'{"https://example.com"}/{slug}/'
    extra = f'<wp:attachment_url>{cdata(url)}</wp:attachment_url>' if url else ''
    return (f'<item><title>{htmlmod.escape(title)}</title><link>{link}</link><pubDate>Thu, 17 Dec 2026 12:00:00 +0000</pubDate><dc:creator>{cdata("admin")}</dc:creator>'
            f'<guid isPermaLink="false">{url or "https://example.com/?page_id=%d" % pid}</guid><description></description><content:encoded>{cdata("")}</content:encoded><excerpt:encoded>{cdata("")}</excerpt:encoded>'
            f'<wp:post_id>{pid}</wp:post_id><wp:post_date>{cdata(DATE)}</wp:post_date><wp:post_date_gmt>{cdata(DATE)}</wp:post_date_gmt><wp:post_modified>{cdata(DATE)}</wp:post_modified><wp:post_modified_gmt>{cdata(DATE)}</wp:post_modified_gmt>'
            f'<wp:comment_status>{cdata("closed")}</wp:comment_status><wp:ping_status>{cdata("closed")}</wp:ping_status><wp:post_name>{cdata(slug)}</wp:post_name><wp:status>{cdata("publish" if publish else "inherit")}</wp:status>'
            f'<wp:post_parent>0</wp:post_parent><wp:menu_order>{n}</wp:menu_order><wp:post_type>{cdata(typ)}</wp:post_type><wp:post_password>{cdata("")}</wp:post_password><wp:is_sticky>0</wp:is_sticky>{"".join(meta(k, v) for k, v in metas)}{extra}</item>')

if __name__ == '__main__':
    main()
