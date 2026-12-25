#!/usr/bin/env python3
"""Totals for /guides/what-makes-a-website-look-high-end/ from measure.js output.

Usage: python3 analyze.py WORKDIR
WORKDIR holds hi.jsonl and ord.jsonl (measure.js, desktop) and their screenshot folders shots_hi/ and shots_ord/.
It names businesses, so it stays out of the repo. Prints the JSON kept as seo/data/high-end-homepages-2026-12-24.json.
"""
import json
import os
import re
import statistics
import sys
from collections import Counter

import cv2

WORK = sys.argv[1]
BLOCKED = re.compile(r'verif(y|ied|ication)|upstream|Too many|Access denied|Just a moment|Checking your browser|One moment, please|'
                     r'not a robot|parked|for sale|forbidden|permission to access|Website Expired|under construction|site coming soon|account suspended', re.I)
HIJACKED = re.compile(r'slot gacor|texas88|judi|situs', re.I)
SUPERLATIVE = re.compile(r'\b(luxur\w+|premier|premium|finest|world[- ]class|exquisite|elevate[ds]?|unparalleled|unmatched|award[- ]winning|best|'
                         r'high[- ]quality|top[- ]quality|quality|passion\w*|authentic|unique|state[- ]of[- ]the[- ]art|one[- ]of[- ]a[- ]kind|second to none)\b', re.I)
FOUR_WORDS = re.compile(r'\b(best|premier|quality|passion\w*)\b', re.I)             # the row in the page's table
PHONE = re.compile(r'\(?\d{3}\)?[ .\-–]\d{3}[ .\-–]\d{4}|\+\s?\d{1,3}[ .\-–(]*\d[\d .\-–()]{6,}\d')     # US and international
STYLE = re.compile(r'[\s_-]*(thin|extra|ultra|light|book|regular|roman|normal|medium|semi|demi|bold|heavy|black|italic|oblique|web|pro|std|mt|ot|vf|'
                   r'variable|text|display|condensed|lt|w0\d|[0-9a-f]{6}|\d{3}|n\d|i\d)+$')


def picture(r):
    folder = 'shots_hi' if r['group'] in ('ad100', 'michelin') else 'shots_ord'
    return cv2.imread(os.path.join(WORK, folder, r['slug'] + '-desktop.jpg'))


def usable(r):
    if r['mode'] != 'desktop' or r.get('error') or 'fam' not in r or r.get('status') != 200:
        return False
    head = (r.get('firstText') or '') + ' ' + r.get('title', '') + ' ' + r['text'][:300]
    if r['words'] < 60 and BLOCKED.search(head) or HIJACKED.search(r['text'][:3000] + r.get('title', '')):
        return False
    if picture(r) is not None and picture(r).std() < 4 and r['words'] < 12:
        return False                                                     # a blank screen
    return not ({k.lower() for k in r['fam']} <= {'times new roman', 'times', 'serif'} and r['words'] > 30)   # styles didn't load


def typefaces(r):
    """Font families that set at least 3% of the text, with weights and styles of one family counted once."""
    count = Counter()
    for name, n in r['fam'].items():
        if not re.search('icon|awesome|symbol|emoji', name, re.I):
            base = re.sub(r'^__', '', name.lower())
            count[STYLE.sub('', base).strip(' _-') or base] += n
    return sum(1 for n in count.values() if n / (sum(count.values()) or 1) >= .03)


def first_words(r):
    """Headlines split into single letters for an animation count as words, at five letters each."""
    parts = [p for p in re.split(r'[\s|]+', r.get('firstText') or '') if p]
    return r['firstWords'] if sum(len(p) == 1 for p in parts) < .4 * max(1, len(parts)) else max(1, round(r['firstWords'] / 5))


MEDIANS = {
    'typefaces': typefaces,
    'type_sizes': lambda r: sum(1 for n in r['size'].values() if n / max(1, r['chars']) >= .01),
    'largest_text_px': lambda r: r['max']['px'],
    'words_first_screen': first_words,
    'words_page': lambda r: r['words'],
    'photo_share_first_screen_pct': lambda r: 100 * r['photoShare'],
    'menu_items': lambda r: r['menuItems'],
    'first_load_mb': lambda r: (r['bytes'] if isinstance(r.get('bytes'), (int, float)) else 0) / 1e6,
}
SHARES = {
    'filled_button_first_screen': lambda r: r['filled'] > 0,
    'exclamation_mark': lambda r: '!' in r['text'],
    'best_premier_quality_or_passion': lambda r: FOUR_WORDS.search(r['text']),
    'any_of_a_longer_list_of_praise_words': lambda r: SUPERLATIVE.search(r['text']),
    'says_luxury': lambda r: re.search(r'\bluxur', r['text'], re.I),
    'largest_text_bold': lambda r: int(r['max'].get('weight') or 400) >= 600,
    'phone_shown': lambda r: PHONE.search(r['text']),
    'h1_with_text': lambda r: r['h1'],
    '25_words_or_fewer': lambda r: r['words'] <= 25,
    'dark_first_screen': lambda r: cv2.cvtColor(picture(r), cv2.COLOR_BGR2GRAY).mean() < 90,
}
rows = [json.loads(line) for name in ('hi.jsonl', 'ord.jsonl') for line in open(os.path.join(WORK, name))]
out = {}
for group in ('ad100', 'odesign', 'michelin', 'yrest'):
    g = [r for r in rows if r['group'] == group and usable(r)]
    out[group] = {'homepages': len(g),
                  'median': {k: round(statistics.median(f(r) for r in g), 1) for k, f in MEDIANS.items()},
                  'percent': {k: round(100 * sum(bool(f(r)) for r in g) / len(g)) for k, f in SHARES.items()}}
print(json.dumps(out, indent=1))
