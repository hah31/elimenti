#!/usr/bin/env python3
"""Write the town website checks tables from seo/data/us-towns-2026-summary.json: the national
towns on /areas/ and the western suburbs on /chicago-suburbs-web-design/.

Usage:
    python3 seo/tools/research/towns_pages.py           # rewrite both tables between their STUDY markers
    python3 seo/tools/research/towns_pages.py --check   # fail if either table is out of date

The town pages describe their own numbers in hand-written prose (a templated paragraph
on every page would make them near-duplicates); --check also confirms that every
"N of M" pair quoted in a town page's study section appears in the summary.
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SUMMARY = os.path.join(ROOT, 'seo', 'data', 'us-towns-2026-summary.json')
WEST = os.path.join(ROOT, 'seo', 'data', 'western-suburbs-2026-summary.json')
HUB = os.path.join(ROOT, 'areas', 'index.html')
PAGES = {'lake-geneva': '/lake-geneva-web-design/', 'harbor-country': '/new-buffalo-web-design/',
         'saugatuck': '/saugatuck-web-design/', 'door-county': '/door-county-web-design/',
         'park-city': '/park-city-web-design/', 'napa': '/napa-web-design/', 'hilton-head': '/hilton-head-web-design/',
         'greenwich': '/greenwich-web-design/'}
START, END = '<!-- STUDY:table -->', '<!-- /STUDY:table -->'
# Western suburbs checked with the same method (December 14, 2026). Each row links to the town's page;
# a town without a page links to its section on the hub. They stay off the national /areas/ table.
SUBURB_HUB = os.path.join(ROOT, 'chicago-suburbs-web-design', 'index.html')
# Burr Ridge and Clarendon Hills were checked too, but with about ten businesses each on the map, they're
# too small to report; they stay in the summary file and out of the table.
SUBURB_PAGES = {'naperville': '/naperville-web-design/', 'downers-grove': '/downers-grove-web-design/',
                'lombard': '/lombard-web-design/', 'la-grange': '/la-grange-web-design/',
                'western-springs': '/western-springs-web-design/'}
SUBURB_START, SUBURB_END = '<!-- STUDY:suburbs-table -->', '<!-- /STUDY:suburbs-table -->'


LABELS = ['Sites that loaded', 'Phone shown but not tap-to-call', 'Copyright year 2+ years old',
          'No business markup for search', 'Built on WordPress']


def cell(n, d, i):
    if not d:
        return f'<td data-label="{LABELS[i]}">–</td>'
    return f'<td data-label="{LABELS[i]}">{n} of {d} ({round(100 * n / d)}%)</td>'


def page_path(path):
    """A town's page if it exists, otherwise its section on the western suburbs hub."""
    if os.path.exists(os.path.join(ROOT, path.strip('/'), 'index.html')):
        return path
    slug = path.strip('/').replace('-web-design', '')
    return f'/chicago-suburbs-web-design/#{slug}'


def rows_for(S, W, pages):
    rows = []
    for key, path in pages.items():
        t = S['towns'].get(key)
        if not t:
            continue
        path = page_path(path)
        wp = t['platforms'].get('WordPress', {}).get('n', 0)
        rows.append(
            f'<tr><th scope="row"><a class="text-link" href="{path}">{t["label"]}</a></th>'
            f'<td data-label="{LABELS[0]}">{t["loaded"]}</td>'
            + cell(t['phone']['not_tappable_count'], t['phone']['shown_count'], 1)
            + cell(t['copyright']['two_plus_years_old_count'], t['copyright']['year_found_count'], 2)
            + cell(t['local_business_markup']['missing_count'], t['loaded'], 3)
            + cell(wp, t['loaded'], 4) + '</tr>')
    wl = W['loaded']
    w_missing = round(wl * (100 - W['structured_data']['local_business']) / 100)
    rows.append(
        f'<tr><th scope="row"><a class="text-link" href="/research/western-suburbs-website-report-2026/">Western suburbs report, Nov. 2026</a></th>'
        f'<td data-label="{LABELS[0]}">{wl}</td>'
        + cell(W['phone']['not_tappable_count'], W['phone']['phone_shown_count'], 1)
        + cell(W['copyright']['two_plus_years_old_count'], W['copyright']['year_found_count'], 2)
        + cell(w_missing, wl, 3)
        + cell(W['platforms']['WordPress']['n'], wl, 4) + '</tr>')
    return rows


def table():
    S = json.load(open(SUMMARY))
    W = json.load(open(WEST))
    rows = rows_for(S, W, PAGES)
    body = '\n'.join(' ' * 24 + r for r in rows)
    m = S['method']
    return f'''{START}
            <section id="website-checks">
                <h2>What we found on local business websites</h2>
                <p>For each town we loaded the homepages of independent local businesses on a phone-sized screen and ran the same page checks as our <a class="text-link" href="/research/western-suburbs-website-report-2026/">western suburbs report</a>. Each column counts sites with a gap that's quick to close: a missing tap-to-call link or an old copyright year takes minutes to fix.</p>
                <div class="table-wrap">
                    <table class="table table--stack">
                        <thead><tr><th scope="col">Area</th><th scope="col">Sites that loaded</th><th scope="col">Phone shown but not tap-to-call</th><th scope="col">Copyright year 2+ years old</th><th scope="col">No business markup for search</th><th scope="col">Built on WordPress</th></tr></thead>
                        <tbody>
{body}
                        </tbody>
                    </table>
                </div>
                <p class="table-note"><strong>How we picked the sites.</strong> {m} Checked in December 2026. The percentages use different denominators: of sites showing a phone number, of sites showing a copyright year, and of sites that loaded. Small towns mean small samples, so one or two businesses can move a figure. No business is named anywhere in the findings.</p>
            </section>
            {END}'''


def suburbs_table():
    S = json.load(open(SUMMARY))
    W = json.load(open(WEST))
    rows = rows_for(S, W, SUBURB_PAGES)
    body = '\n'.join(' ' * 24 + r for r in rows)
    m = S['method']
    return f'''{SUBURB_START}
            <section id="website-checks">
                <h2>Town by town: what we found on local business websites</h2>
                <p>In December 2026 we went back to the western suburbs and checked towns our November report couldn&#x27;t cover one by one. For each, we loaded the homepages of independent local businesses on a phone-sized screen and ran the same page checks as the <a class="text-link" href="/research/western-suburbs-website-report-2026/">report</a>. Each column counts a gap that&#x27;s quick to close.</p>
                <div class="table-wrap">
                    <table class="table table--stack">
                        <thead><tr><th scope="col">Town</th><th scope="col">Sites that loaded</th><th scope="col">Phone shown but not tap-to-call</th><th scope="col">Copyright year 2+ years old</th><th scope="col">No business markup for search</th><th scope="col">Built on WordPress</th></tr></thead>
                        <tbody>
{body}
                        </tbody>
                    </table>
                </div>
                <p class="table-note"><strong>How we picked the sites.</strong> {m} Checked in December 2026. The last row is our November report on Hinsdale and Oak Brook chamber members, for comparison. The percentages use different denominators: of sites showing a phone number, of sites showing a copyright year, and of sites that loaded. With samples this size, one or two businesses can move a figure. No business is named anywhere in the findings.</p>
            </section>
            {SUBURB_END}'''


def town_numbers_ok():
    """Every 'N of M' in a town page's study section must be a pair the summary can produce."""
    S = json.load(open(SUMMARY))
    bad = []
    for key, path in {**PAGES, **SUBURB_PAGES}.items():
        t = S['towns'].get(key)
        f = os.path.join(ROOT, path.strip('/'), 'index.html')
        if not t or not os.path.exists(f):
            continue
        html = open(f).read()
        m = re.search(rf'<!-- STUDY:{key} -->(.*?)<!-- /STUDY:{key} -->', html, re.S)
        if not m:
            bad.append(f'{path}: no study section')
            continue
        pairs = set()
        for a, b in [(t['phone']['not_tappable_count'], t['phone']['shown_count']),
                     (t['copyright']['two_plus_years_old_count'], t['copyright']['year_found_count']),
                     (t['copyright']['five_plus_years_old_count'], t['copyright']['year_found_count']),
                     (t['local_business_markup']['missing_count'], t['loaded']),
                     (t['local_business_markup']['count'], t['loaded']),
                     (t['mobile']['any_issue_count'], t['loaded']),
                     (t['meta_description_missing']['count'], t['loaded']),
                     (t['contact']['no_contact_link_count'], t['loaded']),
                     (t['contact']['contact_link_broken_count'], t['contact']['contact_link_count']),
                     (t['https']['problem_count'], t['https']['n_known']),
                     (t['phone']['malformed_tel_link_count'], t['loaded']),
                     (t['loaded'], t['sampled'])] + [(v['n'], t['loaded']) for v in t['platforms'].values()]:
            pairs.add((a, b))
        text = re.sub(r'<[^>]+>', ' ', m.group(1))
        for a, b in re.findall(r'\b(\d+) of (?:the |their |its )?(\d+)\b', text):
            if (int(a), int(b)) not in pairs:
                bad.append(f'{path}: "{a} of {b}" is not in the summary')
    return bad


def rewrite(path, start, end, make):
    html = open(path).read()
    if start not in html:
        return html, html
    return html, re.sub(re.escape(start) + r'(.*?' + re.escape(end) + r')?', lambda _: make(), html, count=1, flags=re.S)


if __name__ == '__main__':
    targets = [(HUB, START, END, table, '/areas/'),
               (SUBURB_HUB, SUBURB_START, SUBURB_END, suburbs_table, '/chicago-suburbs-web-design/')]
    if '--check' in sys.argv:
        problems = town_numbers_ok()
        for path, start, end, make, label in targets:
            old, new = rewrite(path, start, end, make)
            if new != old:
                problems.append(f'{label} table is out of date: run towns_pages.py')
        if problems:
            sys.exit('\n'.join(problems))
        print('town study numbers: OK')
    else:
        for path, start, end, make, label in targets:
            old, new = rewrite(path, start, end, make)
            open(path, 'w').write(new)
        print('wrote the /areas/ and suburbs tables;', '\n'.join(town_numbers_ok()) or 'town pages OK')
