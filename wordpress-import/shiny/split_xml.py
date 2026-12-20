"""Parte shiny-construction-import.xml en archivos < 1.8 MB (limite tipico de subida de 2 MB)."""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent
x = (here/'shiny-construction-import.xml').read_text(encoding='utf8')
i = x.index('<item>'); j = x.rindex('</item>') + 7
head, items, tail = x[:i], re.findall(r'<item>.*?</item>', x[i:j], re.S), x[j:]
pages = [t for t in items if '<wp:post_type><![CDATA[page]]>' in t]
media = [t for t in items if '<wp:post_type><![CDATA[attachment]]>' in t]
LIM = 1_800_000
out = here/'partes'; out.mkdir(exist_ok=True)
for f in out.glob('*.xml'): f.unlink()
groups, cur, size = [], [], 0
for p in pages:
    if cur and size + len(p.encode()) > LIM: groups.append(cur); cur, size = [], 0
    cur.append(p); size += len(p.encode())
groups.append(cur)
# la primera parte lleva ademas los archivos (fotos y videos), que son ligeros
groups[0] = groups[0] + media if sum(len(t.encode()) for t in groups[0] + media) < LIM else groups[0]
if not all(m in groups[0] for m in media): groups.insert(0, media)
for n, g in enumerate(groups, 1):
    (out/f'shiny-parte-{n}.xml').write_text(head + '\n'.join(g) + tail, encoding='utf8')
    names = re.findall(r'<wp:post_name><!\[CDATA\[([^\]]*)\]\]>(?:(?!</item>).)*?<wp:post_type><!\[CDATA\[page\]', ''.join(g), re.S)
    print(n, round(len((head+''.join(g)+tail).encode())/1e6, 2), 'MB', len(g), 'items')
