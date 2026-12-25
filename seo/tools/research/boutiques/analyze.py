#!/usr/bin/env python3
"""Totals for /boutique-websites/ from high_end/measure.js output (desktop and phone).

Usage: python3 analyze.py WORKDIR
WORKDIR holds bq_sites.json (the 160 addresses drawn) and bq.jsonl. It names shops, so it stays out of the repo.
The lists below are the sample's own numbers, judged by eye from the page titles, text and screenshots.
"""
import json
import os
import re
import sys
from collections import defaultdict

WORK = sys.argv[1]
SPAM = 'bq011 bq075 bq107 bq108 bq141 bq150'.split()                          # now a gambling or sports streaming page
NO_DNS = 'bq002 bq003 bq058 bq086 bq087 bq089 bq103 bq106 bq114 bq142'.split()   # no address at dns.google on December 24
ERROR_PAGE = 'bq000 bq019 bq035 bq040 bq047 bq083 bq088 bq119 bq133'.split()       # expired, parked, "coming soon" or not found
CLOSED = ['bq012', 'bq105']                                                    # a goodbye notice
NOT_A_SHOP = 'bq027 bq041 bq132 bq146'.split()                                # T-shirt printer, travel firm, unclear, charity shop
LATE_POPUPS = 'bq021 bq060 bq072 bq127 bq134'.split()                         # sign-up boxes that opened after the first check
NOT_SIGNUPS = 'bq023 bq157'.split()                                           # boxes with gift cards and holiday closing
# Every first phone screen was checked against its screenshot. bq045 is a "Charlotte" who isn't the city; the rest are words the script missed.
PLACE_BY_EYE = {'bq045': False, **dict.fromkeys('bq004 bq071 bq094 bq109 bq140 bq145 bq157'.split(), True)}
HOLIDAY = 'bq018 bq031 bq109 bq124 bq130 bq140 bq144 bq151 bq157'.split()    # read in context: shipping deadlines and sales don't count

DAY = r'(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?'
TIME = r'\d{1,2}(?::\d\d)?'
HOURS = re.compile(DAY + r'[^\n]{0,60}?' + TIME + r'\s*(?:am|pm|a\.m|p\.m|a|p|-|–|to)|(?:open|hours)[^\n]{0,40}' + TIME + r'\s*(?:am|pm)|(?:daily|every ?day)[^\n]{0,30}'
                   + TIME + r'\s*(?:am|pm)|' + TIME + r'\s*(?:am|pm)\s*(?:-|–|to)\s*' + TIME + r'\s*(?:am|pm)', re.I)
ADDRESS = re.compile(r'\b\d{1,5}[A-Z]?\s+(?:[NSEW]\.?\s+|North |South |East |West |NE |NW |SE |SW )?(?:[A-Z][\w\'’.-]*\s+|\d+(?:st|nd|rd|th)\s+){1,4}'
                     r'(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Dr|Drive|Ln|Lane|Way|Hwy|Highway|Pkwy|Parkway|Pl|Place|Ct|Court|Sq|Square|Pike|Plaza|Broadway|'
                     r'Ter|Trail|Suite|Circle|Cir|Mall|Row|Loop|Center)\b', re.I)
ZIP = re.compile(r'\b(?:[A-Z]{2}|Illinois|Ohio|Texas|Georgia|Colorado|Washington|Oregon|Minnesota|Missouri|Kansas|Wisconsin|Tennessee|Massachusetts|Pennsylvania|'
                 r'Arizona|North Carolina|Indiana|New Jersey|Kentucky)\.?,?\s+\d{5}\b')
CITY = re.compile(r'([A-Z][a-z]+(?: [A-Z][a-z]+)?),?\s+(?:IL|OH|TX|GA|CO|WA|OR|MN|MO|KS|WI|TN|MA|PA|AZ|NC|IN|NJ|KY|SC)\b')
CITIES = {'Chicago', 'Seattle', 'Portland', 'Denver', 'Boulder', 'Atlanta', 'Dallas', 'Fort Worth', 'Milwaukee', 'Minneapolis', 'St. Paul', 'Boston', 'Cambridge',
          'Philadelphia', 'Pittsburgh', 'Charlotte', 'Raleigh', 'Durham', 'Cary', 'Columbus', 'Cincinnati', 'Kansas City', 'St. Louis', 'Nashville', 'Phoenix', 'Scottsdale',
          'Tempe', 'Naperville', 'Evanston', 'Oak Park', 'Carmel', 'Roseville', 'Capitol Hill', 'Main Line', 'Columbia', 'Kennesaw', 'Marietta', 'Franklin'}

shops = json.load(open(os.path.join(WORK, 'bq_sites.json')))
runs = defaultdict(dict)
for line in open(os.path.join(WORK, 'bq.jsonl')):
    r = json.loads(line)
    runs[r['slug']][r['mode']] = r


def readable(r):
    return (r.get('status') == 200 and len(r.get('text', '')) > 60
            and not re.search(r'Just a moment|Access denied|Attention Required|Verifying', r.get('title', '') + r['text'][:200], re.I))


ok = [s['slug'] for s in shops if s['slug'] not in SPAM + ERROR_PAGE + CLOSED + NOT_A_SHOP and readable(runs[s['slug']].get('phone', {}))]
text = {s: '\n'.join(r.get('text', '') + '\n' + r.get('visible', '') for r in runs[s].values()) for s in ok}
links = {s: ' '.join(x for r in runs[s].values() for x in r.get('links', [])) for s in ok}
first = {s: runs[s]['phone'].get('firstText') or '' for s in ok}
towns = {c for c in CITIES | {m[1] for s in ok for m in CITY.finditer(text[s])} if len(c) > 3 and c.lower() not in ('suite', 'street', 'avenue', 'road', 'unit', 'shop')}


def placed(s):
    if s in PLACE_BY_EYE:
        return PLACE_BY_EYE[s]
    return bool(ADDRESS.search(first[s]) or ZIP.search(first[s]) or HOURS.search(first[s]) or any(re.search(r'\b' + re.escape(c) + r'\b', first[s], re.I) for c in towns))


def signup(s):
    box = runs[s]['phone'].get('overlay')
    return s in LATE_POPUPS or bool(box and s not in NOT_SIGNUPS and not re.search(r'cookie|privacy|consent|personal information|Access Denied', box['text'], re.I))


print(json.dumps({
    'addresses': len(shops), 'spam': len(SPAM), 'no_dns': len(NO_DNS), 'error_or_parked': len(ERROR_PAGE), 'closing_notice': len(CLOSED), 'not_a_shop': len(NOT_A_SHOP),
    'unreadable': len(shops) - len(ok) - len(SPAM + NO_DNS + ERROR_PAGE + CLOSED + NOT_A_SHOP), 'homepages_read': len(ok),
    'town_address_or_hours_on_first_phone_screen': sum(map(placed, ok)),
    'hours_on_homepage': sum(bool(HOURS.search(text[s])) for s in ok),
    'address_on_homepage': sum(bool(ADDRESS.search(text[s]) or ZIP.search(text[s])) for s in ok),
    'holiday_hours_on_homepage': sum(s in HOLIDAY for s in ok),
    'cart': sum(bool(re.search(r'/cart|cart\b|checkout|add to bag', links[s] + ' ' + text[s], re.I)) for s in ok),
    'signup_box_over_page': sum(map(signup, ok)),
    'phone_link': sum(runs[s]['phone'].get('tel', 0) > 0 for s in ok),
    'events_link': sum(bool(re.search(r'\bevents?\b|trunk show', links[s], re.I)) for s in ok),
}, indent=1))
