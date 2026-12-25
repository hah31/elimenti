#!/usr/bin/env python3
"""Totals for /guides/how-long-does-a-website-take/ and /guides/questions-to-ask-a-web-designer/.

Usage: python3 analyze.py WORKDIR
WORKDIR holds firms.jsonl (crawl.py) and three hand-checked files keyed by domain. It names firms, so it stays out of the repo.
  labels.json     {"price": [...], "own": [...], "time": [...]}  firms with a statement of each kind
  timelines.json  {domain: [short, long]}                         weeks for a normal business website
  prices.json     {domain: dollars}                               the firm's lowest price for a business website
"""
import json
import os
import statistics
import sys

WORK = sys.argv[1]
load = lambda name: json.load(open(os.path.join(WORK, name)))
labels, weeks, prices = load('labels.json'), load('timelines.json'), load('prices.json')
firms = [json.loads(line) for line in open(os.path.join(WORK, 'firms.jsonl'))]
read = {f['domain'] for f in firms if sum(len(t) for t in (f.get('pages') or {}).values()) > 1500}     # less than that is a blocked or empty site
own, price, time = (set(labels[k]) for k in ('own', 'price', 'time'))
assert time == set(weeks) and set(prices) <= time and time | price | own <= read
median = lambda values: round(statistics.median(values), 2)
middle = [(a + b) / 2 for a, b in weeks.values()]
bucket = lambda low, high: sum(low < m <= high for m in middle)
band = lambda low, high: [weeks[d] for d, p in prices.items() if low <= p < high]
print(json.dumps({
    'firms_listed': len(firms), 'websites_read': len(read),
    'publishes': {'timeline': len(time), 'price_for_a_website': len(price), 'client_owns_the_site': len(own),
                  'all_three': len(time & price & own), 'none': len(read - time - price - own)},
    'timeline_weeks': {'median_short_end': median([a for a, _ in weeks.values()]), 'median_long_end': median([b for _, b in weeks.values()]),
                       'middle_of_range': {'2_or_less': bucket(0, 2), 'over_2_to_4': bucket(2, 4), 'over_4_to_6': bucket(4, 6), 'over_6_to_8': bucket(6, 8),
                                           'over_8_to_12': bucket(8, 12), 'over_12': bucket(12, 999)},
                       'range_includes_6_weeks': sum(a <= 6 <= b for a, b in weeks.values()), 'a_week_or_less': sum(b <= 1 for _, b in weeks.values())},
    'by_lowest_price': {name: {'firms': len(band(a, b)), 'weeks': [median([x for x, _ in band(a, b)]), median([y for _, y in band(a, b)])]}
                        for name, a, b in (('under_2000', 0, 2000), ('2000_to_4999', 2000, 5000), ('5000_to_9999', 5000, 10000), ('10000_and_up', 10000, 10**9))},
}, indent=1))
