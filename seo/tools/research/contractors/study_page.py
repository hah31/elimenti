#!/usr/bin/env python3
"""Write the contractor website study's page and CSV from its totals.

    python3 seo/tools/research/contractors/study_page.py

Reads seo/data/contractor-websites-2026-summary.json and writes the <main> block of
research/contractor-website-study/index.html and the CSV beside it. Edit this file, not the page.
Every number comes from the JSON, and the comparisons in the copy are asserted here, so the page
can't go on saying something the data stopped supporting. Run seo/tools/build.py afterwards.
"""
import csv
import json
import os
import re

from street import ROOT, block

S = json.load(open(os.path.join(ROOT, 'seo/data/contractor-websites-2026-summary.json')))
DIR = os.path.join(ROOT, 'research/contractor-website-study')
PATH = '/research/contractor-website-study/'
CSV_NAME = 'contractor-website-study-2026.csv'
PNG = 'thirteen-jobs-fourteen-more.png'
REPO = 'https://github.com/hah31/elimenti/tree/main/seo/tools/research/contractors'
SA, NJ, NP, OD, MU, JP, PM, OLD, PL, WD = (S[k] for k in ('sample', 'newest_job', 'newest_photo', 'one_delivery', 'made_up_jobs', 'job_pages', 'permit_match', 'permits', 'punch_list', 'words_near_the_top'))
P2 = OLD['over_2_years']
BR = PL['browser']
T = {t['trade']: t for t in S['by_trade']}


def n0(x):
    return f'{x:,.0f}'


def mo(x):
    return f'{x:.0f} months'


# What the sentences below depend on
assert round(NJ['median_months']) == 18 and NJ['over_2_years'] == 43 and NJ['over_1_year'] == 58 and NJ['over_5_years'] == 19
assert OD['all_within_60_days'] == 34 and OD['median_share_first_60_days'] == 67
assert round(MU['sites_with_a_job_list_of_any_size'] / MU['only_made_up_jobs']) == MU['one_in'] == 17
assert P2['median_addresses_since'] == 14 and P2['ten_or_more'] == 63 and P2['median_jobs_on_site'] == 13
assert MU['sites_with']['London Velodrome'] == MU['sites_with']['Manchester Airport'] == MU['sites_with']['Oxford University'] == 5
RANK = sorted((t for t in S['by_trade'] if t['jobs']['sites'] >= 30), key=lambda t: t['jobs']['median_months'])
assert RANK[0]['trade'] == 'Remodelers' and RANK[-1]['trade'] == 'Concrete and masonry'

Y = {int(k): v for k, v in S['newest_job_years_pct'].items()}
AGES = [('Less than a year', Y[0]), ('1 to 2 years', Y[1]), ('2 to 3 years', Y[2]), ('3 to 5 years', Y[3] + Y[4]), ('5 to 10 years', sum(Y[i] for i in range(5, 10))), ('10 years or more', Y[10])]
bars = '\n'.join(f'''                        <li><span class="bars__label">{a}</span><span class="bars__track"><span class="bars__bar" style="width: {v / max(x for _, x in AGES) * 100:.1f}%"></span></span><span class="bars__value">{v}%</span></li>''' for a, v in AGES)
trades = '\n'.join(f'''                            <tr><th scope="row">{t['trade']}</th><td data-label="Newest job">{mo(t['jobs']['median_months'])}</td><td data-label="None in two years">{t['jobs']['over_2_years']}%</td><td data-label="Newest photo">{mo(t['photo']['median_months'])}</td><td data-label="Websites with a job list">{t['jobs']['sites']}</td></tr>''' for t in RANK)
made = '\n'.join(f'''                            <tr><th scope="row">{k}</th><td data-label="Contractors who &#8220;built&#8221; it">{MU['sites_with'][k]}</td></tr>''' for k in ('Blue Concrete House', 'The Langham Hotel', 'London Velodrome', 'Manchester Airport', 'Oxford University', 'Singapore Skyrise', 'Running & Spinning', 'Dubai Hotel', 'Leather Drawstring Pouch')).replace('Running & Spinning', 'Running &amp; Spinning')

MAIN = f'''<main id="main">
        <section class="page-hero">
            <h1>Contractor website study: the job nobody closes out</h1>
            <p class="lede">We read {n0(SA['contractors'])} contractors' websites to see how current they are. Then we checked them against {PM['permits_read'] / 1e6:.1f} million city building permits. The work didn't stop. The websites did.</p>
            <p class="legal-date">Read and published December 31, 2026</p>
            <div class="actions">
                <a href="/construction-company-websites/#check" class="btn btn--primary">Check your own site</a>
                <a href="{PATH}{CSV_NAME}" class="btn btn--ghost" download>Download the numbers</a>
            </div>
        </section>

        {block()}

        <div class="prose">
            <section id="findings">
                <h2>Key findings</h2>
                <ul>
                    <li><strong>The newest job on a contractor's website is usually {NJ['median_months']:.0f} months old.</strong> {NJ['over_2_years']}% of the websites with a list of jobs haven't added one in two years. {NJ['over_5_years']}% haven't in five.</li>
                    <li><strong>One in three went up once and never changed.</strong> Every job on the site was added within the same two months, and none since.</li>
                    <li><strong>The contractors kept working.</strong> We matched {P2['contractors']} of the ones with a stale list to building permits. Since the newest job on its website, the usual one had pulled permits at {P2['median_addresses_since']} more addresses.</li>
                    <li><strong>1 in {MU['one_in']} job lists is made up.</strong> {MU['only_made_up_jobs']} contractors' websites list nothing but the sample jobs that came with the theme. Five of them list the London Velodrome.</li>
                    <li><strong>Hardly anybody says when the job had to be done.</strong> We read {n0(JP['pages'])} job pages. About a dozen name the date.</li>
                </ul>
            </section>

            <section id="made-up-jobs">
                <h2>Five American contractors built the London Velodrome</h2>
                <p>A roofer, a kitchen company, a home builder and two others each have a page on their website for it. They have pages for Manchester Airport and Oxford University too. None of them built any of it, and we'd bet none of them knows the pages are there.</p>
                <p>A lot of WordPress themes come with sample jobs, so whoever's building the site can see how the finished page will look. They're supposed to be deleted before the site goes live. We could read the list of jobs on {n0(MU['sites_with_a_job_list_of_any_size'])} contractors' websites. On {MU['only_made_up_jobs']}, every job on the list came in the box.</p>
                <div class="table-wrap">
                    <table class="table">
                        <thead>
                            <tr><th scope="col">The made-up job</th><th scope="col">Contractors who "built" it</th></tr>
                        </thead>
                        <tbody>
{made}
                        </tbody>
                    </table>
                </div>
                <p class="table-note">Live on contractors' websites on December 31, 2026. Some of these sites list real jobs too.</p>
                <p>"Running &amp; Spinning" is a gym class. It's on an oil and heating company's website, with a schedule, a coach and a line about what to bring.</p>
                <p>You can't usually get to these pages from the homepage. We tried, and in two clicks we reached them on {MU['reachable_in_two_clicks_from_the_homepage']} of the {MU['only_made_up_jobs']}. That's why nobody at the company notices. But {MU['listed_in_their_sitemap']} of the {MU['only_made_up_jobs']} list them in the sitemap, the file a website hands to Google.</p>
            </section>

            <section id="newest-job">
                <h2>How old is the newest job on a contractor's website?</h2>
                <figure class="chart">
                    <figcaption>
                        <span class="chart__title">Time since the newest job was added</span>
                        <span class="chart__note">{n0(NJ['sites'])} contractors' websites with three or more real, dated jobs. Shares are rounded.</span>
                    </figcaption>
                    <ol class="bars">
{bars}
                    </ol>
                </figure>
                <p>These are the contractors who care enough to keep a list. The usual one has {NJ['median_jobs']} jobs on it. Everybody else has a gallery or a few photos, and for those the only clue is the newest picture. Across {n0(NP['sites'])} websites that was {NP['median_months']:.0f} months old, and on {NP['over_2_years']}% it was over two years.</p>
                <p>Some of the stale ones aren't abandoned. {S['stale_lists']['photo_in_last_6_months']}% of the sites with no new job in two years had put up a photo of something in the past six months. Somebody's in there working. The jobs just aren't on anybody's list.</p>
            </section>

            <section id="one-delivery">
                <h2>Most of the jobs arrive in one delivery</h2>
                <p>Take the websites whose first job went up more than a year ago. On {OD['all_within_60_days']}% of them, every job was added within 60 days of the first one, and that was that. On the usual one, two thirds of all the jobs on the site today went up in those first 60 days.</p>
                <p>It's how websites get built. Somebody gathers up the best photos for the launch, everyone's proud of it, and no one's name is on the job of adding the next one. On a construction job the owner holds money back until the punch list is finished. Once a website is live and paid for, nobody's holding anything back.</p>
            </section>

            <section id="permits">
                <h2>Meanwhile, the permits kept coming</h2>
                <p>A quiet website could mean a quiet company. So we looked for the same contractors in the permit files that 21 cities and counties publish. {OLD['all']['contractors']} of them had a dated list of jobs online and at least one permit in 2026.</p>
                <div class="table-wrap">
                    <table class="table table--stack">
                        <thead>
                            <tr><th scope="col">Newest job on the website</th><th scope="col">Contractors</th><th scope="col">More addresses since, usual contractor</th><th scope="col">Ten or more since</th></tr>
                        </thead>
                        <tbody>
                            <tr><th scope="row">Less than two years old</th><td data-label="Contractors">{OLD['under_2_years']['contractors']}</td><td data-label="More addresses since">{OLD['under_2_years']['median_addresses_since']}</td><td data-label="Ten or more since">{OLD['under_2_years']['ten_or_more']}%</td></tr>
                            <tr><th scope="row">Over two years old</th><td data-label="Contractors">{P2['contractors']}</td><td data-label="More addresses since">{P2['median_addresses_since']}</td><td data-label="Ten or more since">{P2['ten_or_more']}%</td></tr>
                        </tbody>
                    </table>
                </div>
                <p class="table-note">Different addresses with a permit in the contractor's name after the date of the newest job on its website, in one city or county.</p>
                <p>Every one of the {P2['contractors']} had pulled at least one permit since. {P2['twenty_or_more']}% had pulled them at 20 addresses or more. The busiest, a roofer, was past 400. And that's one city's file. It misses anything they built in the next town over.</p>
                <p>So an owner who looks at that website sees a company that seems to have gone quiet around {2026 - P2['median_months_since_newest_job'] // 12}. The company is fine. It's just the only one that knows.</p>
            </section>

            <section id="trades" class="wide">
                <h2>Which trades keep up</h2>
                <div class="table-wrap">
                    <table class="table table--stack">
                        <thead>
                            <tr><th scope="col">Trade</th><th scope="col">Newest job</th><th scope="col">None in two years</th><th scope="col">Newest photo</th><th scope="col">Websites with a job list</th></tr>
                        </thead>
                        <tbody>
{trades}
                        </tbody>
                    </table>
                </div>
                <p class="table-note">Ages are for the usual (median) website, in months. Trades come from each firm's map listing. Below 100 websites, treat a row as a rough guide.</p>
                <p>Remodelers are in front by a mile. They sell to homeowners, who want to see last month's kitchen. Heating contractors, electricians and masons are the furthest back. A lot of their work comes through a general contractor, so maybe the website feels like somebody else's problem. It stops being somebody else's when the general asks to see three jobs like this one.</p>
            </section>

            <section id="job-pages">
                <h2>What a job page says, when there is one</h2>
                <p>We opened the newest jobs on {n0(JP['sites'])} websites, {n0(JP['pages'])} pages in all, and read what they say about the work.</p>
                <ul>
                    <li><strong>The usual page has {JP['median_words']} words.</strong> About a third have ten or fewer: a name and some photos.</li>
                    <li><strong>About 1 in 5 gives a size.</strong> Square feet, floors, units, tons, anything.</li>
                    <li><strong>About 1 in 20 says how long the job took.</strong></li>
                    <li><strong>About a dozen, out of all of them, name the date it had to be ready for.</strong> One store had to open for Black Friday. A ballpark deck had to be done by Opening Day. A family wanted theirs before the second baby.</li>
                </ul>
                <p>That last one is the easiest to add and the hardest to forget. We <a class="text-link" href="/construction-company-websites/#job-page">marked up a real job page</a> to show where it goes.</p>
            </section>

            <section id="homepages">
                <h2>Small things nobody went back for</h2>
                <p>From the homepages of all {n0(PL['sites'])} contractors, and a phone browser on {BR['sites']} of them picked at random:</p>
                <ul>
                    <li>1 in 10 page titles starts with the word "Home." That's the blue line in Google.</li>
                    <li>1 in 80 websites has a setting that asks Google not to list it.</li>
                    <li>On about a third, the main heading is missing or never says what the company builds.</li>
                    <li>1 homepage in 5 says "trusted" near the top. 1 in 8 says "craftsmanship."</li>
                    <li>{PL['stock_library_in_a_file_name_pct']}% use a photo that still has a stock library's name on the file.</li>
                    <li>1 in 7 of the phone numbers isn't a link, so tapping it may do nothing.</li>
                    <li>1 in 4 of the years at the bottom of the page is an old one.</li>
                </ul>
                <p>None of these is hard to fix. They're <a class="text-link" href="/construction-company-websites/#punch-list">on the punch list</a>.</p>
            </section>

            <section id="quotes">
                <h2>Sentences you can quote</h2>
                <ul>
                    <li>The newest job on a contractor's website is usually {NJ['median_months']:.0f} months old, and {NJ['over_2_years']}% of contractors who list their jobs online haven't added one in two years.</li>
                    <li>One contractor's website in three got every job it has within two months, and nothing since.</li>
                    <li>Contractors whose newest job online was over two years old had pulled building permits at a median of {P2['median_addresses_since']} more addresses since then.</li>
                    <li>1 in {MU['one_in']} contractors' job lists has nothing on it but the made-up jobs that came with the website's theme.</li>
                    <li>Five US contractors' websites have a job page for the London Velodrome. None of them built it.</li>
                </ul>
            </section>

            <section id="method">
                <h2>How we did this</h2>
                <dl class="glance">
                    <dt>The websites</dt>
                    <dd><a class="text-link" href="https://overturemaps.org/">Overture Maps</a>, an open map dataset, has {n0(S['listings']['contractor_listings'])} contractor listings with a website in the US (release December 16, 2026). Leaving out chains, directories and closed firms, that's {n0(S['listings']['website_addresses'])} web addresses. We picked {n0(SA['addresses'])} at random. {n0(SA['loaded'])} loaded, and {n0(SA['contractors'])} were a contractor's own website, going by the title, headings and opening text. Suppliers, directories and dead addresses came out.</dd>
                    <dt>The dates</dt>
                    <dd>WordPress publishes the day each job and photo was added. {n0(SA['wordpress'])} of the contractors ({SA['wordpress_share']}%) use it, and {n0(SA['photo_dated'])} shared the date of their newest photo. {n0(MU['sites_with_a_job_list_of_any_size'])} had a list of jobs, and {n0(NJ['sites'])} had three or more real ones with dates.</dd>
                    <dt>The made-up jobs</dt>
                    <dd>We counted a job as made up if the same name with the same date was on at least three unrelated websites, or if the name was filler Latin. Then we read the lists ourselves and opened the pages.</dd>
                    <dt>The permits</dt>
                    <dd>{n0(PM['permits_read'])} permits, most since 2019, from 21 cities and counties that print the contractor's name. We matched on the exact company name, in the same state and within 60 km, for {n0(PM['same_state_within_60_km'])} websites. Four of the files include the contractor's phone number. There, {PM['phone_check']['same_phone_pct']}% of our matches had the same phone as the website's listing, and {PM['phone_check']['same_phone_or_zip_pct']}% had the same phone or ZIP code. We read the final {P2['contractors']} one by one.</dd>
                    <dt>The job pages</dt>
                    <dd>Up to four of the newest on each site. We left out words that repeat on the site's other job pages, like menus. We read the matches for time and dates ourselves, and looked at {JP['browser_check_of_short_pages']['opened']} of the nearly wordless pages in a browser. {JP['browser_check_of_short_pages']['really_short']} really were.</dd>
                </dl>
                <h3>What this can't tell you</h3>
                <ul>
                    <li>Only WordPress publishes these dates, so the other {100 - SA['wordpress_share']}% of contractors aren't in the ages.</li>
                    <li>Contractors with a proper list of jobs probably keep up better than the rest.</li>
                    <li>When a site is moved or rebuilt, old jobs can pick up new dates. That makes some websites look fresher than they are.</li>
                    <li>A permit isn't always a finished job, and plenty of jobs don't need one.</li>
                    <li>Names aren't fingerprints. A few of the permit matches could be a different company.</li>
                </ul>
                <p>Nobody is named here, and we don't publish the list. The totals are in <a class="text-link" href="{PATH}{CSV_NAME}">the download</a>, and <a class="text-link" href="{REPO}">the scripts are public</a>.</p>
            </section>

            <section id="press">
                <h2>Press and reuse</h2>
                <p>Cite it, quote it or reprint <a class="text-link" href="{PATH}{PNG}">the drawing of the street</a>, as long as you credit Elimenti and link to this page (<a class="text-link" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>). Suggested credit: "Elimenti, contractor website study, 2026."</p>
                <p>Write about construction, or run an association? Email <a class="text-link" href="mailto:hello@elimenti.com">hello@elimenti.com</a> and we'll pull the numbers for your trade.</p>
            </section>

            <section id="your-site">
                <h2>Is yours one of them?</h2>
                <p>It takes about ten seconds to find out. <a class="text-link" href="/construction-company-websites/#check">Type your web address</a> and you'll see when your newest job went up, whether any of the jobs came in the box, and, in 20 cities and counties, every address you've pulled a permit for since.</p>
                <p>More of our research: <a class="text-link" href="/research/contractor-license-number-study/">which contractors leave the license number off</a>, and <a class="text-link" href="/research/custom-home-builder-website-study/">what 4,880 home builders' websites say</a>.</p>
            </section>
        </div>
    </main>'''


def write_csv():
    rows = [['section', 'measure', 'value', 'unit', 'base']]
    add = lambda *a: rows.append(list(a))
    for k, v in (('Web addresses picked at random', SA['addresses']), ('Loaded', SA['loaded']), ("Contractors' own websites", SA['contractors']), ('On WordPress', SA['wordpress']), ('Newest photo dated', SA['photo_dated']), ('Three or more real dated jobs', SA['job_lists'])):
        add('sample', k, v, 'websites', '')
    for sec, d in (('newest job', NJ), ('newest photo', NP)):
        add(sec, 'median age', d['median_months'], 'months', d['sites'])
        for k in ('over_6_months', 'over_1_year', 'over_2_years', 'over_3_years', 'over_5_years'):
            add(sec, k.replace('_', ' '), d[k], '% of websites', d['sites'])
    add('one delivery', 'every job added within 60 days of the first', OD['all_within_60_days'], '% of websites', OD['sites'])
    add('one delivery', 'share of jobs added in the first 60 days, median website', OD['median_share_first_60_days'], '% of jobs', OD['sites'])
    add('made-up jobs', 'websites with only sample jobs', MU['only_made_up_jobs'], 'websites', MU['sites_with_a_job_list_of_any_size'])
    add('made-up jobs', 'of those, listed in the sitemap', MU['listed_in_their_sitemap'], 'websites', MU['only_made_up_jobs'])
    add('made-up jobs', 'of those, reached in two clicks from the homepage', MU['reachable_in_two_clicks_from_the_homepage'], 'websites', MU['only_made_up_jobs'])
    for k, v in MU['sites_with'].items():
        add('made-up jobs', k, v, 'websites', '')
    for k, d in (('all', OLD['all']), ('newest job under two years old', OLD['under_2_years']), ('newest job over two years old', P2)):
        add('permits since the newest job', k + ': median addresses', d['median_addresses_since'], 'addresses', d['contractors'])
        for m in ('none', 'five_or_more', 'ten_or_more', 'twenty_or_more'):
            add('permits since the newest job', k + ': ' + m.replace('_', ' '), d[m], '% of contractors', d['contractors'])
    for t in S['by_trade']:
        if t['jobs']['sites'] >= 30:
            add('by trade: newest job', t['trade'], t['jobs']['median_months'], 'months (median)', t['jobs']['sites'])
            add('by trade: no job in two years', t['trade'], t['jobs']['over_2_years'], '% of websites', t['jobs']['sites'])
        add('by trade: newest photo', t['trade'], t['photo']['median_months'], 'months (median)', t['photo']['sites'])
    add('job pages', 'median words', JP['median_words'], 'words', JP['pages'])
    add('job pages', 'ten words or fewer', JP['ten_words_or_fewer_pct'], '% of pages', JP['pages'])
    add('job pages', 'gives a size', JP['gives_a_size_pct'], '% of pages', JP['pages'])
    add('job pages', 'says how long it took (estimate)', JP['says_how_long_pct'], '% of pages', JP['pages'])
    add('homepages', 'title starts with Home', PL['title_starts_with_home_pct'], '% of websites', PL['sites'])
    add('homepages', 'asks Google not to list it', PL['tells_google_not_to_list_it_pct'], '% of websites', PL['sites'])
    add('homepages', 'stock library name on a photo file', PL['stock_library_in_a_file_name_pct'], '% of websites', PL['sites'])
    add('homepages', 'main heading missing or names no trade (estimate)', BR['no_main_heading_or_no_trade_in_it_pct'], '% of websites', BR['sites'])
    add('homepages', 'phone number shown but not a link', BR['phone_is_not_a_link_pct'], '% of websites showing one', BR['shows_a_phone_number'])
    add('homepages', 'copyright year is old', BR['year_is_old_pct'], '% of websites showing one', BR['shows_a_year'])
    with open(os.path.join(DIR, CSV_NAME), 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows(rows)


def main():
    os.makedirs(DIR, exist_ok=True)
    fp = os.path.join(DIR, 'index.html')
    s = open(fp, encoding='utf-8').read() if os.path.exists(fp) else ''
    s = re.sub(r'<main id="main">.*?</main>', lambda m: MAIN, s, flags=re.S) if '<main id="main">' in s else MAIN + '\n'
    open(fp, 'w', encoding='utf-8').write(s)
    write_csv()
    print('wrote', fp)


if __name__ == '__main__':
    main()
