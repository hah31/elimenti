#!/usr/bin/env python3
"""US WordPress agencies in WP Engine's public partner directory: who says they take one-time jobs?

Usage (WORKDIR stays outside the repo, because it names agencies):
    python3 agencies.py list WORKDIR      # directory page -> agencies.json (US only, one row per profile) and the budget counts
    python3 agencies.py sites WORKDIR     # each profile page -> its website address
    python3 agencies.py read WORKDIR      # homepage plus up to eight pages about support, fixes, pricing or services -> pages.jsonl

Labels are made by reading, not by this script: see seo/data/README.md ("One-time WordPress jobs").
Every request names Elimenti in the user agent, and a site whose robots.txt or server refuses it is skipped.
"""
import collections
import html
import json
import os
import re
import sys
import time
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlsplit

import requests
from lxml import html as lx

UA = {'User-Agent': 'ElimentiResearch/1.0 (+https://elimenti.com/; hello@elimenti.com)', 'Accept-Language': 'en-US,en;q=0.9'}
DIRECTORY = 'https://wpengine.com/agency-directory/'
SKIP = re.compile(r'\.(jpg|png|pdf|webp|zip|svg|mp4)$|/blog/|/portfolio/|/case|/tag/|/category/|/author/|/wp-|/news/|/20\d\d/|privacy|terms|login|cart|career|jobs', re.I)
SCORES = [(8, r'repair|fix|rescue|emergency|hourly|one.?time|on.?demand|troubleshoot|small.?(job|project|task)'),
          (7, r'maint|support|care.?plan|website.?care|site.?care|help.?desk'), (6, r'pric|cost|package|plans|rates'),
          (5, r'faq|frequently|question'), (4, r'wordpress'), (3, r'services?$|what.we.do|process|how.we.work'), (1, r'about|contact')]


def get(url, session=requests):
    for _ in range(2):
        try:
            return session.get(url, headers=UA, timeout=25)
        except requests.RequestException:
            time.sleep(1)
    return None


def text_and_links(body):
    try:
        tree = lx.fromstring(body)
    except Exception:
        return '', []
    links = [(a.get('href') or '', ' '.join((a.text_content() or '').split())) for a in tree.iter('a')]
    for el in tree.xpath('//script|//style|//noscript|//svg|//template'):
        el.drop_tree()
    for el in tree.iter('p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'td', 'br', 'section', 'tr'):
        el.tail = '\n' + (el.tail or '')
    return re.sub(r'[ \t\xa0]+', ' ', re.sub(r'\s*\n\s*', '\n', tree.text_content())), links


def list_agencies(work):
    page = get(DIRECTORY).text
    data = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S).group(1))
    cards = data['props']['pageProps']['__TEMPLATE_QUERY_DATA__']['page']['contentBlocks'][1]['partnersCards']['cards']
    field = lambda c, k: ((c.get('information') or {}).get(k) or {}).get('text')
    unique = {c['permalink']: c for c in cards if c.get('information')}     # featured agencies appear twice
    us = [dict(profile=u, location=field(c, 'location'), budget=field(c, 'budget')) for u, c in unique.items()
          if (field(c, 'location') or '').endswith('United States')]
    json.dump(us, open(os.path.join(work, 'agencies.json'), 'w'), indent=0)
    print(len(unique), 'agencies,', len(us), 'in the US;', collections.Counter(a['budget'] for a in us))


def find_sites(work):
    path = os.path.join(work, 'agencies.json')
    agencies = json.load(open(path))
    for a in agencies:
        if a.get('site'):
            continue
        r = get(a['profile'])
        m = re.search(r'"website":"((?:[^"\\]|\\.)*)"', r.text) if r is not None else None
        a['site'] = html.unescape(json.loads('"' + m.group(1) + '"')) if m else None
        json.dump(agencies, open(path, 'w'), indent=0)
        time.sleep(1)


def read_site(a):
    out = dict(profile=a['profile'], pages={})
    if not a.get('site'):
        return out
    s, root = requests.Session(), '{0.scheme}://{0.netloc}'.format(urlsplit(a['site']))
    rules, r = urllib.robotparser.RobotFileParser(), get(root + '/robots.txt', requests)
    rules.parse(r.text.splitlines() if r is not None and r.status_code == 200 and 'html' not in r.headers.get('content-type', '') else [])
    allowed = lambda u: rules.can_fetch(UA['User-Agent'], u) and rules.can_fetch('ClaudeBot', u)
    r = get(a['site'], s) if allowed(a['site']) else None
    if r is None or r.status_code != 200:
        return out
    home, (out['pages'][r.url], links) = r.url, text_and_links(r.content[:3000000])
    host, found = urlsplit(home).netloc.replace('www.', ''), {}
    for href, label in links:
        u = urljoin(home, href).split('#')[0].split('?')[0]
        if urlsplit(u).netloc.replace('www.', '') != host or SKIP.search(u) or u.rstrip('/') == home.rstrip('/'):
            continue
        score = next((n for n, pattern in SCORES if re.search(pattern, urlsplit(u).path + ' ' + label, re.I)), 0)
        if score:
            found[u] = max(found.get(u, 0), score - 0.01 * len(urlsplit(u).path))
    for u in sorted(found, key=lambda x: -found[x])[:8]:
        if allowed(u):
            time.sleep(0.6)
            r = get(u, s)
            if r is not None and r.status_code == 200:
                out['pages'][u] = text_and_links(r.content[:3000000])[0]
    return out


def read_sites(work):
    agencies = json.load(open(os.path.join(work, 'agencies.json')))
    with ThreadPoolExecutor(12) as pool, open(os.path.join(work, 'pages.jsonl'), 'w') as f:
        for row in pool.map(read_site, agencies):
            f.write(json.dumps(row) + '\n')
    rows = [json.loads(line) for line in open(os.path.join(work, 'pages.jsonl'))]
    read = [r for r in rows if sum(map(len, r['pages'].values())) > 1500]     # less than that is a blocked or empty site
    print(len(rows), 'agencies,', len(read), 'websites read,', sum(len(r['pages']) for r in read), 'pages')


if __name__ == '__main__':
    {'list': list_agencies, 'sites': find_sites, 'read': read_sites}[sys.argv[1]](sys.argv[2])
