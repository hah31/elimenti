#!/usr/bin/env python3
"""Write the custom home builder study's page and CSV from its totals.

Usage:
    python3 seo/tools/research/home_builders/study_page.py

Reads seo/data/custom-home-builders-2026-summary.json and writes the <main> block of
research/custom-home-builder-website-study/index.html and the CSV beside it. Every number comes from
that file, and the lines that compare things are asserted here, so the page can't go on saying
something the data stopped supporting. Run seo/tools/build.py afterwards for the head, schema and footer.
"""
import csv
import os

from average import notes, window
from house import house, pieces_for, sprite
from questions import Q, ROOT, ROWS, S, asked, e, order, share, straight

DIR = os.path.join(ROOT, 'research', 'custom-home-builder-website-study')
PATH = '/research/custom-home-builder-website-study/'
CSV_NAME = 'custom-home-builder-website-study-2026.csv'
CHART = 'sixteen-questions-sixteen-houses.png'
AVERAGE = 'average-custom-home-builder-homepage.png'
REPO = 'https://github.com/hah31/elimenti/tree/main/seo/tools/research/home_builders'
F, X, C, PR, TM, FQ, W, PH, PP, EW = (S[k] for k in ('funnel', 'extra', 'combined', 'price', 'time', 'faq', 'words_pct', 'phrases_pct', 'project_pages', 'eight_words'))
N = F['builders']
NAMES = dict(TX='Texas', FL='Florida', NC='North Carolina', CA='California', MI='Michigan', VA='Virginia', SC='South Carolina', WI='Wisconsin', CO='Colorado', OH='Ohio', GA='Georgia', PA='Pennsylvania', MN='Minnesota', AZ='Arizona', IL='Illinois', TN='Tennessee', WA='Washington', MA='Massachusetts', NJ='New Jersey', NY='New York', IN='Indiana', MD='Maryland', MO='Missouri', ID='Idaho', UT='Utah', IA='Iowa', OK='Oklahoma', AL='Alabama')
ST = S['states']


def r(x):
    return int(x + 0.5)


def n0(x):
    return f'{x:,.0f}'


def usd(x):
    return f'${x:,.0f}'


def stat(fig, label):
    return f'                    <div class="stat"><span class="stat__figure">{fig}</span><span class="stat__label">{label}</span></div>'


def bars(rows, top=100):
    return '\n'.join(f'                        <li><span class="bars__label">{a}</span><span class="bars__track"><span class="bars__bar" style="width: {100 * v / top:.1f}%"></span></span><span class="bars__value">{t}</span></li>' for a, v, t in rows)


def table(head, rows, stack=False):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    lab = (lambda i: f' data-label="{head[i]}"') if stack else (lambda i: '')
    body = '\n'.join('                                <tr>' + f'<th scope="row">{x[0]}</th>' + ''.join(f'<td{lab(i)}>{c}</td>' for i, c in enumerate(x[1:], 1)) + '</tr>' for x in rows)
    return f'''<div class="table-wrap">
                            <table class="table{' table--stack' if stack else ''}">
                                <thead><tr>{th}</tr></thead>
                                <tbody>
{body}
                                </tbody>
                            </table>
                        </div>'''


def houses():
    out = []
    for cap, codes in ROWS:
        items = '\n'.join(f'''                            <li class="houses__item">{house(pieces_for(share(c)))}
                                <p class="houses__q">{Q[c][1]}</p>
                                <p class="houses__n"><strong>{share(c)}%</strong>{asked(c)} of {LISTS} lists ask it</p></li>''' for c in codes)
        out.append(f'''                        <div class="houses__row"><p class="houses__cap">{cap}</p>
                        <ol class="houses__set">
{items}
                        </ol></div>''')
    return '\n'.join(out)


# ---- The claims the prose makes, checked against the numbers ----
LISTS = S['checklists']['lists']
assert S['score']['median'] == 6 and LISTS == 40
assert asked('TIMELINE') > LISTS / 2 and share('TIMELINE') == 20 and share('COST') == 13 and share('CONTRACT') == 11
assert max(asked(c) for c in Q) == asked('REFERENCES')
assert 74 <= C['neither_pct'] <= 76 and r(100 * C['price_and_time'] / N) == 8
assert r(C['none_of_six_found_pct'] * (1 - C['silent_sample_with_something'] / C['silent_sample'])) in range(35, 41)
ALL_SIX = C['all_six_confirmed'] + C['one_short_that_qualify']
assert r(100 * ALL_SIX / N) == 2
assert S['forum']['topics']['work'] / S['forum']['about_builder'] > 0.5 and 30 < X['fix_share_pct'] < 45
assert PP['none'] > 64 and 33 <= PP['lt25'] <= 35
assert FQ['with']['mean_score'] > 10 and FQ['without']['mean_score'] < 6
best = [k for k, v in ST.items() if v['median_score'] == max(x['median_score'] for x in ST.values())]
assert sorted(best) == ['CO', 'ID'] and ST['CO']['median_score'] == 8
assert ST['IL']['neither_pct'] == max(v['neither_pct'] for v in ST.values())
assert sorted(sorted(ST, key=lambda k: -ST[k]['time_pct'])[:2]) == ['CO', 'UT'] and min(ST[k]['time_pct'] for k in ('CO', 'UT')) > 32
assert ST['IL']['median_score'] == min(v['median_score'] for v in ST.values()) == 5

SPAM = S['gambling_spam']
FILL = round(S['filler_text']['visitor_can_read_it'] / 10) * 10
assert FILL == 150 and SPAM['hidden_from_visitors'] > SPAM['homepages'] / 2
assert max(S['questions'][c]['margin'] or 0 for c in Q) == 9 and S['score']['mean_after_corrections'] - S['score']['mean'] < 0.5

QROWS = [(Q[c][1], Q[c][2], asked(c), f'{share(c)}%') for c in order]
SROWS = [(NAMES[k], v['builders'], f'{r(v["price_pct"])}%', f'{r(v["time_pct"])}%', f'{r(v["neither_pct"])}%', f'{r(v["warranty_pct"])}%', f'{v["median_score"]:g}') for k, v in sorted(ST.items(), key=lambda z: NAMES[z[0]])]
WORDS = [('Quality', 'quality'), ('Dream', 'dream'), ('Craftsmanship', 'craftsmanship'), ('Vision', 'vision'), ('Trust', 'trust'), ('Unique or one of a kind', 'one of a kind/unique'), ('Luxury', 'luxury'), ('Attention to detail', 'attention to detail'), ('Exceptional', 'exceptional')]
assert [W[k] for _, k in WORDS] == sorted((W[k] for _, k in WORDS), reverse=True)
SRC = S['checklists']['sources']
CHECK = [(Q[c][1], 'Every one was read' if isinstance(S['questions'][c]['checked'], str) else f'{S["questions"][c]["checked"]["matches_right"]} of {S["questions"][c]["checked"]["of"]}', '&ndash;' if isinstance(S['questions'][c]['checked'], str) else f'{S["questions"][c]["checked"]["missed"]} of {S["questions"][c]["checked"]["of_no_match"]}', f'{S["questions"][c]["found_pct"]}%', f'{share(c)}%', '&ndash;' if S['questions'][c]['margin'] is None else f'&plusmn;{S["questions"][c]["margin"]}') for c in order]

main = f'''    <main id="main">
        {sprite()}
        <section class="page-hero">
            <h1>We read {n0(N)} custom home builders’ websites</h1>
            <p class="lede">Every couple about to hire a builder gets the same homework: a list of questions to ask. We collected {LISTS} of those lists, found the 16 questions that keep coming back, and read {n0(N)} builders’ websites to see which ones they answer. The typical site answers six. It shows the houses and skips the money.</p>
            <p class="legal-date"><strong>By <a href="/about/">Hashim H.</a>, Elimenti.</strong> Published December 31, 2026. Websites read December 31, 2026. Elimenti is a web design studio, and this is what we learned before writing <a href="/custom-home-builder-websites/">our page for home builders</a>.</p>
            <div class="actions">
                <a href="{PATH}{CSV_NAME}" class="btn btn--primary">Download the numbers (CSV)</a>
                <a href="{PATH}{CHART}" class="btn btn--ghost">Download the houses (PNG)</a>
            </div>
        </section>

        <div class="prose">
            <section>
                <h2>Key findings</h2>
                <div class="stats">
{stat('6 of 16', 'questions get an answer on the typical custom home builder’s website.')}
{stat(f'{share("COST")}%', 'of builders’ websites say anything about what it costs to build a house.')}
{stat(f'{share("TIMELINE")}%', f'say how long a house takes. More than half of the lists tell buyers to ask.')}
{stat(f'{r(100 * ALL_SIX / N)}%', 'cover all of the hard part: cost, what’s included, the contract, changes, build time and repairs.')}
                </div>
                <p>We were easy graders. One sentence anywhere on the site counted as an answer, even a vague one.</p>
                <p>No builder is named, here or in the files. We publish totals only.</p>
            </section>

            <section id="questions" class="wide">
                <h2>Sixteen questions, sixteen houses</h2>
                <p>Banks hand out these lists. So do magazines, builders’ associations and two attorneys general, and the same subjects keep coming back. Each house below is as finished as the share of builders’ websites that answer the question under it. Nobody gets to move in.</p>
                <figure class="houses">
{houses()}
                </figure>
                <p>Look at the top row and then the bottom one. The top row is a brochure: here’s what we’ve built, here’s who liked it. The bottom row is what two people talk about in the car on the way home.</p>
                <p>The warranty is in the middle, and it’s softer than it looks. {share('WARRANTY')}% of sites mention one. About {X['warranty_length_share_pct']}% say how long it lasts.</p>
                <details class="more">
                    <summary>The same numbers as a table, with what counted as an answer</summary>
                    {table(['Question', 'What counted', f'Lists that ask (of {LISTS})', 'Websites that answer'], QROWS, stack=True)}
                </details>
            </section>

            <section id="money">
                <h2>What builders’ websites say about cost and time</h2>
                <p>Three in four builders’ websites ({r(C['neither_pct'])}%) give neither a price nor a build time. {r(100 * C['price_and_time'] / N)}% give both.</p>
                <p>The ones who do talk about money don’t post a price list. They give people something to hold on to:</p>
                <ul>
                    <li><strong>By the square foot.</strong> {PR['per_sqft']['builders']} builders do this. The median range is {usd(PR['per_sqft']['median_low'])} to {usd(PR['per_sqft']['median_high'])} a square foot.</li>
                    <li><strong>Where they start.</strong> {PR['starting']['builders']} name a starting price for a house. The median is {usd(PR['starting']['median'])}.</li>
                    <li><strong>How long it takes.</strong> {n0(TM['builders'])} give a build time, most often as a range. The median is {TM['all']['median_low']:g} to {TM['all']['median_high']:g} months. {TM['first_meeting_to_move_in']['builders']} count from the first meeting to moving in, and there it’s {TM['first_meeting_to_move_in']['median_low']:g} to {TM['first_meeting_to_move_in']['median_high']:g}.</li>
                </ul>
                <p>Those are what websites say, not what houses cost. A builder in a cheap county and a builder on a cliff are both in there.</p>
                <p>Then there are the {PR['other_kinds']['only_form_brackets']} builders whose only dollar figures are in the contact form. They ask what your budget is, in brackets, and never say which bracket their houses are in.</p>
            </section>

            <section id="fixing">
                <h2>The question people take to strangers</h2>
                <p>We also read {n0(S['forum']['threads'])} conversations from the last three years on <a class="text-link" href="https://www.houzz.com/discussions/building-a-home">Houzz’s Building a Home forum</a>. {S['forum']['about_builder']} were mainly about somebody’s builder. Half of those ({S['forum']['topics']['work']}) were the same question in different words. Something looks wrong. Is this normal, and who has to fix it?</p>
                <p>Those people already have a builder. They’re asking the internet anyway.</p>
                <p>About {X['fix_share_pct']}% of builders’ websites say anything about what happens when something needs fixing.</p>
            </section>

            <section id="average" class="wide">
                <h2>The average custom home builder’s homepage</h2>
                <p>We took the most common choice for each part of a homepage and put them all on one page. The company is made up. You’ve seen it anyway.</p>
                <figure class="avgsite">
                    {window()}
                    {notes()}
                </figure>
                <p><a class="text-link" href="{PATH}{AVERAGE}">Download this picture (PNG)</a></p>
            </section>

            <section id="words">
                <h2>The words on builders’ homepages</h2>
                <figure class="chart">
                    <figcaption>
                        <span class="chart__title">Share of custom home builders’ homepages that use each word</span>
                        <span class="chart__note">{n0(N)} homepages, read December 31, 2026.</span>
                    </figcaption>
                    <ol class="bars">
{bars([(a, W[k], f'{r(W[k])}%') for a, k in WORDS])}
                    </ol>
                </figure>
                <p>Take eight of them: dream, quality, craftsmanship, vision, trust, attention to detail, luxury, exceptional. Two homepages in three use at least three. {EW['all_eight']} use all eight.</p>
                <p>There’s nothing wrong with any of those words. But if a couple has four builders open in four tabs, all four are using them.</p>
            </section>

            <section id="houses">
                <h2>A photo gallery with a street name on it</h2>
                <p>Many builders give each finished house its own page, which is the right idea. We opened {n0(PP['pages'])} of those pages from {n0(PP['builders'])} builders. The typical one has {PP['median_images']} pictures and {PP['median_words']} words. What’s missing is the part you can’t see in a picture:</p>
                <ul>
                    <li>{r(PP['size'])}% say how big the house is.</li>
                    <li>{r(PP['arch'])}% say who the architect was.</li>
                    <li>{r(PP['year'])}% say what year it was finished.</li>
                    <li>{r(PP['none'])}% give none of the three, and a third have fewer than 25 words on the whole page.</li>
                </ul>
                <p>Somebody spent a year on that house. The page says “Oak Street.”</p>
                <p>Two things we found and weren’t looking for. On about {FILL} builders’ sites you can still read the template’s filler text. One has a questions page that asks “When will the project be completed?” and answers in fake Latin.</p>
                <p>And {SPAM['homepages']} homepages had gambling links or gambling text on them. On most of those it’s hidden from visitors, so the owner has probably never seen it. That usually means somebody broke in. To check your site, search Google for <code>site:yourcompany.com casino</code>. If something comes up, that’s <a class="text-link" href="/one-time-wordpress-fixes/">a fixable problem</a>.</p>
            </section>

            <section id="faq-pages">
                <h2>The page that answers the most</h2>
                <p>{r(FQ['with_page_pct'])}% of builders have a page of questions and answers. Their sites answer {r(FQ['with']['mean_score'])} of the 16 on average. The rest answer {r(FQ['without']['mean_score'])}.</p>
                {table(['Says something about', 'Sites with a questions page', 'Sites without one'], [(a, f'{FQ["with"][k]}%', f'{FQ["without"][k]}%') for a, k in (('Cost', 'cost_pct'), ('Build time', 'timeline_pct'), ('Contract', 'contract_pct'), ('Changes', 'changes_pct'), ('Warranty', 'warranty_pct'))])}
                <p>That doesn’t prove the page did it. Builders who like explaining things are the ones who write one. But it doesn’t need new photos or a new design, so if you only add one page this year, add that one. Our <a class="text-link" href="/custom-home-builder-websites/#test">kitchen table test</a> has all 16 questions with sentences you can fill in.</p>
            </section>

            <section id="states">
                <h2>Custom home builders’ websites, state by state</h2>
                <p>Builders in Colorado and Idaho say the most: the typical site there answers 8 of the 16. In Colorado and Utah, about one in three gives a build time. Illinois, where we are, is at the quiet end. {r(ST['IL']['neither_pct'])}% of its {ST['IL']['builders']} builders give neither a price nor a time.</p>
                <p class="swipe">Swipe the table sideways to see all seven columns.</p>
                {table(['State', 'Builders', 'Cost', 'Build time', 'Neither', 'Warranty', 'Answers, of 16'], SROWS)}
                <p class="table-note">The {len(ST)} states with 60 or more builders in the study. Cost, build time and warranty are the share of websites that say anything about it. “Answers” is the typical site. In a state with 70 builders these figures can be off by ten points either way, so don’t read much into small gaps.</p>
            </section>

            <section id="quote">
                <h2>Sentences you can quote</h2>
                <p>Each one stands on its own and says where the number comes from.</p>
                <ul>
                    <li>Elimenti’s 2026 custom home builder website study read the websites of {n0(N)} custom home builders in every US state and Washington, DC.</li>
                    <li>In Elimenti’s 2026 study of {n0(N)} custom home builders’ websites, {share('COST')}% said anything about what it costs to build a house.</li>
                    <li>In Elimenti’s 2026 study of {n0(N)} custom home builders’ websites, {share('TIMELINE')}% said how long a house takes to build.</li>
                    <li>In Elimenti’s 2026 study of {n0(N)} custom home builders’ websites, {r(C['neither_pct'])}% gave neither a price nor a build time.</li>
                    <li>The typical custom home builder’s website answers 6 of the 16 questions that buyers are most often told to ask, according to Elimenti’s 2026 study of {n0(N)} websites.</li>
                    <li>Among the {PR['per_sqft']['builders']} custom home builders’ websites in Elimenti’s 2026 study that give a cost per square foot, the median range was {usd(PR['per_sqft']['median_low'])} to {usd(PR['per_sqft']['median_high'])}.</li>
                    <li>In Elimenti’s 2026 study, the median build time given on custom home builders’ websites was {TM['all']['median_low']:g} to {TM['all']['median_high']:g} months ({n0(TM['builders'])} websites).</li>
                    <li>{r(W['dream'])}% of custom home builders’ homepages use the word “dream,” according to Elimenti’s 2026 study of {n0(N)} websites.</li>
                    <li>WordPress runs {S['platforms_pct']['WordPress']:.0f}% of the {n0(N)} custom home builders’ websites in Elimenti’s 2026 study. Wix runs {S['platforms_pct']['Wix']:.0f}% and Squarespace {S['platforms_pct']['Squarespace']:.0f}%.</li>
                </ul>
            </section>

            <section id="method">
                <h2>How we did this</h2>
                <dl class="glance">
                    <dt>The questions</dt>
                    <dd>{LISTS} published lists of what to ask a home builder, {S['checklists']['questions']} questions in all. {S['checklists']['by_type']["Builders' associations"]} come from builders’ associations, {S['checklists']['by_type']['Consumer protection']} from consumer protection offices and the Better Business Bureau, {S['checklists']['by_type']['Newspapers and magazines']} from newspapers and magazines, and {S['checklists']['by_type']['Banks, agents and suppliers']} from banks, agents, plan sellers and suppliers. We sorted every question by subject and kept the 16 subjects that at least 11 lists ask about. The next two down were payment schedules (10 lists) and subcontractors (9). The buyer’s loan, the land and the neighborhood came up less. <a class="text-link" href="#lists">All {LISTS} are linked below.</a></dd>
                    <dt>The builders</dt>
                    <dd>We started with {n0(F['listings'])} listings for builders and building contractors in <a class="text-link" href="https://overturemaps.org/">Overture Maps</a>, an open map dataset (release December 16, 2026). They led to {n0(F['websites'])} websites. We left out chains and places marked closed and opened {n0(F['opened'])}. {n0(F['loaded'])} loaded, and {n0(F['say_custom_homes'])} talk about building custom homes. Then we took out national builders, remodelers, suppliers, directories and anyone who mentions custom homes only in passing. The {n0(1154)} doubtful ones were read one at a time. That left {n0(N)}.</dd>
                    <dt>The reading</dt>
                    <dd>Up to 15 pages a site, {n0(S['pages_read'])} in all: the homepage first, then the pages most likely to have answers, such as process, cost, questions, warranty and about. We skipped pages a site asks crawlers to leave alone, and we didn’t try to get past bot checks.</dd>
                    <dt>The grading</dt>
                    <dd>Written rules looked for each of the 16. Every price and every build time was then read one by one, because those are easy to get wrong: a siding warranty isn’t a build time, and a loan limit isn’t a price. The first reading missed some, so we went back over every site that mentioned money or months and hadn’t counted. That added {S['second_pass']['prices_added']} prices and {S['second_pass']['build_times_added']} build times. For the other 14, we pulled 40 sites where a rule found an answer and 40 where it didn’t, read what each one said on the subject, and corrected the share for both kinds of mistake. The table below has the counts and the margin on each.</dd>
                    <dt>The scores</dt>
                    <dd>A site’s score out of 16, and the state table, come straight from the rules. Correcting their mistakes would move the average site from {S['score']['mean']:.2f} answers to {S['score']['mean_after_corrections']:.2f}, so “the typical site answers six” holds up, but don’t treat one site’s score as exact.</dd>
                    <dt>Limits</dt>
                    <dd>We read text. An answer that’s only in a video, a PDF or a picture didn’t count. {n0(S['sweep']['refused'])} websites turned our reader away, so they aren’t here, and neither are builders with no website or no map listing. The corrected shares can be off by up to nine points, and the table shows how much for each. And this says what a website covers, not how good the builder is.</dd>
                    <dt>Reproduce it</dt>
                    <dd>The <a class="text-link" href="{REPO}">scripts</a> and the totals are public. The list of builders is private.</dd>
                </dl>
                <details class="more">
                    <summary>How often the rules were right</summary>
                    {table(['Question', 'Answers found that were real', 'Answers it missed', 'Found by the rule', 'After correcting', 'Margin, points'], CHECK, stack=True)}
                </details>
                <details class="more" id="lists">
                    <summary>The {LISTS} lists</summary>
                    <ul>
{chr(10).join(f'                        <li><a class="text-link" href="{e(x["url"])}">{e(x["title"])}</a>, {e(x["publisher"])}</li>' for x in SRC)}
                    </ul>
                </details>
            </section>

            <section id="answers">
                <h2>Short answers</h2>
                <div class="faq-item">
                    <h3>How many custom home builders put prices on their website?</h3>
                    <p>About {share('COST')}%. In our study of {n0(N)} custom home builders’ websites, {PR['builders']} said something about what it costs them to build a house: a range, a starting price or a cost per square foot. Another {PR['other_kinds']['only_homes_for_sale']} showed prices only on finished homes for sale.</p>
                </div>
                <div class="faq-item">
                    <h3>What do custom home builders say they charge per square foot?</h3>
                    <p>The median range on the {PR['per_sqft']['builders']} websites that give one is {usd(PR['per_sqft']['median_low'])} to {usd(PR['per_sqft']['median_high'])} a square foot, as of December 2026. The range is wide: the lowest quarter start at {usd(PR['per_sqft']['low_quartiles'][0])} or less, the highest quarter at {usd(PR['per_sqft']['low_quartiles'][2])} or more. Ask whether a builder’s figure includes the land.</p>
                </div>
                <div class="faq-item">
                    <h3>How long do builders say a custom home takes?</h3>
                    <p>{TM['all']['median_low']:g} to {TM['all']['median_high']:g} months is the median range on the {n0(TM['builders'])} builders’ websites that give a time. Counted from the first meeting to moving in, it’s {TM['first_meeting_to_move_in']['median_low']:g} to {TM['first_meeting_to_move_in']['median_high']:g}.</p>
                </div>
                <div class="faq-item">
                    <h3>What should a custom home builder’s website say?</h3>
                    <p>Show the houses, then answer what buyers are told to ask: what it costs, what’s included, how the contract works, what changes cost, how long it takes, who’s on site, how you’ll keep them posted, and what the warranty covers and for how long. One site in eight mentions a price and one in five gives a build time, so a plain answer to either one stands out.</p>
                </div>
            </section>

            <section id="press">
                <h2>Press and reuse</h2>
                <p>Anyone can cite, quote or republish these findings and both pictures, as long as they credit Elimenti and link to this page. They’re published under the <a class="text-link" href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0</a> license. Suggested credit: “Elimenti, custom home builder website study, 2026.”</p>
                <p>Run a builders’ association, or write about the trade? Email <a class="text-link" href="mailto:hello@elimenti.com">hello@elimenti.com</a> and we’ll pull the numbers for your state, with the method.</p>
            </section>

            <section id="your-site">
                <h2>Want to know how your site did?</h2>
                <p>If you build custom homes, there’s a fair chance we read your website. <a class="text-link" href="/contact/">Ask us</a> and we’ll tell you, privately, which of the 16 it answers. No pitch attached unless you want one.</p>
                <p>Or do it yourself with <a class="text-link" href="/custom-home-builder-websites/#test">the kitchen table test</a>, and see <a class="text-link" href="/guides/custom-home-builder-website-examples/">the builders’ websites that answer the most</a>.</p>
            </section>
        </div>
    </main>'''

os.makedirs(DIR, exist_ok=True)
open(os.path.join(DIR, 'index.html'), 'w').write(straight(main) + '\n')
rows = [['section', 'item', 'measure', 'value', 'base'], ]
for c in order:
    q = S['questions'][c]
    rows += [['questions', Q[c][1].replace('’', "'"), 'lists that ask it (of 40)', q['checklists'], LISTS], ['questions', Q[c][1].replace('’', "'"), 'websites that answer it, corrected, %', q['share_pct'], N], ['questions', Q[c][1].replace('’', "'"), 'found by the rule, %', q['found_pct'], N]]
rows += [['score', f'{i} of 16', 'websites that answer this many', v, N] for i, v in enumerate(S['score']['counts'])]
rows += [['money and time', a, m, v, b] for a, m, v, b in (
    ('neither a price nor a build time', '% of websites', C['neither_pct'], N), ('a price and a build time', 'websites', C['price_and_time'], N),
    ('cost per square foot, low end', 'median, USD', PR['per_sqft']['median_low'], PR['per_sqft']['builders']), ('cost per square foot, high end', 'median, USD', PR['per_sqft']['median_high'], PR['per_sqft']['builders']),
    ('starting price', 'median, USD', PR['starting']['median'], PR['starting']['builders']), ('build time, short end', 'median, months', TM['all']['median_low'], TM['builders']), ('build time, long end', 'median, months', TM['all']['median_high'], TM['builders']))]
rows += [['homepage words', k, '% of homepages', v, N] for k, v in W.items()] + [['homepage phrases', k, '% of homepages', v, N] for k, v in PH.items()]
rows += [['pages about one house', a, '% of pages', PP[k], PP['pages']] for a, k in (('say the size', 'size'), ('say the year', 'year'), ('name the architect', 'arch'), ('none of the three', 'none'), ('under 25 words', 'lt25'))]
rows += [['platform', k, '% of websites', v, N] for k, v in S['platforms_pct'].items()]
for k, v in ST.items():
    rows += [['states', NAMES[k], m, v[f], v['builders']] for m, f in (('mention cost, %', 'price_pct'), ('give a build time, %', 'time_pct'), ('neither, %', 'neither_pct'), ('margin on neither, points', 'margin'), ('mention a warranty, %', 'warranty_pct'), ('contract type, %', 'contract_pct'), ('process, %', 'process_pct'), ('questions page, %', 'faq_page_pct'), ('median score of 16', 'median_score'))]
with open(os.path.join(DIR, CSV_NAME), 'w', newline='') as f:
    csv.writer(f).writerows(rows)
print('study page written:', len(main) // 1024, 'KB,', len(rows) - 1, 'rows in the CSV')
