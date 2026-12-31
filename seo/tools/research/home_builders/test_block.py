#!/usr/bin/env python3
"""Write the kitchen table test into /custom-home-builder-websites/.

Usage:
    python3 seo/tools/research/home_builders/test_block.py

Everything between the two "kitchen table test" comments on that page comes from here: the 16 questions, the
advice, the fill-in sentences, and the numbers from seo/data/custom-home-builders-2026-summary.json. Edit the
words below, not the page. The rest of the page is edited by hand. assets/js/builder-test.js does the scoring.
"""
import os
import re

from house import STAGES, house, sprite
from questions import Q, ROOT, S, asked, share, straight

PAGE = os.path.join(ROOT, 'custom-home-builder-websites', 'index.html')
START, END = '<!-- kitchen table test: written by seo/tools/research/home_builders/test_block.py -->', '<!-- /kitchen table test -->'
X, C = S['extra'], S['score']['counts']

# code: (what to write, the sentences to fill in). Square brackets become blanks.
T = {
    'COST': ('Nobody expects a quote from a website. They want to know whether to pick up the phone, and a starting price tells them. So does a range per square foot, or two finished houses with what they cost. Say whether the land is in the number, and put a date on it.',
             'Most of the houses we finished in the last two years cost between [low] and [high] to build, not counting the land. That works out to about [low] to [high] a square foot. The lot, the windows and the kitchen move it the most. (Updated [month and year].)'),
    'INCLUDED': ('Most buyers have never heard the word allowance, and it’s the one that catches them. Explain it in a sentence. Then list what you leave out, because they’ll find out anyway.',
                 'Our price covers [what’s in it]. It doesn’t cover [what isn’t, like landscaping, window coverings or the well]. An allowance is money set aside for things you haven’t picked yet, like tile and lights. We set ours from [what recent clients spent].'),
    'CONTRACT': ('Builders can argue about this all day. Most buyers don’t know what either phrase means. Say which one you use, what it means, and who pays if the job runs over.',
                 'We build on a [fixed-price or cost-plus] contract. In plain terms, that means [one sentence]. If the job runs over, [who] pays the difference. Our fee is [how you set it].'),
    'CHANGES': ('Everybody changes something. What worries them is the argument about it later.',
                'You can change things after we start. Before anyone picks up a tool, you get the price and the extra days in writing, and nothing happens until you sign it. On top of the work itself, we charge [your change fee, or nothing].'),
    'TIMELINE': ('Give two numbers: first meeting to permit, then digging to keys. Buyers don’t know the first one exists, and they’ll think you’re late before you’ve started.',
                 'Plan on about [number] months from our first meeting to a permit, and [low] to [high] months from digging to keys. Our last three houses took [number], [number] and [number]. What usually slows us down is [winter, the county, window orders].'),
    'PROCESS': ('Your steps are probably the same as the next builder’s. What isn’t on most sites is the family’s part: what you need from them, and when.',
                'There are [number] steps: [name them]. Your busy stretch is month [number] to month [number], when you pick [cabinets, tile, lights]. You’ll get the whole list with dates [when], so nobody’s choosing grout from a parking lot.'),
    'SUPERVISION': ('They like you. They want to know if they’ll see you again after they sign. Name the person who’ll be there, and say how many houses that person runs at once.',
                    '[Name] runs your job from the first stake to the last light switch and is on site [how often], with [number] houses going at a time. You’ll have the cell number.'),
    'COMMUNICATION': ('Every builder promises regular updates. Pick a day and promise that.',
                      'Every [day] you get [photos, a short email, a call]: what got done, what’s next and what we need you to decide. If something goes wrong, you hear it from us, the same day.'),
    'VISITS': ('The walk before the drywall goes up is the last time anyone sees the pipes and wires. Tell them you do it, and that they can bring an inspector.',
               'Yes. We walk the house with you [number] times: before the drywall goes up, [when], and before you get the keys. Bring your own inspector if you like. In between, call [name] first. It’s a work site.'),
    'WARRANTY': (f'{share("WARRANTY")}% of sites mention a warranty. About {X["warranty_length_share_pct"]}% say how long it lasts. Say how long, what it covers, and who picks up the phone in month nine.',
                 '[Number] year on our work, [number] on the plumbing, wiring and heating, [number] on the structure. At month [number] we come back and walk the house with you. When something breaks, call [name]. You’ll hear back within [time].'),
    'ENERGY': ('One test result says more than a paragraph about quality. If you test your houses for air leaks, publish the number and what your code allows.',
               'Walls: [what’s in them]. Attic: R-[number]. Windows: [brand and rating]. Our last house tested at [number] air changes an hour. The code here allows [number]. Lower is tighter.'),
    'PASTWORK': ('Nearly everyone has photos. Two in three of the house pages we opened don’t give the size, the year or the architect. Three facts and one sentence about what was hard puts you ahead of most of the trade.',
                 '[House or street name], [town]. [Size] square feet, finished in [year], drawn by [architect]. The hard part was [the slope, the setback, the 14-foot doors], so we [what you did about it].'),
    'REFERENCES': (f'The one the lists ask about most: {asked("REFERENCES")} of 40. A row of gold stars isn’t a phone number.',
                   'Ask them yourself. Tell us what you’re planning and we’ll put you in touch with [number] families who’ve built with us, including one who moved in more than [number] years ago.'),
    'EXPERIENCE': ('Years are easy to round up. Count houses.',
                   'We’ve built [number] houses since [year], all within [number] miles of [town]. We start about [number] a year.'),
    'LICENSE': ('Show the number and link to your state’s lookup page. Some states want it in your advertising anyway: <a class="text-link" href="/construction-company-websites/#license-numbers">here are nine of them</a>.',
                '[State] license [number]. Look us up at [your state’s lookup page]. We carry general liability and workers’ compensation insurance, and our agent will send you the certificate if you ask.'),
    'DESIGN': ('Most sites cover this one. Say which way you like to work, and who owns the drawings at the end.',
               'Yes. About [number] in ten of our houses start with the owner’s own architect. The rest start with [our designer, or a plan we change]. Either way, the drawings belong to [who].'),
}
GROUPS = [
    ('The money', ('COST', 'INCLUDED', 'CONTRACT', 'CHANGES')),
    ('The months it takes', ('TIMELINE', 'PROCESS', 'SUPERVISION', 'COMMUNICATION', 'VISITS')),
    ('After they move in', ('WARRANTY', 'ENERGY')),
    ('Who you are', ('PASTWORK', 'REFERENCES', 'EXPERIENCE', 'LICENSE', 'DESIGN')),
]
# What to write first, for the "start with" line: the money and the calendar, then the rest by how few sites answer.
FIRST = ['COST', 'TIMELINE', 'CONTRACT', 'WARRANTY', 'INCLUDED', 'CHANGES', 'SUPERVISION', 'COMMUNICATION', 'VISITS', 'PROCESS', 'REFERENCES', 'LICENSE', 'PASTWORK', 'EXPERIENCE', 'DESIGN', 'ENERGY']
NAMES = {'COST': 'what it costs', 'TIMELINE': 'how long it takes', 'CONTRACT': 'fixed price or cost plus', 'WARRANTY': 'the warranty', 'INCLUDED': 'what’s included', 'CHANGES': 'what happens with changes', 'SUPERVISION': 'who’s on site', 'COMMUNICATION': 'how they’ll hear from you', 'VISITS': 'when they can visit', 'PROCESS': 'the steps', 'REFERENCES': 'who they can call', 'LICENSE': 'your license and insurance', 'PASTWORK': 'the houses you’ve built', 'EXPERIENCE': 'how long you’ve done this', 'DESIGN': 'plans and architects', 'ENERGY': 'how tight the house is'}
codes = [c for _, g in GROUPS for c in g]
assert sorted(codes) == sorted(Q) == sorted(T) == sorted(FIRST) == sorted(NAMES)
# Prose checks: "nearly everyone has photos", "two in three", "ahead of most of the trade"
assert share('PASTWORK') > 80 and S['project_pages']['none'] > 64 and asked('REFERENCES') == max(asked(c) for c in Q)


def blanks(t):
    return re.sub(r'\[([^\]]+)\]', r'<b class="blank">\1</b>', t)


def item(c):
    k = c.lower()
    first = ' open' if c == GROUPS[0][1][0] else ''  # so a visitor sees what's inside without clicking
    why, fill = T[c]
    return f'''                            <div class="ktest__item" id="ask-{k}">
                                <input type="checkbox" id="tick-{k}" data-name="{NAMES[c]}" data-first="{FIRST.index(c)}">
                                <label for="tick-{k}">{Q[c][1]} <small>{share(c)}% of builders’ sites answer</small></label>
                                <details{first}>
                                    <summary>What to write<span class="visually-hidden"> about {NAMES[c]}</span></summary>
                                    <p>{why}</p>
                                    <blockquote class="ktest__fill" id="fill-{k}">{blanks(fill)}</blockquote>
                                    <p class="ktest__copy"><button type="button" data-copy="fill-{k}">Copy the sentences<span class="visually-hidden"> about {NAMES[c]}</span></button> <span role="status"></span></p>
                                </details>
                            </div>'''


groups = '\n'.join(f'''                        <fieldset class="ktest__group">
                            <legend>{name}</legend>
{chr(10).join(item(c) for c in g)}
                        </fieldset>''' for name, g in GROUPS)
block = f'''{START}
                {sprite()}
                <div class="ktest" id="kitchen-table" data-below="{','.join(str(x) for x in S['score']['pct_below'])}" data-none="{C[0]}" data-all="{C[16]}" data-total="{S['funnel']['builders']:,}" data-typical="{S['score']['median']:g}" data-stages="{'|'.join(f'{n}:{t}' for n, t in STAGES)}">
                    <p class="ktest__source">The kitchen table test, from elimenti.com/custom-home-builder-websites. The percentages come from Elimenti’s December 2026 study of {S['funnel']['builders']:,} custom home builders’ websites.</p>
                    <div class="ktest__list">
{groups}
                    </div>
                    <div class="ktest__side">
                        <div class="ktest__meter">
                            {house(16, numbered=True)}
                            <p class="ktest__score" role="status"><strong>0 of 16</strong> <span>An empty lot</span></p>
                        </div>
                        <div class="ktest__result">
                            <p class="ktest__compare">Tick what your site answers. The house goes up as you go.</p>
                            <p class="ktest__next" hidden></p>
                            <div class="ktest__tools">
                                <button type="button" data-act="copy">Copy what I’m missing</button>
                                <button type="button" data-act="print">Print the test</button>
                                <button type="button" data-act="reset">Start over</button>
                                <span role="status"></span>
                            </div>
                        </div>
                    </div>
                </div>
                {END}'''
s = open(PAGE).read()
if START not in s:
    raise SystemExit('put the two comments on the page first:\n' + START + '\n' + END)
a, b = s.index(START), s.index(END) + len(END)
open(PAGE, 'w').write(s[:a] + straight(block) + s[b:])
print('test written:', len(block) // 1024, 'KB')
