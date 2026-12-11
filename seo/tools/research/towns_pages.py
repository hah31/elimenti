#!/usr/bin/env python3
"""Write the town website checks table on /areas/ from seo/data/us-towns-2026-summary.json.

Usage:
    python3 seo/tools/research/towns_pages.py           # rewrite the table between the STUDY markers
    python3 seo/tools/research/towns_pages.py --check   # fail if the table is out of date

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


LABELS = ['Sites that loaded', 'Phone shown but not tap-to-call', 'Copyright year 2+ years old',
          'No business markup for search', 'Built on WordPress']


def cell(n, d, i):
    if not d:
        return f'<td data-label="{LABELS[i]}">–</td>'
    return f'<td data-label="{LABELS[i]}">{n} of {d} ({round(100 * n / d)}%)</td>'


def table():
    S = json.load(open(SUMMARY))
    W = json.load(open(WEST))
    rows = []
    for key, path in PAGES.items():
        t = S['towns'].get(key)
        if not t:
            continue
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


def town_numbers_ok():
    """Every 'N of M' in a town page's study section must be a pair the summary can produce."""
    S = json.load(open(SUMMARY))
    bad = []
    for key, path in PAGES.items():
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


if __name__ == '__main__':
    html = open(HUB).read()
    new = re.sub(re.escape(START) + r'(.*?' + re.escape(END) + r')?', lambda _: table(), html, count=1, flags=re.S)
    if '--check' in sys.argv:
        problems = town_numbers_ok()
        if new != html:
            problems.append('/areas/ table is out of date: run towns_pages.py')
        if problems:
            sys.exit('\n'.join(problems))
        print('town study numbers: OK')
    else:
        open(HUB, 'w').write(new)
        print('wrote the /areas/ table;', '\n'.join(town_numbers_ok()) or 'town pages OK')
