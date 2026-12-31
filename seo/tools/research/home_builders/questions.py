"""The 16 questions: short names, how a buyer says them, and what counted as an answer.

The share of websites and the number of lists that ask come from seo/data/custom-home-builders-2026-summary.json.
"""
import html
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
S = json.load(open(os.path.join(ROOT, 'seo', 'data', 'custom-home-builders-2026-summary.json')))

# code: (short name, the question, what counted as an answer)
Q = {
    'PASTWORK': ('Past work', 'What have you built?', 'A gallery, portfolio or project page'),
    'DESIGN': ('Design', 'Can we bring our own architect?', 'Architects, a buyer’s own plans, or a design service'),
    'EXPERIENCE': ('Experience', 'How long have you been doing this?', 'Years in business or number of homes built'),
    'REFERENCES': ('References', 'What do your past clients say?', 'Reviews, testimonials or references'),
    'SUPERVISION': ('Who runs the job', 'Who’s actually on site?', 'Who manages the job, or how often the owner is there'),
    'PROCESS': ('Process', 'What happens, in what order?', 'Steps, stages or a process section'),
    'ENERGY': ('Energy', 'How efficient will it be?', 'Energy efficiency, or how the house is built for it'),
    'WARRANTY': ('Warranty', 'Is there a warranty?', 'Any warranty on the house'),
    'VISITS': ('Visits', 'Can we come and see it?', 'Walkthroughs, site visits or inspections'),
    'LICENSE': ('License and insurance', 'Are you licensed and insured?', 'Licensed, insured, or a license number'),
    'COMMUNICATION': ('Updates', 'How will we hear from you?', 'Regular updates or meetings, or a client portal'),
    'INCLUDED': ('What’s included', 'What’s included, and what’s extra?', 'Allowances, standard features or what the price covers'),
    'CHANGES': ('Changes', 'What if we change our minds?', 'Change orders, or changes after signing'),
    'TIMELINE': ('Build time', 'How long will it take?', 'A number of months or weeks for a build'),
    'COST': ('Cost', 'What will it cost?', 'A price, a range or a cost per square foot to build'),
    'CONTRACT': ('Contract', 'Fixed price or cost plus?', 'Fixed price, cost plus, open book or how the fee works'),
}
ROWS = [
    ('Most sites answer these', ('PASTWORK', 'DESIGN', 'EXPERIENCE', 'REFERENCES')),
    ('About half answer these', ('SUPERVISION', 'PROCESS', 'ENERGY', 'WARRANTY')),
    ('About four in ten, or fewer', ('COMMUNICATION', 'VISITS', 'LICENSE', 'INCLUDED')),
    ('One in four, or fewer', ('CHANGES', 'TIMELINE', 'COST', 'CONTRACT')),
]


def share(code):
    return S['questions'][code]['share_pct']


def asked(code):
    return S['questions'][code]['checklists']


order = [c for _, row in ROWS for c in row]
assert sorted(order) == sorted(Q) and all(share(a) >= share(b) for a, b in zip(order, order[1:])), 'rows are out of order'
assert min(share(c) for c in ROWS[0][1]) >= 60 and all(40 <= share(c) <= 55 for c in ROWS[1][1])
assert all(30 <= share(c) <= 41 for c in ROWS[2][1]) and max(share(c) for c in ROWS[3][1]) <= 25


def e(s):
    return html.escape(str(s), quote=False)


def straight(s):
    """The site uses straight quotes everywhere, so the pages get them too."""
    return s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
