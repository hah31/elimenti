#!/usr/bin/env python3
"""Town website checks, 2026: the study behind the location pages outside Chicagoland.

The western suburbs study (directory.py, analyze.py) sampled two chamber directories. Those
directories now sit behind a bot check, and most towns outside Chicagoland don't publish one
we can read, so this study uses a public source that works the same way everywhere:
OpenStreetMap. For each town it takes every business mapped inside the town's municipal
boundaries with a website, keeps the independent ones, and runs the same page checks as the
western suburbs study (audit_pages.js, same definitions as analyze.py). Lighthouse isn't
run: scores depend on the test machine's CPU, so a different machine's scores wouldn't
compare with the report's.

Usage:
    python3 seo/tools/research/towns.py frame PRIVATE_DIR KEY [KEY ...]
        -> PRIVATE_DIR/KEY.sample.json ({id, url} list for audit_pages.js)
           PRIVATE_DIR/KEY.key.csv     (id, name, website: private, never committed)
    node seo/tools/research/audit_pages.js PRIVATE_DIR/KEY.sample.json PRIVATE_DIR/KEY.pages.jsonl
    python3 seo/tools/research/towns.py analyze PRIVATE_DIR KEY [KEY ...]
        -> seo/data/us-towns-2026-summary.json (aggregates only)

Privacy: nothing written inside the repo names a business. Only counts and percentages.
"""
import csv
import hashlib
import json
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
from analyze import LOCAL_TYPES, CURRENT_YEAR, digits, tel_ok, platform, https_status, pct  # noqa: E402
from select_sample import NATIONAL_DOMAINS, SHORTENERS, domain  # noqa: E402

OVERPASS = os.environ.get('OVERPASS_URL', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter')
SEED = 20261211
CAP = 60
SUMMARY = os.path.join(ROOT, 'seo', 'data', 'us-towns-2026-summary.json')

# key: (label, ISO 3166-2 state, municipalities whose OSM boundaries make up the area)
TOWNS = {
    'lake-geneva': ('Lake Geneva, WI', 'US-WI', ['Lake Geneva', 'Williams Bay', 'Fontana-on-Geneva Lake']),
    'harbor-country': ('New Buffalo and Harbor Country, MI', 'US-MI',
                       ['New Buffalo', 'Three Oaks', 'Chikaming Township', 'New Buffalo Township', 'Three Oaks Township', 'Bridgman']),
    'saugatuck': ('Saugatuck and Douglas, MI', 'US-MI', ['Saugatuck', 'Douglas', 'Saugatuck Township']),
    'park-city': ('Park City, UT', 'US-UT', ['Park City']),
    'greenwich': ('Greenwich, CT', 'US-CT', ['Greenwich']),
    'door-county': ('Door County, WI', 'US-WI', ['Door County']),
    'napa': ('Napa Valley, CA', 'US-CA', ['Napa', 'Yountville', 'St. Helena', 'Calistoga']),
    'hilton-head': ('Hilton Head Island and Bluffton, SC', 'US-SC', ['Hilton Head Island', 'Bluffton']),
    'aspen': ('Aspen, CO', 'US-CO', ['Aspen', 'Snowmass Village', 'Basalt']),
    'galena': ('Galena, IL', 'US-IL', ['Galena']),
    'vero-beach': ('Vero Beach, FL', 'US-FL', ['Vero Beach', 'Indian River Shores']),
    # Chicago's western suburbs (December 14, 2026). The November study's chamber directories
    # cover only Hinsdale and Oak Brook well, so towns that get their own page use this method.
    # The fourth value limits the match to municipal boundaries (admin_level 8): "Clarendon Hills"
    # also names a neighbourhood boundary elsewhere in OpenStreetMap.
    'naperville': ('Naperville, IL', 'US-IL', ['Naperville'], '8'),
    'lombard': ('Lombard, IL', 'US-IL', ['Lombard'], '8'),
    'western-springs': ('Western Springs, IL', 'US-IL', ['Western Springs'], '8'),
    'burr-ridge': ('Burr Ridge, IL', 'US-IL', ['Burr Ridge'], '8'),
    'la-grange': ('La Grange, IL', 'US-IL', ['La Grange'], '8'),
    'clarendon-hills': ('Clarendon Hills, IL', 'US-IL', ['Clarendon Hills'], '8'),
    'downers-grove': ('Downers Grove, IL', 'US-IL', ['Downers Grove'], '8'),
}

# OpenStreetMap tag values that are never an independent business: public bodies, places of
# worship, schools, nonprofits' facilities, infrastructure.
NOT_BUSINESS = {
    'amenity': {'place_of_worship', 'school', 'library', 'townhall', 'police', 'fire_station', 'post_office',
                'public_bookcase', 'parking', 'toilets', 'college', 'university', 'community_centre', 'social_facility',
                'hospital', 'atm', 'bank', 'courthouse', 'grave_yard', 'shelter', 'kindergarten', 'prison',
                'ranger_station', 'recycling', 'waste_disposal', 'bus_station', 'ferry_terminal', 'charging_station',
                'fuel', 'drinking_water', 'arts_centre', 'theatre', 'events_venue', 'conference_centre', 'clinic'},
    'tourism': {'information', 'viewpoint', 'picnic_site', 'museum', 'artwork', 'zoo', 'aquarium'},
    'leisure': {'park', 'playground', 'pitch', 'nature_reserve', 'garden', 'slipway', 'track', 'stadium',
                'dog_park', 'common', 'recreation_ground', 'swimming_pool', 'ice_rink'},
    'office': {'government', 'ngo', 'association', 'religion', 'educational_institution', 'political_party',
               'diplomatic', 'charity', 'foundation', 'union'},
    'healthcare': {'hospital', 'clinic'},
}
NOT_OWN_SITE = SHORTENERS | {'tripadvisor.com', 'opentable.com', 'toasttab.com', 'squareup.com', 'square.site',
                             'business.site', 'm.facebook.com', 'facebook.com', 'instagram.com', 'yelp.com',
                             'vrbo.com', 'airbnb.com', 'booking.com', 'expedia.com'}
LOCATION_PAGE = re.compile(r'^(locations?|stores?|local)\.|/(locations?|stores?|store-locator|find-a-|branch|office-locator)(/|$)', re.I)


SELECTORS = ['["website"]["shop"]', '["website"]["amenity"]', '["website"]["tourism"]', '["website"]["office"]',
             '["website"]["craft"]', '["website"]["leisure"]', '["website"]["healthcare"]', '["contact:website"]']


def overpass(state, names, level=None, cache=None):
    """Same selection as one union query, sent one selector at a time and merged by element.
    On December 14, 2026 the mirror's gateway timed out (HTTP 504) on the union for Naperville,
    a town of 150,000, while each selector alone, on the area, returned in seconds."""
    # The municipalities' areas are selected directly. Overpass derives an area from each named
    # administrative boundary relation, so this is the same boundary that map_to_area returned;
    # map_to_area itself was what timed out.
    lvl = f'["admin_level"="{level}"]' if level else ''
    areas = ''.join(f'area(area.s)["boundary"="administrative"]["name"="{n}"]{lvl};' for n in names)
    merged = {}
    for n, sel in enumerate(SELECTORS):
        part = f'{cache}.part{n}.json' if cache else None
        if part and os.path.exists(part):  # resume after a failed run
            for e in json.load(open(part)):
                merged[(e['type'], e['id'])] = e
            continue
        # A short server timeout gets the query scheduled sooner on a busy mirror (December 14:
        # [timeout:120] queued until the gateway gave up; [timeout:25] returned in under a minute).
        q = f'''[out:json][timeout:40];
area["ISO3166-2"="{state}"]->.s;
({areas})->.a;
nwr(area.a){sel};
out tags center;'''
        data = urllib.parse.urlencode({'data': q}).encode()
        for attempt in range(8):
            try:
                with urllib.request.urlopen(urllib.request.Request(OVERPASS, data=data), timeout=180) as r:
                    body = json.loads(r.read())
                # A query that runs out of time still answers 200, with a remark and partial results.
                if 'runtime error' in (body.get('remark') or ''):
                    raise RuntimeError(body['remark'][:120])
                els = body.get('elements', [])
                break
            except Exception as e:  # the public mirrors time out under load
                print('  overpass retry:', sel, e, flush=True)
                time.sleep(30)
        else:
            raise SystemExit('Overpass failed')
        if part:
            json.dump(els, open(part, 'w'))
        for e in els:
            merged[(e['type'], e['id'])] = e
        time.sleep(3)
    return list(merged.values())


def why_excluded(tags, url, shared):
    if any(k in tags for k in ('brand', 'brand:wikidata', 'operator:wikidata')):
        return 'chain or franchise (brand tag)'
    if re.search(r'\s', url):  # e.g. "https://www example.com/": no browser can open it (December 14, 2026)
        return 'website address is malformed'
    for k, vals in NOT_BUSINESS.items():
        if tags.get(k) in vals:
            return 'public body, nonprofit or not a business'
    host = urllib.parse.urlparse(url).netloc.lower().split(':')[0]
    reg = domain(url)
    if not host or reg in NOT_OWN_SITE or host in NOT_OWN_SITE:
        return 'no website of its own'
    if host.endswith(('.gov', '.edu', '.mil')) or re.search(r'\.(k12|state|co|ci)\.[a-z.]*\.us$', host):
        return 'public body, nonprofit or not a business'
    if reg in NATIONAL_DOMAINS or host in NATIONAL_DOMAINS:
        return 'chain or franchise (national domain)'
    if LOCATION_PAGE.search(host + urllib.parse.urlparse(url).path):
        return 'chain or franchise (location page)'
    if reg in shared:
        return 'chain or franchise (same site in more than one town)'
    return None


def frame(private_dir, keys):
    raw = {}
    for k in keys:
        p = os.path.join(private_dir, f'{k}.osm.json')
        if os.path.exists(p):
            raw[k] = json.load(open(p))
        else:
            label, state, names, *level = TOWNS[k]
            raw[k] = overpass(state, names, *(level or [None]), cache=os.path.join(private_dir, k))
            json.dump(raw[k], open(p, 'w'))
            time.sleep(15)
    # A domain mapped in more than one town of the study is a chain or a regional group.
    towns_by_domain = {}
    for k, els in raw.items():
        for e in els:
            u = e['tags'].get('website') or e['tags'].get('contact:website') or ''
            if u:
                towns_by_domain.setdefault(domain(u if '://' in u else 'http://' + u), set()).add(k)
    shared = {d for d, ks in towns_by_domain.items() if len(ks) > 1}
    frames = {}
    for k, els in raw.items():
        reasons = Counter()
        keep = {}
        for e in els:
            t = e['tags']
            u = (t.get('website') or t.get('contact:website') or '').strip().split(';')[0].strip()
            if not u:
                continue
            if '://' not in u:
                u = 'http://' + u
            r = why_excluded(t, u, shared)
            if r:
                reasons[r] += 1
                continue
            d = domain(u)
            if d in keep:
                reasons['same website as another listing'] += 1
                continue
            keep[d] = {'name': t.get('name', ''), 'website': u, 'kind': t.get('shop') and f"shop={t['shop']}" or
                       next((f'{x}={t[x]}' for x in ('amenity', 'tourism', 'office', 'craft', 'leisure', 'healthcare') if x in t), '')}
        rows = sorted(keep.items())
        rng = random.Random(f'{SEED}|{k}')
        if len(rows) > CAP:
            rows = sorted(rng.sample(rows, CAP))
        sample, key = [], []
        for d, m in rows:
            sid = 's' + hashlib.sha256(f'{SEED}|{d}'.encode()).hexdigest()[:8]
            sample.append({'id': sid, 'url': m['website']})
            key.append([sid, m['name'], m['website'], m['kind']])
        json.dump(sample, open(os.path.join(private_dir, f'{k}.sample.json'), 'w'), indent=1)
        with open(os.path.join(private_dir, f'{k}.key.csv'), 'w', newline='') as f:
            csv.writer(f).writerows([['id', 'name', 'website', 'osm_kind']] + key)
        frames[k] = {'osm_listings_with_website': len(els), 'excluded': dict(reasons), 'eligible': len(keep),
                     'sampled': len(sample)}
        print(f'{k:15s} osm={len(els):4d} eligible={len(keep):4d} sampled={len(sample):3d} excluded={dict(reasons)}', flush=True)
    return frames


def site_row(pg):
    """The same fields and definitions as analyze.py's site-level table (minus Lighthouse)."""
    challenge = bool(pg.get('challenge'))
    loaded = bool(pg.get('loaded')) and not challenge and (pg.get('status') or 0) < 400
    tel_links = pg.get('telLinks') or []
    shown = set(pg.get('phonesShown') or [])
    linked = {digits(t)[-10:] for t in tel_links}
    unlinked = [n for n in shown if n not in linked]
    cs = pg.get('contactStatus')
    year = pg.get('copyrightYear')
    types = set(pg.get('jsonLdTypes') or [])
    return {
        'loaded': loaded, 'challenge': challenge,
        'platform': platform(pg) if loaded else '',
        'https_status': https_status(pg, loaded, challenge),
        'viewport_tag': bool(pg.get('viewportMeta')) if loaded else '',
        'scrolls_sideways': (pg.get('scrollWidth', 0) > pg.get('innerWidth', 0) + 1) if loaded else '',
        'small_text_share': pg['smallTextShare'] if loaded and pg.get('smallTextShare') is not None else '',
        'phone_shown': bool(shown) if loaded else '',
        'phone_not_tappable': (bool(shown) and len(tel_links) == 0) if loaded else '',
        'phone_partly_tappable': (bool(shown) and len(tel_links) > 0 and bool(unlinked)) if loaded else '',
        'tel_link_malformed': any(not tel_ok(t) for t in tel_links) if loaded else '',
        'email_link': bool(pg.get('mailtoLinks')) if loaded else '',
        'contact_link': bool(pg.get('contactHref')) if loaded else '',
        'contact_link_broken': (cs == 'ERROR' or (isinstance(cs, int) and cs >= 400)) if loaded and pg.get('contactHref') else '',
        'form_on_homepage': bool(pg.get('hasForm')) if loaded else '',
        'copyright_year': year if loaded and year else '',
        'structured_data': bool(types - {'INVALID_JSON'}) if loaded else '',
        'local_business_markup': bool(types & LOCAL_TYPES) if loaded else '',
        'meta_description': bool(pg.get('hasMetaDescription')) if loaded else '',
    }


def summarize(rows, frame_info):
    loaded = [r for r in rows if r['loaded']]
    n = len(loaded)
    shown = [r for r in loaded if r['phone_shown']]
    nt = sum(1 for r in shown if r['phone_not_tappable'])
    years = [r['copyright_year'] for r in loaded if r['copyright_year'] != '']
    old2 = sum(1 for y in years if y <= CURRENT_YEAR - 2)
    known = [r for r in rows if r['https_status'] != 'unknown']
    prob = sum(1 for r in known if r['https_status'] in ('broken', 'downgrades'))
    withc = [r for r in loaded if r['contact_link']]
    broken_c = sum(1 for r in withc if r['contact_link_broken'])
    mob = [r for r in loaded if (r['viewport_tag'] is False) or r['scrolls_sideways'] is True
           or (r['small_text_share'] != '' and r['small_text_share'] > 0.25)]
    lb = sum(1 for r in loaded if r['local_business_markup'])
    md = sum(1 for r in loaded if r['meta_description'] is False)
    pc = Counter(r['platform'] for r in loaded)
    return {
        'frame': frame_info,
        'sampled': len(rows), 'loaded': n, 'blocked_by_bot_check': sum(1 for r in rows if r['challenge']),
        'phone': {'shown_count': len(shown), 'not_tappable_count': nt, 'not_tappable_of_shown': pct(nt, len(shown)),
                  'partly_tappable_count': sum(1 for r in shown if r['phone_partly_tappable']),
                  'malformed_tel_link_count': sum(1 for r in loaded if r['tel_link_malformed'] is True)},
        'copyright': {'year_found_count': len(years), 'two_plus_years_old_count': old2,
                      'two_plus_years_old_of_found': pct(old2, len(years)),
                      'five_plus_years_old_count': sum(1 for y in years if y <= CURRENT_YEAR - 5),
                      'oldest': min(years) if years else None, 'current_year_count': sum(1 for y in years if y == CURRENT_YEAR)},
        'https': {'n_known': len(known), 'problem_count': prob, 'problem_pct': pct(prob, len(known))},
        'contact': {'contact_link_count': len(withc), 'contact_link_broken_count': broken_c,
                    'no_contact_link_count': n - len(withc), 'email_link_count': sum(1 for r in loaded if r['email_link'])},
        'mobile': {'any_issue_count': len(mob), 'any_issue_pct': pct(len(mob), n),
                   'no_viewport_tag_count': sum(1 for r in loaded if r['viewport_tag'] is False),
                   'scrolls_sideways_count': sum(1 for r in loaded if r['scrolls_sideways'] is True)},
        'local_business_markup': {'count': lb, 'pct': pct(lb, n), 'missing_count': n - lb},
        'meta_description_missing': {'count': md, 'pct': pct(md, n)},
        'platforms': {k: {'n': v, 'pct': pct(v, n)} for k, v in pc.most_common()},
    }


def analyze(private_dir, keys):
    out = json.load(open(SUMMARY)) if os.path.exists(SUMMARY) else {'collected': {}, 'towns': {}}
    frames = frame(private_dir, keys)
    for k in keys:
        pages = {}
        p = os.path.join(private_dir, f'{k}.pages.jsonl')
        for line in open(p):
            if line.strip():
                d = json.loads(line)
                pages.setdefault(d['id'], d)
        sample = json.load(open(os.path.join(private_dir, f'{k}.sample.json')))
        rows = [site_row(pages[s['id']]) for s in sample if s['id'] in pages]
        out['towns'][k] = {'label': TOWNS[k][0], 'municipalities': TOWNS[k][2], **summarize(rows, frames[k])}
        out['collected'][k] = time.strftime('%Y-%m-%d')
    out['method'] = (
        "We took every business mapped in OpenStreetMap inside each area's municipal boundaries with a website, "
        'removed chains, franchises, public bodies, nonprofits and listings without a site of their own, '
        f'kept one entry per website and, where more than {CAP} qualified, picked {CAP} at random. '
        'Homepages were loaded on a phone-sized screen (390 by 844) with the page checks from the western suburbs study. '
        "We didn't run speed scores: they depend on the test machine, so they wouldn't compare fairly with the report's.")
    json.dump(out, open(SUMMARY, 'w'), indent=1)
    print('wrote', os.path.relpath(SUMMARY, ROOT))


if __name__ == '__main__':
    cmd, private_dir, *keys = sys.argv[1:]
    os.makedirs(private_dir, exist_ok=True)
    if cmd == 'frame':
        frame(private_dir, keys)
    elif cmd == 'analyze':
        analyze(private_dir, keys)
    else:
        raise SystemExit(__doc__)
