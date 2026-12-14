import sys, re, json, xml.etree.ElementTree as ET
f = sys.argv[1]; ns={'wp':'http://wordpress.org/export/1.2/'}
root = ET.parse(f).getroot()   # falla si el XML esta mal formado
items = root.findall('./channel/item'); pages=[i for i in items if i.find('wp:post_type',ns).text=='page']; atts=[i for i in items if i.find('wp:post_type',ns).text=='attachment']
print('paginas',len(pages),'adjuntos',len(atts))
slugs={p.find('wp:post_name',ns).text for p in pages}; names={a.find('wp:attachment_url',ns).text.rsplit('/',1)[1] for a in atts}
bad=0
for p in pages:
    m={x.find('wp:meta_key',ns).text:x.find('wp:meta_value',ns).text for x in p.findall('wp:postmeta',ns)}
    d=json.loads(m['_elementor_data']); w=d[0]['elements'][0]; assert d[0]['elType']=='container' and w['widgetType']=='html' and len(d[0]['elements'])==1
    h=w['settings']['html']; s=p.find('wp:post_name',ns).text; kw=m['_yoast_wpseo_focuskw']
    assert m['_elementor_edit_mode']=='builder' and m['_elementor_template_type']=='wp-page' and m['_elementor_version']=='3.25.0' and m['_wp_page_template']=='elementor_canvas'
    t,dsc=m['_yoast_wpseo_title'],m['_yoast_wpseo_metadesc']
    assert (m['rank_math_title'],m['rank_math_description'],m['rank_math_focus_keyword'])==(t,dsc,kw)
    ok = len(t)<=60 and 120<=len(dsc)<=151 and t.lower().startswith(kw.lower()) and dsc.lower().startswith(kw.lower())
    hrefs=re.findall(r'href="([^"]*)"',h)
    internal=[x for x in hrefs if x.startswith('/') ]
    badl=[x for x in hrefs if '.html' in x or (x.startswith('/') and x.split('#')[0].strip('/') not in slugs|{''})]
    imgs=re.findall(r'/wp-content/uploads/2026/12/([\w.-]+)',h)
    miss=[i for i in imgs if i not in names]
    rel=re.findall(r'(?<![\w/.-])img/[\w.-]+',h)
    print(f"{s:45} t={len(t)} d={len(dsc)} seo={'OK' if ok else 'MAL'} enlacesMalos={badl} imgFaltan={miss} imgRelativas={len(rel)} json=OK")
    bad+= (not ok)+len(badl)+len(miss)+len(rel)
print('PROBLEMAS:',bad); sys.exit(1 if bad else 0)
