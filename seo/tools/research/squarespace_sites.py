#!/usr/bin/env python3
"""Local Squarespace check, December 2026: the findings table on /squarespace-designer-chicago/.

Takes every independent business mapped in OpenStreetMap with a website in Chicago, DuPage County and
33 western Cook County suburbs, finds the ones whose site runs on Squarespace, and reads the public code of
each homepage. Squarespace puts a settings block (Static.SQUARESPACE_CONTEXT) in every page; the version,
the address, the opening hours and the last-changed date come from there.

Usage (PRIVATE_DIR stays outside the repo: it holds names and addresses):
    python3 seo/tools/research/squarespace_sites.py osm PRIVATE_DIR      # map listings -> AREA.osm.json
    python3 seo/tools/research/squarespace_sites.py detect PRIVATE_DIR   # load each site once -> detect.jsonl
    python3 seo/tools/research/squarespace_sites.py roots PRIVATE_DIR    # homepages of the Squarespace ones -> roots.jsonl
    python3 seo/tools/research/squarespace_sites.py addresses PRIVATE_DIR  # where the refused ones point -> addresses.json
    python3 seo/tools/research/squarespace_sites.py analyze PRIVATE_DIR  # totals -> seo/data/squarespace-chicago-2026-summary.json

Go slowly: Squarespace answers 429 for every site it hosts once one address asks for too many (December 24, 2026,
after about 450 in 90 seconds). A site that still answers 429 is counted as a Squarespace site if the refusal comes
from a Squarespace server or its domain points at one of Squarespace's four website addresses, and is left out of the
homepage checks. Squarespace's "Website Expired" pages answer 404 and count as gone, not as sites.

Privacy: nothing written inside the repo names a business. Totals only.
"""
import collections
import concurrent.futures
import hashlib
import json
import os
import random
import re
import shutil
import socket
import subprocess
import sys
import time
import urllib.parse
import urllib.request

from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
from analyze import LOCAL_TYPES  # noqa: E402
from towns import OVERPASS, SELECTORS, why_excluded  # noqa: E402
from select_sample import domain  # noqa: E402

SUMMARY = os.path.join(ROOT, 'seo', 'data', 'squarespace-chicago-2026-summary.json')
WEST_COOK = ['Western Springs', 'La Grange', 'La Grange Park', 'Brookfield', 'Riverside', 'North Riverside', 'Berwyn', 'Cicero',
             'Oak Park', 'River Forest', 'Forest Park', 'Maywood', 'Broadview', 'Westchester', 'Hillside', 'Berkeley', 'Bellwood',
             'Countryside', 'Indian Head Park', 'Hodgkins', 'Willow Springs', 'Burr Ridge', 'Hinsdale', 'Elmwood Park',
             'River Grove', 'Franklin Park', 'Northlake', 'Melrose Park', 'Lyons', 'McCook', 'Summit', 'Stone Park', 'Lemont']
BOUNDARY = 'area(area.s)["boundary"="administrative"]'
AREAS = {
    'chicago': BOUNDARY + '["name"="Chicago"]["admin_level"="8"]',
    'dupage': BOUNDARY + '["name"="DuPage County"]["admin_level"="6"]',
    'westcook': BOUNDARY + '["admin_level"="8"]["name"~"^(' + '|'.join(WEST_COOK) + ')$"]',
}
DESKTOP = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
PHONE = 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36'
SQUARESPACE_IPS = {'198.185.159.144', '198.185.159.145', '198.49.23.144', '198.49.23.145'}
MAX_LISTINGS = 3  # the same website on more listings than this is a chain
PHONE_RE = re.compile(r'(?<![\d\-/.])(?:\+?1[\s.\-]?)?\(?([2-9]\d{2})\)?[\s.\-–]*([2-9]\d{2})[\s.\-–]+(\d{4})(?!\d)')
LOCAL = LOCAL_TYPES | {'Brewery'}  # LocalBusiness and the narrower types seen in these sites' code


def osm(d):
    for key, area in AREAS.items():
        merged = {}
        for n, sel in enumerate(SELECTORS):
            part = os.path.join(d, f'{key}.part{n}.json')
            if not os.path.exists(part):
                q = f'[out:json][timeout:60];area["ISO3166-2"="US-IL"]->.s;({area};)->.a;nwr(area.a){sel};out tags center;'
                body = urllib.parse.urlencode({'data': q}).encode()
                for _ in range(10):
                    try:
                        with urllib.request.urlopen(urllib.request.Request(OVERPASS, data=body), timeout=200) as r:
                            got = json.loads(r.read())
                        if 'runtime error' in (got.get('remark') or ''):
                            raise RuntimeError(got['remark'][:100])
                        break
                    except Exception as e:  # the public mirror times out under load
                        print('  retry', key, sel, str(e)[:80], flush=True)
                        time.sleep(20)
                else:
                    raise SystemExit('Overpass failed')
                json.dump(got.get('elements', []), open(part, 'w'))
                time.sleep(3)
            for e in json.load(open(part)):
                merged[(e['type'], e['id'])] = e
        json.dump(list(merged.values()), open(os.path.join(d, f'{key}.osm.json'), 'w'))
        print(key, len(merged), flush=True)


def website(tags):
    u = (tags.get('website') or tags.get('contact:website') or '').strip().split(';')[0].strip()
    return u if (not u or '://' in u) else 'http://' + u


def frame(d):
    """One entry per independent business website, and why the rest were left out."""
    listings, area = {}, {}
    for key in AREAS:
        for e in json.load(open(os.path.join(d, f'{key}.osm.json'))):
            listings[(e['type'], e['id'])] = e
            area.setdefault((e['type'], e['id']), key)
    count = collections.Counter()
    for e in listings.values():
        u = website(e['tags'])
        if u and not re.search(r'\s', u):
            count[domain(u)] += 1
    keep, reasons = {}, collections.Counter()
    for k, e in listings.items():
        u = website(e['tags'])
        if not u:
            continue
        why = 'website address is malformed' if re.search(r'\s', u) else why_excluded(e['tags'], u, set())
        if not why and count[domain(u)] > MAX_LISTINGS:
            why = 'chain (same website on more than three listings)'
        if not why and domain(u) in keep:
            why = 'same website as another listing'
        if why:
            reasons[why] += 1
            continue
        keep[domain(u)] = {'url': u, 'area': area[k]}
    return keep, {'listings_with_a_website': len(listings), 'left_out': dict(reasons), 'websites': len(keep)}


def curl(url, out, agent):
    p = subprocess.run(['curl', '-sS', '-L', '--http1.1', '-m', '35', '--connect-timeout', '12', '-A', agent,
                        '-H', 'Accept-Language: en-US,en;q=0.9', '-o', out, '-D', out + '.h', '-w', '%{http_code} %{url_effective}', url],
                       capture_output=True, text=True)
    code, _, final = p.stdout.partition(' ')
    # Only the last reply's headers: a redirect on the way may come from another host.
    head = re.split(r'\r?\n\r?\n', open(out + '.h', errors='ignore').read().lower().strip())[-1] if os.path.exists(out + '.h') else ''
    if os.path.exists(out + '.h'):
        os.remove(out + '.h')
    html = open(out, errors='ignore').read() if os.path.exists(out) else ''
    return code, final, html, 'server: squarespace' in head


def is_squarespace(html):
    return 'This is Squarespace' in html or 'Static.SQUARESPACE_CONTEXT' in html


def rows(path):
    out = {}
    if os.path.exists(path):
        for line in open(path):
            x = json.loads(line)
            out[x['d']] = x  # the last line for a site wins
    return out


def fid(d):
    return hashlib.sha256(d.encode()).hexdigest()[:16]


def detect(d):
    keep, _ = frame(d)
    os.makedirs(os.path.join(d, 'html'), exist_ok=True)
    path = os.path.join(d, 'detect.jsonl')
    done = {k for k, x in rows(path).items() if x['code'] != '429'}

    def job(item):
        name, m = item
        out = os.path.join(d, 'html', fid(name) + '.html')
        code, final, html, server = curl(m['url'], out, DESKTOP)
        sq = is_squarespace(html)
        if not sq and os.path.exists(out):
            os.remove(out)
        time.sleep(2.5)
        return dict(m, d=name, code=code, eff=final, sq=sq, server_sq=server)

    todo = [(k, m) for k, m in keep.items() if k not in done]
    # Two at a time keeps Squarespace, Shopify and the other hosts under their limits.
    with concurrent.futures.ThreadPoolExecutor(2) as ex, open(path, 'a') as f:
        for r in ex.map(job, todo):
            f.write(json.dumps(r) + '\n')
            f.flush()


def roots(d):
    os.makedirs(os.path.join(d, 'root'), exist_ok=True)
    path = os.path.join(d, 'roots.jsonl')
    done = {k for k, x in rows(path).items() if x['code'] != '429'}
    with open(path, 'a') as f:
        for name, x in rows(os.path.join(d, 'detect.jsonl')).items():
            if not x['sq'] or name in done:
                continue
            u = urllib.parse.urlparse(x['eff'] or x['url'])
            root = f'{u.scheme}://{u.netloc}/'
            first, out = os.path.join(d, 'html', fid(name) + '.html'), os.path.join(d, 'root', fid(name) + '.html')
            if x['code'] == '200' and u.path in ('', '/') and os.path.exists(first):
                # detect already has the homepage. Squarespace serves phones and computers the same code: on a sample of
                # 60 sites read both ways, every figure below came out the same.
                shutil.copy(first, out)
                f.write(json.dumps({'d': name, 'area': x['area'], 'code': '200', 'eff': x['eff'], 'root': root, 'reused': True}) + '\n')
                continue
            code, final, _, _ = curl(root, out, PHONE)
            f.write(json.dumps({'d': name, 'area': x['area'], 'code': code, 'eff': final, 'root': root}) + '\n')
            f.flush()
            time.sleep(3)


def points_at_squarespace(x):
    """Does the domain, with or without www, resolve to one of Squarespace's website addresses?"""
    host = urllib.parse.urlparse(x['url']).hostname or x['d']
    for h in (host, host[4:] if host.startswith('www.') else 'www.' + host):
        for _ in range(2):
            try:
                if SQUARESPACE_IPS & set(socket.gethostbyname_ex(h)[2]):
                    return True
                break
            except OSError:
                time.sleep(1)
    return False


def addresses(d):
    """Look up the refused sites, and test the lookup on sites whose platform is already known from their code."""
    seen = rows(os.path.join(d, 'detect.jsonl'))
    refused = [x for x in seen.values() if x['code'] == '429']
    known = [x for x in seen.values() if x['code'].startswith('2') and x['sq']]
    others = random.Random(1).sample([x for x in seen.values() if x['code'].startswith('2') and not x['sq']], 600)
    with concurrent.futures.ThreadPoolExecutor(16) as ex:
        a, b, c = (list(ex.map(points_at_squarespace, group)) for group in (refused, known, others))
    test = {'squarespace_sites_found': sum(b), 'squarespace_sites_tested': len(b), 'other_sites_flagged': sum(c), 'other_sites_tested': len(c)}
    json.dump({'refused': {x['d']: hit for x, hit in zip(refused, a)}, 'test': test}, open(os.path.join(d, 'addresses.json'), 'w'))
    print('refused', len(a), 'at Squarespace', sum(a), test)


def context(html):
    i = html.find('Static.SQUARESPACE_CONTEXT')
    if i < 0:
        return None
    try:
        return json.JSONDecoder().raw_decode(html[html.find('{', i):])[0]
    except ValueError:
        return None


def check(html, now):
    """What the findings table counts, from one homepage's code. None if the page isn't a live Squarespace homepage."""
    c = context(html)
    if not c:
        return None
    site, settings = c.get('website') or {}, c.get('websiteSettings') or {}
    if site.get('siteStatus'):  # expired: on December 24 the two found this way were lapsed domains reused for spam
        return None
    soup = BeautifulSoup(html, 'lxml')
    nodes = []
    for b in soup.find_all('script', type='application/ld+json'):
        try:
            j = json.loads(b.string or b.get_text())
        except ValueError:
            continue
        nodes += j if isinstance(j, list) else j.get('@graph', [j]) if isinstance(j, dict) else []
    types = [t for n in nodes if isinstance(n, dict) for t in (n['@type'] if isinstance(n.get('@type'), list) else [n.get('@type')])]
    desc = soup.find('meta', attrs={'name': 'description'})
    icons = [i.get('href', '') for i in soup.find_all('link', rel=lambda v: v and 'icon' in v)]
    title = soup.title.get_text(' ').strip() if soup.title else ''
    for x in soup(['script', 'style', 'noscript', 'template', 'svg']):
        x.decompose()
    text = re.sub(r'\s+', ' ', (soup.body or soup).get_text(' '))
    bar = settings.get('mobileInfoBarSettings') or {}
    # Squarespace's mobile information bar shows the number as a button on phones, so it counts as tappable.
    # Checked against 62 of these homepages loaded in a browser at phone size: the two agreed on every site showing a number.
    tappable = bool(soup.find('a', href=re.compile(r'^\s*tel:', re.I))) or (
        bool(bar.get('isContactPhoneNumberEnabled')) and bool((settings.get('contactPhoneNumber') or '').strip()))
    changed = site.get('contentModifiedOn')
    return {
        'version_7_0': c.get('templateVersion') == '7',
        'title_is_only_the_name': title.lower() == (site.get('siteTitle') or '').strip().lower(),
        'no_description': not (desc and (desc.get('content') or '').strip()),
        'street_address_set': bool(((site.get('location') or {}).get('addressLine1') or '').strip()),
        'local_business_code': any(t in LOCAL for t in types),
        'default_icon': not icons or any('default-favicon' in i for i in icons),
        'phone_shown': bool(PHONE_RE.search(text)),
        'phone_tappable': tappable,
        'unchanged_12_months': (now - changed / 1000 > 365 * 86400) if changed else None,
    }


def analyze(d):
    keep, fr = frame(d)
    seen = {k: x for k, x in rows(os.path.join(d, 'detect.jsonl')).items() if k in keep}
    limited = {k for k, x in seen.items() if x['code'] == '429'}  # up, but refusing repeat visits
    loaded = {k for k, x in seen.items() if x['code'].startswith('2')} | limited
    where = json.load(open(os.path.join(d, 'addresses.json')))
    hosted = {k for k in loaded if seen[k]['sq'] or (k in limited and (seen[k].get('server_sq') or where['refused'].get(k)))}
    home = rows(os.path.join(d, 'roots.jsonl'))
    got, by_area = [], collections.defaultdict(list)
    for k, x in home.items():
        if x['code'] != '200' or k not in hosted:
            continue
        r = check(open(os.path.join(d, 'root', fid(k) + '.html'), errors='ignore').read(), COLLECTED)
        if r:
            got.append(r)
            by_area['chicago' if x['area'] == 'chicago' else 'suburbs'].append(r)

    def share(rs, key, of=None):
        rs = [r for r in rs if (of is None or r[of]) and r[key] is not None]
        n = sum(1 for r in rs if r[key])
        return {'count': n, 'of': len(rs), 'pct': round(100 * n / len(rs), 1) if rs else None}

    def table(rs):
        for r in rs:
            r['no_local_business_code'] = not r['local_business_code']
            r['phone_not_tappable'] = not r['phone_tappable']
        with_addr, without = [r for r in rs if r['street_address_set']], [r for r in rs if not r['street_address_set']]
        return {
            'homepages_read': len(rs),
            **{k: share(rs, k) for k in ('title_is_only_the_name', 'no_local_business_code', 'no_description', 'version_7_0',
                                         'unchanged_12_months', 'default_icon', 'phone_shown')},
            'phone_not_tappable_of_shown': share(rs, 'phone_not_tappable', of='phone_shown'),
            'local_business_code_with_street_address': share(with_addr, 'local_business_code'),
            'local_business_code_without_street_address': share(without, 'local_business_code'),
        }

    areas = collections.Counter('chicago' if seen[k]['area'] == 'chicago' else 'suburbs' for k in loaded)
    sq_areas = collections.Counter('chicago' if seen[k]['area'] == 'chicago' else 'suburbs' for k in hosted)
    out = {
        'collected': '2026-12-24',
        'method': 'Independent businesses mapped in OpenStreetMap with a website in Chicago, DuPage County and 33 western Cook County '
                  'suburbs; chains, public bodies and most nonprofits left out; one entry per website. Homepage code read once.',
        'frame': fr,
        'loaded': len(loaded),
        'loaded_but_rate_limited': len(limited),
        'address_check': where['test'],
        'squarespace': {'count': len(hosted), 'pct_of_loaded': round(100 * len(hosted) / len(loaded), 1)},
        'by_area': {a: {'loaded': areas[a], 'squarespace': sq_areas[a], 'pct': round(100 * sq_areas[a] / areas[a], 1)} for a in areas},
        'all': table(got),
        'chicago': table(by_area['chicago']),
        'suburbs': table(by_area['suburbs']),
    }
    json.dump(out, open(SUMMARY, 'w'), indent=1)
    print(json.dumps(out, indent=1))


COLLECTED = 1798149600  # December 24, 2026, 22:00 UTC: ages are counted from here

if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] not in ('osm', 'detect', 'roots', 'addresses', 'analyze'):
        raise SystemExit(__doc__)
    os.makedirs(sys.argv[2], exist_ok=True)
    globals()[sys.argv[1]](sys.argv[2])
