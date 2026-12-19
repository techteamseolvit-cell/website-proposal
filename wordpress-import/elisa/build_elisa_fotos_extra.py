#!/usr/bin/env python3
"""XML con solo fotos extra del cliente (Biblioteca de medios). Uso: python3 build_elisa_fotos_extra.py"""
import pathlib
from xml.sax.saxutils import escape
HERE=pathlib.Path(__file__).resolve().parent
SRC=HERE.parent.parent/'elisa-home-solution'/'photos'
ORIGIN='https://techteamseolvit-cell.github.io/website-proposal/elisa-home-solution/photos/'
DATE='2026-12-19 12:00:00'
def cdata(s): return '<![CDATA[' + s.replace(']]>', ']]]]><![CDATA[>') + ']]>'

items=[]
for i,p in enumerate(sorted(SRC.glob('*.webp'))):
    name=p.name; aid=1001+i; url=ORIGIN+name; stem=name.rsplit('.',1)[0]
    items.append(f'''<item><title>{escape(stem)}</title><link>{url}</link><pubDate>Sat, 19 Dec 2026 12:00:00 +0000</pubDate><dc:creator>{cdata("admin")}</dc:creator><guid isPermaLink="false">{url}</guid><description></description><content:encoded>{cdata("")}</content:encoded><excerpt:encoded>{cdata("")}</excerpt:encoded><wp:post_id>{aid}</wp:post_id><wp:post_date>{cdata(DATE)}</wp:post_date><wp:post_date_gmt>{cdata(DATE)}</wp:post_date_gmt><wp:post_modified>{cdata(DATE)}</wp:post_modified><wp:post_modified_gmt>{cdata(DATE)}</wp:post_modified_gmt><wp:comment_status>{cdata("closed")}</wp:comment_status><wp:ping_status>{cdata("closed")}</wp:ping_status><wp:post_name>{cdata(stem)}</wp:post_name><wp:status>{cdata("inherit")}</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>0</wp:menu_order><wp:post_type>{cdata("attachment")}</wp:post_type><wp:post_password>{cdata("")}</wp:post_password><wp:is_sticky>0</wp:is_sticky><wp:attachment_url>{cdata(url)}</wp:attachment_url></item>''')
site='https://example.com'
xml=f'''<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel><title>Elisa Home Solution</title><link>{site}</link><description></description><pubDate>Sat, 19 Dec 2026 12:00:00 +0000</pubDate><language>en-US</language><wp:wxr_version>1.2</wp:wxr_version><wp:base_site_url>{site}</wp:base_site_url><wp:base_blog_url>{site}</wp:base_blog_url>
<wp:author><wp:author_id>1</wp:author_id><wp:author_login>{cdata("admin")}</wp:author_login><wp:author_email>{cdata("admin@example.com")}</wp:author_email><wp:author_display_name>{cdata("admin")}</wp:author_display_name></wp:author>
<generator>build_elisa_wp.py</generator>
{chr(10).join(items)}
</channel></rss>
'''
(HERE/'elisa-fotos-extra-importar.xml').write_text(xml,encoding='utf-8')
print(len(items),'fotos')
