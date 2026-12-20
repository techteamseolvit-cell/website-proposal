import sys, re, json, xml.etree.ElementTree as ET
f = sys.argv[1]; ns = {'wp': 'http://wordpress.org/export/1.2/'}
root = ET.parse(f).getroot()   # falla si el XML esta mal formado
items = root.findall('./channel/item')
pages = [i for i in items if i.find('wp:post_type', ns).text == 'page']; atts = [i for i in items if i.find('wp:post_type', ns).text == 'attachment']
print('paginas', len(pages), 'adjuntos', len(atts))
slugs = {p.find('wp:post_name', ns).text for p in pages}; names = {a.find('wp:attachment_url', ns).text.rsplit('/', 1)[1] for a in atts}
bad = 0
for p in pages:
    m = {x.find('wp:meta_key', ns).text: x.find('wp:meta_value', ns).text for x in p.findall('wp:postmeta', ns)}
    d = json.loads(m['_elementor_data']); els = d[0]['elements']
    assert d[0]['elType'] == 'container' and els[0]['widgetType'] == 'html'
    sc = [e for e in els if e['widgetType'] == 'shortcode']
    h = ''.join(e['settings'].get('html', '') for e in els if e['widgetType'] == 'html'); s = p.find('wp:post_name', ns).text; kw = m['_yoast_wpseo_focuskw']
    assert m['_elementor_edit_mode'] == 'builder' and m['_elementor_template_type'] == 'wp-page' and m['_wp_page_template'] == 'elementor_canvas'
    t, dsc = m['_yoast_wpseo_title'], m['_yoast_wpseo_metadesc']
    ok = len(t) <= 55 and 120 <= len(dsc) <= 151 and t.lower().startswith(kw.lower()) and dsc.lower().startswith(kw.lower()) and len(kw.split()) <= 6
    hrefs = re.findall(r'href="([^"]*)"', h)
    badl = [x for x in hrefs if '.html' in x or (x.startswith('/') and x.split('#')[0].strip('/') not in slugs | {''})]
    imgs = re.findall(r'/wp-content/uploads/2026/12/([\w.-]+)', h)
    miss = sorted({i for i in imgs if i not in names})
    rel = re.findall(r'(?<![\w/.-])(?:\.\./)*img/[\w.-]+', h)
    dashes = len(re.findall('[\u2014\u2013]', h))
    n1 = len(re.findall(r'<h1[ >]', h))
    want_sc = s in ('roofing-contractor-brockton', 'about-elisa-home-solution')
    sc_ok = (len(sc) == 1 and sc[0]['settings']['shortcode'] == '[trustindex no-registration=google]') if want_sc else (len(sc) == 0)
    opens, closes = len(re.findall(r'<main[ >]', h)), len(re.findall(r'</main>', h))
    print(f"{s:34} titulo={len(t):2} desc={len(dsc):3} seo={'OK' if ok else 'MAL'} h1={n1} enlacesMalos={badl} imgFaltan={miss} imgRelativas={len(rel)} rayas={dashes} shortcode={'OK' if sc_ok else 'MAL'} main={opens}/{closes}")
    bad += (not ok) + len(badl) + len(miss) + len(rel) + dashes + (n1 != 1) + (not sc_ok) + (opens != closes)
print('PROBLEMAS:', bad); sys.exit(1 if bad else 0)
