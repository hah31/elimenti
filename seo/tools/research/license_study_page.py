#!/usr/bin/env python3
"""Write the contractor license number study's page and CSV from its totals.

Usage:
    python3 seo/tools/research/license_study_page.py

Reads seo/data/contractor-licenses-2026-summary.json and writes the <main> block of
research/contractor-license-number-study/index.html and the findings CSV beside it. Every
number on the page comes from that file, and the claims that compare groups ("roofers show it
most often") are asserted here, so the page can't say something the data stopped supporting.
Run seo/tools/build.py afterwards for the head, schema and footer.
"""
import csv
import html
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S = json.load(open(os.path.join(ROOT, 'seo', 'data', 'contractor-licenses-2026-summary.json')))
DIR = os.path.join(ROOT, 'research', 'contractor-license-number-study')
PATH = '/research/contractor-license-number-study/'
CSV_NAME = 'contractor-license-study-2026.csv'
PNG_NAME = 'license-numbers-by-state.png'
REPO = 'https://github.com/hah31/elimenti/tree/main/seo/tools/research/licenses'

NAMES = {'CA': 'California', 'FL': 'Florida', 'IL': 'Illinois', 'OR': 'Oregon', 'TX': 'Texas', 'WA': 'Washington'}
COVERS = {'CA': 'All licensed contractors', 'FL': 'Certified and registered contractors', 'IL': 'Licensed roofing contractors',
          'OR': 'Licensed contractors', 'TX': 'Air conditioning and electrical contractors', 'WA': 'Registered contractors'}
ST = S['states']
ALL = S['all']
AD = S['addresses']
TR = S['trades']


def e(s):
    return html.escape(str(s), quote=True)


def n0(x):
    return f'{x:,.0f}'


def p0(x):
    """A percentage as a whole number, for prose and charts."""
    return f'{int(x + 0.5)}'


def p1(x):
    """A percentage to one decimal, for tables and the CSV."""
    return f'{x:.1f}'


def none(st):
    return ST[st]['no_number_estimate_pct']


def one_in(pct):
    return f'1 in {int(100 / pct + 0.5)}'


WORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine'}


def bars(rows, max_value=100):
    """rows: [(label_html, value, value_text)]"""
    return '\n'.join(f'''                        <li><span class="bars__label">{label}</span><span class="bars__track"><span class="bars__bar" style="width: {max(0.5, 100 * value / max_value):.1f}%"></span></span><span class="bars__value">{text}</span></li>'''
                     for label, value, text in rows)


def table(head, rows, stack=False):
    """stack: on phones each row becomes a labeled block instead of scrolling sideways."""
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    lab = (lambda i: f' data-label="{head[i]}"') if stack else (lambda i: '')
    body = '\n'.join('                                <tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td{lab(i)}>{c}</td>' for i, c in enumerate(r[1:], 1)) + '</tr>' for r in rows)
    return f'''<div class="table-wrap">
                            <table class="table{' table--stack' if stack else ''}">
                                <thead><tr>{th}</tr></thead>
                                <tbody>
{body}
                                </tbody>
                            </table>
                        </div>'''


order = sorted(ST, key=lambda s: -none(s))
low, high = order[-1], order[0]
sites = ALL['websites_used']
shows_any = ALL['own_number'] + ALL['other_number']
right = 100 * ALL['own_number'] / shows_any
opened = sum(v['browser_check']['opened'] for v in ST.values())
found = sum(v['browser_check']['number_found'] for v in ST.values())
F = {k: sum(v['frame'][k] for v in ST.values()) for k in ('matched_websites', 'chains_dropped', 'other_line_of_business', 'in_scope', 'sampled')}


def cell(trade, st):
    v = TR[trade]['states'].get(st)
    return v['no_number_estimate_pct'] if v else None


# The comparisons the copy makes. If new data breaks one, the build stops here.
GC, HV, EL, RO, PL, LA = 'General contracting and remodeling', 'Heating and cooling', 'Electrical', 'Roofing', 'Plumbing', 'Landscaping and tree care'
for s in ('CA', 'FL', 'OR', 'WA'):
    assert 30 < cell(GC, 'OR') < 36 and 30 < cell(GC, 'CA') < 36   # "about a third"
    assert cell(RO, s) == min(c for t in TR if (c := cell(t, s)) is not None), f'roofers are not lowest in {s}'
assert low == 'OR' and high == 'WA', (low, high)
assert max(none(s) for s in ('OR', 'CA', 'FL')) < 36 and min(none(s) for s in ('OR', 'CA', 'FL')) > 30   # "all near a third"
for s in ('CA', 'OR', 'WA'):
    a = S['license_age'][s]
    assert a['30 years or more']['no_number_estimate_pct'] > a['Under 5 years']['no_number_estimate_pct'], s

# ---------------------------------------------------------------- tables and charts
state_label = {s: f'{NAMES[s]} <small>{"roofing licenses" if s == "IL" else "A/C and electrical" if s == "TX" else "all trades"}</small>' for s in ST}
state_rows = [(state_label[s], none(s), f'{p0(none(s))}%') for s in order]
state_table = table(['State', 'Licenses covered', 'Websites', 'Show the firm&#x27;s number', 'Show a different number', 'Show none', 'Margin'],
                    [[NAMES[s], COVERS[s], n0(ST[s]['websites_used']), f"{100 * ST[s]['own_number'] / ST[s]['websites_used']:.1f}%",
                      f"{100 * ST[s]['other_number'] / ST[s]['websites_used']:.1f}%", f'{p1(none(s))}%', f"&plusmn;{p1(ST[s]['margin'])}"] for s in order], stack=True)

trades = [t for t in TR if t != 'Other trades'] + ['Other trades']
trade_table = table(['Trade', 'CA', 'FL', 'IL', 'OR', 'TX', 'WA'],
                    [[e(t)] + [(f'{p0(cell(t, s))}%' if cell(t, s) is not None else 'n/a') for s in ('CA', 'FL', 'IL', 'OR', 'TX', 'WA')] for t in trades])

ages = list(S['license_age']['CA'])
age_table = table(['Licensed for', 'CA', 'OR', 'WA'],
                  [[a] + [f"{p0(S['license_age'][s][a]['no_number_estimate_pct'])}%" for s in ('CA', 'OR', 'WA')] for a in ages])

O = AD['outcomes']
addr_rows = [
    ('The domain doesn&#x27;t exist or points nowhere', O['gone']['pct']),
    ('The domain is parked or for sale', O['parked']['pct']),
    ('The homepage says &quot;page not found&quot;', O['missing']['pct']),
    ('Taken down, suspended or under construction', O['down']['pct']),
    ('No answer, a server error or a broken security certificate', O['no answer']['pct'] + O['server error']['pct'] + O['bad certificate']['pct']),
]

plat = S['platforms']
keep = ['WordPress', 'No builder detected', 'Wix', 'Duda', 'Squarespace', 'GoDaddy Website Builder', 'Webflow']
keep.sort(key=lambda k: -plat[k]['n'])
other_plat = 100 - sum(plat[k]['pct'] for k in keep)
plat_rows = [((e(k) if k != 'No builder detected' else 'No builder detected <small>custom code or a less common platform</small>'), plat[k]['pct'], f"{p1(plat[k]['pct'])}%") for k in keep]
plat_rows.append(('Everything else', other_plat, f'{p1(other_plat)}%'))
plat_table = table(['Platform', 'Websites', 'Share'], [[e(k), n0(v['n']), f"{p1(v['pct'])}%"] for k, v in plat.items()])

B = S['basics']
basic_rows = [
    ('No local business data in the code <small>the details search engines read</small>', B['no_local_business_data']['pct']),
    ('No meta description <small>the line under your name in search results</small>', B['no_meta_description']['pct']),
    ('Copyright year of 2024 or older <small>of sites that show a year</small>', B['copyright_2024_or_older_of_shown']['pct']),
    ('A free email address, such as Gmail or Yahoo', B['free_email_address']['pct']),
    ('Phone number that can&#x27;t be tapped to call <small>of sites that show one</small>', B['phone_not_tappable_of_shown']['pct']),
    ('Page title that starts with &quot;Home&quot;', B['title_starts_with_home']['pct']),
]
basic_rows.sort(key=lambda r: -r[1])
basics_chart = bars([(a, v, f'{p0(v)}%') for a, v in basic_rows])

# ---------------------------------------------------------------- state sections
LOOK = {
    'CA': ('CSLB license check', 'https://www.cslb.ca.gov/onlineservices/checklicenseII/checklicense.aspx'),
    'FL': ('DBPR license search', 'https://www.myfloridalicense.com/portalsearches/VerifyLicensee'),
    'IL': ('IDFPR license lookup', 'https://online-dfpr.micropact.com/lookup/licenselookup.aspx'),
    'OR': ('CCB license search', 'https://search.ccb.state.or.us/search/'),
    'TX': ('TDLR license search', 'https://www.tdlr.texas.gov/LicenseSearch/'),
    'WA': ('L&amp;I Verify', 'https://secure.lni.wa.gov/verify/'),
}
LINE = {
    'CA': 'Your Company Name &middot; CA License #0000000',
    'FL': 'Your Company Name &middot; FL License CGC0000000 <small>(your letters may differ)</small>',
    'IL': 'Your Company Name &middot; IL Roofing License 104.000000',
    'OR': 'Your Company Name &middot; CCB #000000',
    'TX': 'Your Company Name &middot; TACLA00000C <small>(electrical: TECL 00000)</small>',
    'WA': 'Your Company Name &middot; WA Registration YOURCO*000AA',
}
SRC = {
    'CA_GUIDE': 'https://www.cslb.ca.gov/Resources/GuidesAndPublications/AdvertisingGuidelines.pdf',
    'CA_LAW': 'https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&amp;sectionNum=7030.5',
    'CA_REG': 'https://www.law.cornell.edu/regulations/california/16-CCR-861',
    'CA_BOND': 'https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&amp;sectionNum=7027.4',
    'CA_STUDY': 'https://www2.cslb.ca.gov/Resources/BoardPackets/2026/FINAL_ANALYTICAL_STUDY_REPORT.pdf',
    'FL_119': 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0400-0499/0489/Sections/0489.119.html',
    'FL_521': 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0400-0499/0489/Sections/0489.521.html',
    'FL_RULE': 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-61G4-12-011',
    'IL_ACT': 'https://ilga.gov/Documents/legislation/ilcs/documents/022503350K5.htm',
    'OR_RULE': 'https://oregon.public.law/rules/oar_812-003-0120',
    'OR_FINE': 'https://oregon.public.law/rules/oar_812-005-0800',
    'TX_AC': 'https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-75-71',
    'TX_EL': 'https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-73-51',
    'TX_PAC': 'https://www.tdlr.texas.gov/enforcement/acrsanctions.htm',
    'TX_PEL': 'https://www.tdlr.texas.gov/enforcement/elecsanctions.htm',
    'WA_RCW': 'https://app.leg.wa.gov/RCW/default.aspx?cite=18.27.100',
    'WA_WAC': 'https://app.leg.wa.gov/WAC/default.aspx?cite=296-200A-400',
    'WA_LNI': 'https://lni.wa.gov/licensing-permits/contractors/register-as-a-contractor/index',
}


def a(key, text):
    return f'<a class="text-link" href="{SRC[key]}">{text}</a>'


def pct(trade, st):
    return f'{p0(cell(trade, st))}%'


def lead(st, who):
    v = ST[st]
    return f'{p0(none(st))}% of the {n0(v["websites_used"])} {who} show no license number, give or take {p1(v["margin"])} points.'


STATE_TEXT = {
    'CA': (f'{lead("CA", "California contractors&#x27; websites we read")} Among roofers it&#x27;s {pct(RO, "CA")}, among plumbers {pct(PL, "CA")} and among heating and cooling firms {pct(HV, "CA")}.',
           f'{a("CA_LAW", "State law")} wants the number in all forms of advertising, and {a("CA_REG", "a board rule")} says that covers any electronic transmission. {a("CA_GUIDE", "The license board&#x27;s guide")} spells it out: &quot;any website or post that solicits business on the Internet.&quot; It gives a penalty of $100 to $1,000 for a first offense.'),
    'FL': (f'{lead("FL", "Florida contractors&#x27; websites we read")} Among roofers it&#x27;s {pct(RO, "FL")}, among heating and cooling firms {pct(HV, "FL")} and among general contractors and remodelers {pct(GC, "FL")}.',
           f'Florida asks for the number in every advertisement &quot;regardless of medium&quot; under {a("FL_119", "section 489.119")}, and {a("FL_RULE", "the board&#x27;s own definition")} of advertising names Internet sites. A first offense brings a notice. A fine or citation can follow if it isn&#x27;t fixed within 30 days, or if it happens again. Electrical contractors have a separate law, {a("FL_521", "section 489.521")}, where the penalty is a citation or a fine of at least $100.'),
    'IL': (f'{lead("IL", "Illinois roofing contractors&#x27; websites we read")} That group includes remodelers and general contractors who hold a roofing license. Among firms listed mainly as roofers, it&#x27;s {pct(RO, "IL")}.',
           f'Illinois licenses roofers statewide but not general contractors, so roofing is the trade we checked. {a("IL_ACT", "The roofing act")} says a roofer can&#x27;t advertise the work without the license number and the name on the license. It doesn&#x27;t mention websites by name. Knowingly leaving them out is a Class A misdemeanor with a $1,000 fine, and each day an ad runs is a separate offense.'),
    'OR': (f'{lead("OR", "Oregon contractors&#x27; websites we read")} Oregon, California and Florida are close, all near a third. Among roofers it&#x27;s {pct(RO, "OR")}, among heating and cooling firms {pct(HV, "OR")} and among landscaping and tree care firms {pct(LA, "OR")}.',
           f'{a("OR_RULE", "Oregon&#x27;s rule")} is the plainest: advertising on the internet, websites included, has to show the license number where people can see it. {a("OR_FINE", "Fines")} can be up to $100 the first time, $200 the second and $400 after that.'),
    'TX': (f'{lead("TX", "Texas air conditioning and electrical contractors&#x27; websites we read")} Among firms listed for heating and cooling it&#x27;s {pct(HV, "TX")}, and among electricians {pct(EL, "TX")}.',
           f'One Texas department licenses both trades. Its rules for {a("TX_AC", "air conditioning")} and {a("TX_EL", "electrical")} contractors ask for the number in all advertising meant to bring in that work. Websites aren&#x27;t named, and they aren&#x27;t on the list of exceptions either. The state&#x27;s penalty tables put a missing number at $500 to $1,000 for {a("TX_PAC", "air conditioning")} and $500 to $2,000 for {a("TX_PEL", "electrical")}.'),
    'WA': (f'{lead("WA", "Washington contractors&#x27; websites we read")} It&#x27;s the highest of the six. Among roofers it&#x27;s {pct(RO, "WA")}, and among general contractors and remodelers {pct(GC, "WA")}.',
           f'{a("WA_RCW", "Washington&#x27;s law")} wants the current registration number in all advertising that shows a contractor&#x27;s name or address, and {a("WA_LNI", "the state&#x27;s registration page")} lists internet ads. {a("WA_WAC", "The penalties")} start at $250 and reach $10,000 for repeat violations. They don&#x27;t apply to an inadvertent error.'),
}
state_sections = '\n'.join(f'''                <h3 id="{NAMES[s].lower()}">{NAMES[s]}</h3>
                <p>{STATE_TEXT[s][0]}</p>
                <p>{STATE_TEXT[s][1]}</p>''' for s in ('CA', 'FL', 'IL', 'OR', 'TX', 'WA'))

line_table = table(['State', 'Look yours up', 'A footer line to copy'],
                   [[NAMES[s], f'<a class="text-link" href="{LOOK[s][1]}">{LOOK[s][0]}</a>', LINE[s]] for s in ('CA', 'FL', 'IL', 'OR', 'TX', 'WA')], stack=True)

# ---------------------------------------------------------------- findings to quote
WHO = 'Elimenti&#x27;s 2026 contractor license number study'
def q_state(st, who, extra=''):
    return f'In {WHO}, about {p0(none(st))}% of the {n0(ST[st]["websites_used"])} websites of {who} showed no license{extra} number.'


quotable = [
    f'{WHO} read {n0(sites)} websites of contractors with active licenses in six states: California, Florida, Illinois (roofing), Oregon, Texas (air conditioning and electrical) and Washington.',
    q_state('WA', 'registered Washington contractors', ' or registration'),
    q_state('IL', 'licensed Illinois roofing contractors'),
    q_state('TX', 'licensed Texas air conditioning and electrical contractors'),
    q_state('FL', 'licensed Florida contractors'),
    q_state('CA', 'licensed California contractors'),
    q_state('OR', 'licensed Oregon contractors'),
    f'Of the {n0(sites)} licensed contractors&#x27; websites in {WHO}, about {p0(ALL["says_licensed_no_number_pct"])}% used the word &quot;licensed&quot; and showed no license number.',
    f'When a site in {WHO} showed a license number, it was the firm&#x27;s own current number {p0(right)}% of the time.',
    f'In {WHO}, about {one_in(AD["dead"]["pct"])} website addresses that open map data lists for licensed contractors led to a dead or parked domain.',
    f'WordPress ran {p0(plat["WordPress"]["pct"])}% of the {n0(sites)} licensed contractors&#x27; websites in {WHO}.',
]
quotable_html = '\n'.join(f'                    <li>{q}</li>' for q in quotable)

OVERTURE = '<a class="text-link" href="https://overturemaps.org/">Overture Maps</a>'
lede = (f'We took the license lists of six states that want the license number in contractors&#x27; ads, matched them to contractors&#x27; websites and read {n0(sites)} of them. '
        f'The share with no license number runs from {p0(none(low))}% in {NAMES[low]} to {p0(none(high))}% in {NAMES[high]}.')

main = f'''<main id="main">
        <section class="page-hero">
            <h1>We checked 10,000 contractor websites for a license number</h1>
            <p class="lede">{lede}</p>
            <p class="legal-date"><strong>By <a href="/about/">Hashim H.</a>, Elimenti.</strong> Published December 24, 2026. Websites read December 24, 2026. Elimenti is a web design studio that works with contractors.</p>
            <div class="actions">
                <a href="{PATH}{CSV_NAME}" class="btn btn--primary">Download the numbers (CSV)</a>
                <a href="{PATH}{PNG_NAME}" class="btn btn--ghost">Download the chart (PNG)</a>
            </div>
        </section>

        <div class="prose">
            <section>
                <h2>Key findings</h2>
                <div class="stats">
                    <div class="stat"><span class="stat__figure">{p0(none(low))}% to {p0(none(high))}%</span><span class="stat__label">of licensed contractors&#x27; websites show no license number, depending on the state. Weighted by each state&#x27;s size, it&#x27;s about {p0(ALL["no_number_estimate_weighted_pct"])}% across the six.</span></div>
                    <div class="stat"><span class="stat__figure">{p0(ALL["says_licensed_no_number_pct"])}%</span><span class="stat__label">use the word &quot;licensed&quot; somewhere and still show no number.</span></div>
                    <div class="stat"><span class="stat__figure">{p0(right)}%</span><span class="stat__label">of the sites that do show a number show the right one: the firm&#x27;s own, and current.</span></div>
                    <div class="stat"><span class="stat__figure">{one_in(AD["dead"]["pct"])}</span><span class="stat__label">website addresses listed for licensed contractors in open map data lead to a dead or parked domain.</span></div>
                </div>
                <p>Every license we matched was active when we checked. So a site with no number doesn&#x27;t mean the firm is unlicensed. It means a customer has to search for the license by name.</p>
                <p>The <a class="text-link" href="https://consumer.ftc.gov/articles/how-avoid-home-improvement-scam">Federal Trade Commission</a> tells homeowners to confirm a contractor&#x27;s license with their state or county before they hire. With the number on the site, that takes a minute.</p>
                <p>No business is named, here or in the files. We publish totals only. If you run a contracting company, you can <a class="text-link" href="#check-yours">check your own site in five minutes</a>.</p>
            </section>

            <section id="by-state">
                <h2>Contractor websites with no license number, by state</h2>
                <figure class="chart">
                    <figcaption>
                        <span class="chart__title">Share of licensed contractors&#x27; websites that show no license number</span>
                        <span class="chart__note">{n0(sites)} websites, up to seven pages each, read December 24, 2026.</span>
                    </figcaption>
                    <ol class="bars">
{bars(state_rows)}
                    </ol>
                    <details>
                        <summary>Show the numbers</summary>
                        {state_table}
                        <p class="table-note">Some rows don&#x27;t add up to 100%, because &quot;Show none&quot; is lowered for numbers our text search missed.</p>
                    </details>
                </figure>
                <p>Some sites show the number only inside a picture, or draw it with a script, where a text search can&#x27;t see it. So we opened {n0(opened)} of the no-number sites in a real browser, homepage and contact page, and read the pictures too. {n0(found)} of them had one. We then lowered each state&#x27;s figure to make up for numbers our text search missed.</p>
            </section>

            <section id="rules">
                <h2>How each state did, and what it asks for</h2>
                <p>Each rule is linked and was read on December 24, 2026. This is website advice, not legal advice. A missing number in our count doesn&#x27;t prove a firm broke a rule.</p>
{state_sections}
                <p>Arizona, Nevada, Massachusetts and Pennsylvania have rules like these too. We list <a class="text-link" href="/construction-company-websites/#license-numbers">what nine states ask for</a> on our page about contractor websites.</p>
            </section>

            <section id="by-trade">
                <h2>Roofers do as well as any trade</h2>
                <p>In California, Florida, Oregon and Washington, roofers have the lowest share of sites with no number. Some of those gaps are small enough to be chance. General contractors and remodelers are the biggest group in those four states, and their share runs from about a third in Oregon and California to {pct(GC, "WA")} in Washington.</p>
                <p>In Illinois and Texas, that row means something narrower. It&#x27;s general contractors and remodelers who also hold a roofing license (Illinois) or an air conditioning or electrical license (Texas).</p>
                <p class="table-note">Share of websites that show no license number. n/a means fewer than 50 websites, or a trade that isn&#x27;t on the license list we used.</p>
                {trade_table}
            </section>

            <section id="license-age">
                <h2>Older firms leave it off more often</h2>
                <p>California, Oregon and Washington publish the date each license was first issued. In all three, firms licensed for 30 years or more leave the number off more often than firms in their first five years.</p>
                {age_table}
            </section>

            <section id="wrong-numbers">
                <h2>When there&#x27;s a number, it&#x27;s nearly always right</h2>
                <p>{n0(shows_any)} sites showed a license number of some kind. On {n0(ALL["own_number"])} of them, it was the firm&#x27;s own current number. The other {n0(ALL["other_number"])} showed one with a digit or letter wrong, one that had expired or been replaced, one registered to another company name, one from another state or trade, or one we couldn&#x27;t match.</p>
                <p>If your company changed its name or structure and got a new license, check that the old number isn&#x27;t still in your footer. Washington had the most old numbers.</p>
            </section>

            <section id="bonded">
                <h2>&quot;Licensed, bonded and insured&quot;</h2>
                <p>In two of the six states, parts of that phrase need care. In California, a contractor can be disciplined for advertising as &quot;bonded&quot; when that means the license bond everyone has to carry, or as &quot;insured&quot; without naming the type of insurance ({a("CA_BOND", "section 7027.4")}). {a("WA_RCW", "Washington")} doesn&#x27;t let a contractor advertise as bonded and insured because of the bond and insurance the state already requires.</p>
                <p>The word &quot;bonded&quot; is on {p0(ST["CA"]["says_bonded_pct"])}% of the California websites we read and {p0(ST["WA"]["says_bonded_pct"])}% of the Washington ones. We counted the word, not violations. Some firms carry other bonds, and some pages use it about something else.</p>
                <p>The license number does that job better. A customer can type it into the state&#x27;s site and see for themselves.</p>
            </section>

            <section id="dead-links">
                <h2>{one_in(AD["dead"]["pct"])} addresses in open map data goes nowhere</h2>
                <p>We got each firm&#x27;s website address from {OVERTURE}, open map data that combines listings from Meta, Microsoft and others. We opened {n0(AD["sampled"])} addresses that we matched to firms with an active license. On {n0(AD["dead"]["n"])}, the domain doesn&#x27;t exist, points nowhere, or is parked or for sale.</p>
                <figure class="chart">
                    <figcaption>
                        <span class="chart__title">Website addresses that didn&#x27;t lead to a working website</span>
                        <span class="chart__note">Share of {n0(AD["sampled"])} addresses. Another {p0(O["wall"]["pct"])}% turned our reader away, so we can&#x27;t say what a customer sees there.</span>
                    </figcaption>
                    <ol class="bars">
{bars([(l, v, f'{p1(v)}%') for l, v in addr_rows], 10)}
                    </ol>
                </figure>
                <p>Some of these firms probably have a new site that this data hasn&#x27;t caught up with. If a listing of yours still shows an old address, a customer who taps it gets an error page or ads. Check the website link on every listing you have, and keep the old domain pointing at the new one.</p>
            </section>

            <section id="website-statistics">
                <h2>Contractor website statistics from the same sites</h2>
                <p>While we were there, we noted what each site runs on and whether its homepage gets the basics right.</p>
                <figure class="chart">
                    <figcaption>
                        <span class="chart__title">What {n0(sites)} contractor websites run on</span>
                        <span class="chart__note">Identified from the homepage&#x27;s code.</span>
                    </figcaption>
                    <ol class="bars">
{bars(plat_rows, 50)}
                    </ol>
                    <details>
                        <summary>Show the numbers</summary>
                        {plat_table}
                    </details>
                </figure>
                <figure class="chart">
                    <figcaption>
                        <span class="chart__title">The basics, and how often they&#x27;re missed</span>
                        <span class="chart__note">Read from the homepages of the same {n0(sites)} websites.</span>
                    </figcaption>
                    <ol class="bars">
{basics_chart}
                    </ol>
                </figure>
            </section>

            <section id="check-yours">
                <h2>Check your own site in five minutes</h2>
                <dl class="glance">
                    <dt>1. Look up your license</dt>
                    <dd>Use your state&#x27;s site in the table below. Copy the number exactly, letters included, and the company name as the license has it.</dd>
                    <dt>2. Open your site on a phone</dt>
                    <dd>Scroll to the bottom of the homepage. The number should be there as text. If it&#x27;s only inside a logo or a photo, it&#x27;s hard to read on a phone and nobody can copy it.</dd>
                    <dt>3. Put it in the footer</dt>
                    <dd>The footer is on every page, so one edit covers the whole site. Link the number to your record on the state&#x27;s site, and customers can check it with one tap.</dd>
                    <dt>4. Say the number, not just &quot;licensed&quot;</dt>
                    <dd>Wherever a page says &quot;licensed and insured,&quot; the number belongs next to it. In California, name the type of insurance too.</dd>
                    <dt>5. Match it everywhere else</dt>
                    <dd>Google Business Profile, Facebook, directories, trucks, cards and estimates: same name, same number, same website address.</dd>
                </dl>
                {line_table}
                <p class="table-note">The zeros and the Washington example stand in for your own number. If you can&#x27;t edit your footer, whoever looks after your site can. It&#x27;s a small job, and it&#x27;s the kind <a class="text-link" href="/site-care/">Site Care</a> handles.</p>
            </section>

            <section id="quote">
                <h2>Findings you can quote</h2>
                <p>Each sentence stands on its own and says where its number comes from.</p>
                <ul>
{quotable_html}
                </ul>
            </section>

            <section id="method">
                <h2>How we did this</h2>
                <dl class="glance">
                    <dt>Who</dt>
                    <dd>Contractors with an active license on their state&#x27;s own public list, downloaded December 23 and 24, 2026: <a class="text-link" href="https://www.cslb.ca.gov/onlineservices/dataportal/">California</a>, <a class="text-link" href="https://www2.myfloridalicense.com/construction-industry/public-records/">Florida</a>, <a class="text-link" href="https://data.illinois.gov/Business-and-Workforce/Professional-Licensing/pzzh-kp68">Illinois</a> (roofing), <a class="text-link" href="https://data.oregon.gov/business/CCB-Active-Licenses/g77e-6bhs">Oregon</a>, <a class="text-link" href="https://www.tdlr.texas.gov/LicenseSearch/licfile.asp">Texas</a> (air conditioning and electrical) and <a class="text-link" href="https://data.wa.gov/Labor/L-I-Contractor-License-Data-General/m8qx-ubtq">Washington</a>.</dd>
                    <dt>Which websites</dt>
                    <dd>We matched those licenses to business listings in {OVERTURE}, an open map dataset (release December 16, 2026). California, Oregon, Washington and Texas electrical licenses were matched by phone number and business name. The Florida, Illinois and Texas air conditioning lists have no usable phone numbers, so those were matched by business name and town or county. That gave {n0(F["matched_websites"])} websites. We set aside {n0(F["chains_dropped"])} that belong to chains or are shared by many listings, and {n0(F["other_line_of_business"])} listed under another line of business. From the {n0(F["in_scope"])} left, we drew {n0(F["sampled"])} at random, including every one in Illinois.</dd>
                    <dt>Reading</dt>
                    <dd>The homepage and up to six more pages: license, contact, about, FAQ and service pages first. Our reader asked for each page the way a phone&#x27;s browser does. We skipped inner pages that a site&#x27;s robots.txt file asks crawlers to leave alone, and we didn&#x27;t try to get past bot checks.</dd>
                    <dt>What counted</dt>
                    <dd>The firm&#x27;s own number in any usual spelling, in the page text, picture descriptions, the page title, a link to the state&#x27;s record or the homepage&#x27;s code. Any other license-style number counted as a different number. &quot;No number&quot; means we found neither.</dd>
                    <dt>The browser check</dt>
                    <dd>Text searches miss numbers inside pictures. We picked {n0(opened)} of the no-number sites at random, opened the homepage and contact page in a browser and ran text recognition on the screenshots. {n0(found)} had a number after all. We lowered each state&#x27;s figure by its own rate, and the trade and license-age figures by the same rates. A separate check of 42 more no-number sites, done from scratch, found a number on 3, which is in line.</dd>
                    <dt>Left out</dt>
                    <dd>{n0(AD["read"])} of the {n0(AD["sampled"])} websites opened and could be read. The rest were dead, nearly empty without scripts, or turned our reader away. We kept a site only if it showed the firm&#x27;s phone number, or its town or ZIP code together with its name, on the site or in the web address. That left out {n0(AD["not_confirmed_as_the_firms"])} we couldn&#x27;t be sure about. That leaves {n0(sites)}.</dd>
                    <dt>Margins</dt>
                    <dd>Sampling error for each state is in the table, at 95% confidence. Trades and license ages have fewer sites, so a gap of a few points between them can be chance.</dd>
                    <dt>Limits</dt>
                    <dd>Firms with no website, or none in the map data, aren&#x27;t here. A few addresses belong to someone else, so a few results are wrong. Sites change, so a number missing today may be there tomorrow. Of the sites we read, {p0(ALL["no_number_estimate_pct"])}% show no number. That falls to {p0(ALL["no_number_estimate_weighted_pct"])}% when each state counts by how many contractors&#x27; websites it has.</dd>
                    <dt>Reproduce it</dt>
                    <dd>The <a class="text-link" href="{REPO}">scripts</a> and the totals are public. The list of businesses is private, and some borderline numbers were checked by hand, so a rerun won&#x27;t match exactly.</dd>
                </dl>
            </section>

            <section id="earlier-counts">
                <h2>Earlier counts</h2>
                <p>California&#x27;s license board did its own check this year. Of 5,140 contractors it found advertising on Craigslist, {a("CA_STUDY", "80% gave no valid license number")}. Many of them may not hold a license at all, which is why we started from the license lists instead.</p>
                <p>Web companies have counted too, with smaller samples and different rules:</p>
                <ul>
                    <li><a class="text-link" href="https://www.advai.cloud/contractor-website-statistics">Advai</a> read 2,077 homepages across the country and found a number on 25%.</li>
                    <li><a class="text-link" href="https://osprey.solutions/blog/contractor-license-number-website-2026">Osprey</a> opened 869 websites that Google shows in 14 cities and found no number on 30.6%.</li>
                    <li><a class="text-link" href="https://eightysix.digital/blog/us-trades-website-benchmark-2026/">EightySix Digital</a> tested 564 websites and found one on 27% of independent firms in licensed trades.</li>
                    <li><a class="text-link" href="https://codurasolutions.com/blog/license-number-on-contractor-website">Codura Solutions</a> read 341 plumbing, heating and roofing homepages and found one on 191.</li>
                    <li><a class="text-link" href="https://www.lobusindustries.com/blog/electrician-website-study-2026">Lobus Industries</a> found one on 21% of 174 electricians&#x27; homepages.</li>
                    <li><a class="text-link" href="https://robertsmithseo.com/license-match-study/">Robert Smith SEO</a> compared 150 contractors with state registries and found 10 showing another company&#x27;s number.</li>
                </ul>
                <p>Two things may help explain why more sites pass here than in most of those. Every firm here holds a license, and we read up to seven pages, more than the homepage counts did.</p>
            </section>

            <section id="press">
                <h2>Press and reuse</h2>
                <p>Anyone can cite, quote or republish these findings and the chart, as long as they credit Elimenti and link to this page. They&#x27;re published under the <a class="text-link" href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0</a> license. Suggested credit: &quot;Elimenti, contractor license number study, 2026.&quot;</p>
                <p>Writing about one state or one trade? Email <a class="text-link" href="mailto:hello@elimenti.com">hello@elimenti.com</a> and we&#x27;ll pull the numbers for it, with the method.</p>
            </section>

            <section id="your-site">
                <h2>Want to know how your site did?</h2>
                <p>If you hold a license in one of these states, <a class="text-link" href="/contact/">ask us</a> and we&#x27;ll tell you, privately, whether your site was in the sample and what we found. No pitch attached unless you want one.</p>
                <p>We also looked at <a class="text-link" href="/research/contractor-website-study/">how old the newest job is on 38,918 contractors&#x27; websites</a>. If you&#x27;re planning a new site, or finishing the one you have, start with <a class="text-link" href="/construction-company-websites/">construction company and contractor website design</a> or <a class="text-link" href="/guides/construction-company-website-examples/">25 contractor websites worth learning from</a>. If you build homes, start with <a class="text-link" href="/research/custom-home-builder-website-study/">what 4,880 custom home builders' websites say</a>.</p>
            </section>
        </div>
    </main>'''

if __name__ == '__main__':
    os.makedirs(DIR, exist_ok=True)
    open(os.path.join(DIR, 'index.html'), 'w').write(main + '\n')
    rows = [['measure', 'group', 'state', 'value', 'unit', 'websites', 'note']]
    for s in ('CA', 'FL', 'IL', 'OR', 'TX', 'WA'):
        v, n = ST[s], ST[s]['websites_used']
        rows += [['no_license_number_estimate', COVERS[s], s, none(s), 'percent', n, f'after the browser check; plus or minus {p1(v["margin"])} points'],
                 ['no_license_number_in_text', COVERS[s], s, v['no_number_in_text_pct'], 'percent', n, 'before the browser check'],
                 ['shows_own_number', COVERS[s], s, v['own_number'], 'websites', n, ''],
                 ['shows_different_number', COVERS[s], s, v['other_number'], 'websites', n, 'typo, expired, another state or trade, or not matched'],
                 ['browser_check_opened', COVERS[s], s, v['browser_check']['opened'], 'websites', '', 'random no-number sites opened in a browser'],
                 ['browser_check_number_found', COVERS[s], s, v['browser_check']['number_found'], 'websites', '', ''],
                 ['says_licensed_without_number', COVERS[s], s, v['says_licensed_no_number_pct'], 'percent', n, 'after the browser check'],
                 ['uses_the_word_bonded', COVERS[s], s, v['says_bonded_pct'], 'percent', n, 'counts the word, not violations'],
                 ['listed_address_dead', COVERS[s], s, AD['dead_by_state'][s], 'percent', v['frame']['sampled'], 'domain gone, parked or for sale']]
    for t in TR:
        for s, v in TR[t]['states'].items():
            rows.append(['no_license_number_estimate_by_trade', t, s, v['no_number_estimate_pct'], 'percent', v['websites'], 'cells with 50 or more websites'])
    for s, d in S['license_age'].items():
        for g, v in d.items():
            rows.append(['no_license_number_estimate_by_license_age', g, s, v['no_number_estimate_pct'], 'percent', v['websites'], 'years since the license was first issued'])
    for k, v in plat.items():
        rows.append(['platform', k, 'all six', v['pct'], 'percent', sites, ''])
    shown = {'phone_not_tappable_of_shown': B['phone_on_homepage']['n'], 'copyright_2024_or_older_of_shown': B['copyright_year_shown']['n']}
    for k, v in B.items():
        rows.append(['homepage_basics', k, 'all six', v['pct'], 'percent', shown.get(k, sites), 'of the sites that show one' if k in shown else ''])
    for k, v in O.items():
        rows.append(['listed_address_outcome', k, 'all six', v['pct'], 'percent', AD['sampled'], ''])
    rows = [[p1(c) if i == 3 and row[4] == 'percent' else c for i, c in enumerate(row)] for row in rows]
    with open(os.path.join(DIR, CSV_NAME), 'w', newline='') as f:
        csv.writer(f).writerows(rows)
    print('study page written:', len(html.unescape(__import__('re').sub(r'<[^>]+>', ' ', main)).split()), 'words;', len(rows) - 1, 'csv rows')
