#!/usr/bin/env python3
"""Print the OG card list (slug, H1, kicker) for og.js, read from the registry and built pages."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build import PAGES, ROOT, slug_for  # noqa: E402

KICKERS = [
    ('/work/', 'Case study'), ('/guides/', 'Guide'), ('/research/', 'Research'), ('-web-design/', 'Where we work'),
    ('-websites/', 'Websites by industry'),
]

out = []
for p in PAGES:
    if p.get('og_image'):
        continue  # these pages reuse another page's card
    fp = os.path.join(ROOT, p['file'])
    if not os.path.exists(fp):
        continue
    m = re.search(r'<h1[^>]*>(.*?)</h1>', open(fp, encoding='utf-8').read(), re.S)
    h1 = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else p['title'].split(' | ')[0]
    h1 = h1.replace('&#x27;', '’').replace('&amp;', '&').replace("'", '’').replace('&nbsp;', '\u00a0')
    kicker = 'Elimenti'
    for frag, k in KICKERS:
        if frag in p['path']:
            kicker = k
            break
    if p['path'] in ('/work/', '/guides/'):
        kicker = 'Elimenti'
    if p['path'] == '/':
        kicker = 'Web design for the Chicago suburbs'
    if p['path'] == '/custom-websites/':
        kicker = 'Custom websites'
    # Service pages whose slug would otherwise read as an industry page (December 19, 2026).
    if p['path'] in ('/wordpress-websites/', '/move-to-wordpress/', '/elementor-developer/'):
        kicker = 'WordPress websites'
    if p['path'] == '/squarespace-designer-chicago/':
        kicker = 'Squarespace websites'
    out.append({'slug': slug_for(p['path']), 'h1': h1, 'kicker': kicker})
print(json.dumps(out))
