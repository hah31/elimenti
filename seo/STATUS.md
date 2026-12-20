# elimenti.com SEO status

The one live file for SEO work. Every SEO round and the weekly scorecard **rewrite** it; nobody appends to it. History lives in git and `seo/archive/`. Every number carries the date it was read: recheck anything older than 7 days before acting on it.

**Last rewritten:** December 20, 2026, at the end of the Hinsdale and Oak Brook round (PR #75).

## Scoreboard

Search Console for `sc-domain:elimenti.com`, read December 20, 2026 (its data runs about two days behind).

| | Last 7 days | Last 28 days | Last 3 months |
|---|---|---|---|
| Clicks | 1 | 9 | 9 |
| Impressions | 1,360 | 3,280 | 3,740 |
| Average position | 42.9 | 42.8 | 43.8 |

- **Sites linking in:** 3 in Google's Links report (aamineez.art, hashim-hassan.com, realconstructionusa.com), unchanged. The plan's goal is 15 by March 15, 2027.
- **Clutch reviews:** 0 ("not yet reviewed" on the live profile, December 20).
- **Bing sitemap:** **Success**, 85 URLs, submitted and crawled December 20 (it had shown Error since November 9). Copilot citations: still 14 over 3 months.
- **Inquiries from search:** counted in the CRM's Source column, never here, because this repo is public.

**Pages that matter** (last 28 days, December 20):

| Page | Impressions | Clicks | Position |
|---|---|---|---|
| `/guides/construction-company-website-examples/` | 1,225 | 1 | 41.9 |
| `/oak-brook-web-design/`, `/hinsdale-web-design/` | 515, 269 | 0 | 58.2, 57.8 |
| `/hilton-head-web-design/` | 171 | 0 | 50.6 |
| `/wordpress-websites/` | 97 | 0 | 36.6 |
| `/guides/car-club-website-builders/` | 89 | 3 | 15.8 |
| `/guides/car-club-website-examples/` | 80 | 3 | 11.5 |
| `/work/burdi-clothing/` | 79 | 0 | 10.7 |
| `/guides/website-cost-western-suburbs/` | 58 | 0 | 25.4 |
| `/landscape-design-websites/` | 54 | 0 | 56.4 |
| `/guides/squarespace-vs-custom-website/` | 52 | 0 | 38.8 |
| `/` | 45 | 0 | 23.5 |
| `/work/abn-construction-group/`, `/car-club-websites/` | 31, 30 | 1, 1 | 13.4, 20.3 |

**Searches closest to page 1** (last 7 days): "best contractor websites" 42 impressions at 21.2, "car club website design" 17 at 25.6, "web design hinsdale" 35 at 28.8, "website for contractors" 31 at 32.7, "construction websites" 51 at 35.0.

## Hinsdale, Oak Brook and Western Springs (December 20)

- **The town pages' averages are dragged down by other towns.** Over 3 months, the Oak Brook page's biggest searches are "web design barrington" (108 at 68.7), "web design oak brook" (89 at 39.0), "web design hinsdale" (42), then Brookfield, Elgin, Northbrook and Oak Lawn. The Hinsdale page's are "website design lasalle il" (85 at 67.8), "web design barrington" (79 at 83.7) and "web design hinsdale" (57 at 35.1). On their own towns they do far better: "web design hinsdale il" 18.1, "oak brook web design" 18.0, "web design oak brook il" 22.0. This answers the old backlog question about Barrington and LaSalle: Google is testing these two pages, and there's nothing to fix.
- **Live Google** (built-in browser, December 20): elimenti.com is **#7** for "web design hinsdale il", **#7** for "web design oak brook il" and **#1** for "web design western springs il". The rest of page 1 is town-page networks (Weblinx, Visual Website, Tip the Scales, WebConsultant247, Vision Friendly), Yelp, an exact-match domain (hinsdalewebdesign.com), AdverGroup and a Facebook group. The map pack is Rankify, Light Vision Group and Chris Depa (Hinsdale), and AdverGroup, SEOLEVELUP and Cook County Web Design Experts (Oak Brook). AI Overviews for these searches are written from the map pack: elimenti.com is cited as a source but not named as a business.
- **Brand search:** "elimenti web design hinsdale" shows no Business Profile panel, and Google still mixes in Elementi Design results. Its AI Overview called the studio "Eliminati Web Design (officially styled Elimenti)". Hence the site name change below.
- **Volumes:** every Hinsdale, Oak Brook and Western Springs phrasing is below seodata's threshold, and the Western Springs page had 1 impression in 3 months. Western Springs already ranks #1, so this round didn't build it up further. That's a change from Hashim's December 19 plan, and the ranking plus the missing searches are the data behind it.
- **What would move these towns now is off the page:** the Business Profile (the map pack and the AI Overview read from it), local links and reviews. Those are Hashim's.

## Price sweep (December 20)

- **Live site, llms.txt, schema, OG cards:** no Elimenti price. `check.py` passes, and it now checks for the old prices by hash so this public repo doesn't spell them out. The hash only hides them from a casual read; anyone can reverse it.
- **This repo:** every old Elimenti price and "pro bono" was removed from `PLAN.md`, `SEO-AUDIT.md`, `seo/archive/`, `ai-prompts.md` and `CLAUDE.md`. Git history still holds them.
- **Listings:** Clutch shows "Undisclosed" for project size and hourly rate; Yelp shows no price. Not checked this round: Bing Places, DesignRush, The Manifest, LinkedIn.
- **Brave and Bing:** no Elimenti price in results; Bing's copy of `/pricing/` is the current one.
- **ChatGPT:** still quotes the old build price and the monthly and hourly rates (P48, P49), labeled "as of December 2026" and citing the process page. The live page and Bing's copy have no prices, so this is OpenAI's own stale copy. The new at-a-glance block says "no published prices or minimums", and every page changed this round, so IndexNow sends the whole site to Bing again. Recheck P49 at the January 17–24 check.
- **The contact and homepage forms** list visitor budget brackets in dollars. They aren't Elimenti's prices, but Hashim should decide whether they stay (asked December 20).

## Bing and AI answers

- **Copilot citations** (3 months): 14, all to `/about/`, `/faq/`, the homepage and the car club examples guide. The at-a-glance block now sits at the top of `/about/`.
- **ChatGPT** (rows in `seo/ai-prompts.md`): Elimenti is first for a Hinsdale boutique (P48) and for a salon or day spa near Hinsdale (P46), but absent for an Oak Brook wealth manager (P50) and an RIA (P51). Those go to firms with financial-services pages (Orbit Media, Flamingo, Advisor Designs, FA Digital, McIntosh & Co), and the answers name what they value: SEC Marketing Rule, Form ADV and CRS, CCO review, archiving, ownership.
- **Competitor read for advisor websites** (11 ranking pages, December 20): 7 mention compliance, but only one names the Marketing Rule and Form CRS, none names FINRA 2210, and almost none put a compliance step in the designer's own process. Most hide price behind a proposal or consultation.

## Strategy in force

The 90-day plan Hashim approved on December 15, 2026 (Claude Doc "Elimenti national SEO plan", https://claude.ai/artifact/NCqqRRQsdYEi3CXRvgkX28):

1. Win contractor searches nationwide.
2. Earn links.
3. Lift the pages that are close to page 1.
4. Make the site read as national.

**Hashim's calls** (memory is the source if this file disagrees):

- Weight WordPress work heavily (70–80% in hindsight on December 19), and aim builds at niches that pay more than food trucks.
- **Next round: beat the competitors ranking ahead of Elimenti** (decided December 20). He named Olive Street Design and Chris Depa Web Design + Branding, which Google AI Mode put ahead of Elimenti for quality website builds, plus others beating him on Google. Chris Depa is also in the Hinsdale and Western Springs map packs.
- No Elimenti price anywhere, ever (December 20).
- Search results should show the site as "Elimenti Web Studio"; the logo and copy stay "Elimenti" (December 20).

Town pages outside the western suburbs stay paused until the January 8 check. A round may change course; it names the data that justifies the change and writes the new direction here.

## Active bets

Each bet is judged on its date, not before.

| Bet | Live since | Judge on | Pass if | Now |
|---|---|---|---|---|
| Contractor guide rebuilt to 25 firms with screenshots | Dec 15 | Dec 29 first look, then mid-January | Heading under 20; "best contractor websites" in the top 10 by Mar 15 | 41.9 overall (28 days); "best contractor websites" 21.2 (7 days) |
| Car club pages | Ongoing | Dec 29 | All three under 8 by Mar 15 | 11.5, 15.8, 20.3 |
| Landscaping and catering example guides | Dec 16 | Dec 30 (indexed, first impressions), then Jan 13–20 (positions) | Each guide becomes the page Google shows for its "best ... websites" search | Baselines in `seo/archive/summary-2026-12-16-landscaping-catering.md`; landscaping page 56.4 |
| Cost guide retitled for "web design cost chicago" | Dec 16 | Jan 13–20 | Top 20 for its three cost searches | 25.4 (28 days) |
| Eight town pages outside Chicagoland | Dec 11 | Jan 8 | 3 or more in the top 20 for their own town search, which restarts town pages | Hilton Head 50.6; the rest barely show |
| Naperville, Downers Grove, La Grange and Western Springs pages | Dec 14 | Jan 8 | Top 20 for their town searches | Western Springs #1 live, with 1 impression in 3 months |
| WordPress page rebuilt, plus `/move-to-wordpress/` | Dec 19 | Jan 16–23 | `/wordpress-websites/` in the top 20 for "wordpress web designer chicago" or "wordpress developer chicago"; ChatGPT names Elimenti for P39 or P41 and puts it first for P40 | Page 36.6 (28 days) |
| Food truck examples guide (20 trucks) | Dec 19 | Jan 2 (indexed), then Jan 16–23 (positions) | Top 20 for "food truck website examples" or "best food truck websites"; ChatGPT cites it for P42 | Live |
| `/salon-websites/`, `/esthetician-websites/` and the salon and spa guide | Dec 20 | Jan 3 (indexed), then Jan 17–24 (positions) | `/esthetician-websites/` top 20 for "esthetician website design"; the guide top 20 for "best hair salon websites" or "spa website examples"; ChatGPT names Elimenti for P45 and cites the guide for P44 | Baseline: absent from all four Google searches; P43 3rd, P46 1st |
| `/financial-advisor-websites/` (Marketing Rule, Form CRS, FINRA 2210, all linked) | Dec 20 | Jan 3 (indexed), then Jan 17–24 (positions) | Top 30 for "financial advisor website design" (170 a month) or "websites for financial advisors" (480); ChatGPT names Elimenti for P50 or P51 | Baseline: P50 and P51 absent |
| At-a-glance block at the top of `/about/` | Dec 20 | Jan 17–24 | ChatGPT stops quoting old prices for P48 and P49; Copilot keeps citing `/about/` | P48 and P49 quote old prices |
| "Elimenti Web Studio" site name (WebSite schema, homepage title, og:site_name) | Dec 20 | Jan 10 | Google shows "Elimenti Web Studio" above elimenti.com results, and the brand search stops mixing in Elementi | Shows "Elimenti" |
| Hinsdale and Oak Brook pages | Ongoing | Feb 8 | Top 10 on average for "web design hinsdale" and "web design oak brook" | 28.8 and 38.0 (7 days); #7 for both in a live check |

## Frozen until their check

Until the December 29 look, add links only to the contractor guide, `/construction-company-websites/` and the three car club pages, and change nothing else on them. Until January 16–23, the same goes for `/wordpress-websites/`, `/move-to-wordpress/`, `/guides/food-truck-website-examples/` and `/food-truck-websites/`; until January 17–24 for `/salon-websites/`, `/esthetician-websites/`, `/guides/salon-website-examples/`, `/financial-advisor-websites/` and the at-a-glance block on `/about/`. That way each check shows what its round did.

## Measurement calendar

- **Sundays:** the weekly scorecard (a scheduled task, 3:33pm Chicago time).
- **Dec 29–30:** contractor and car club first look; whether the landscaping and catering guides are indexed.
- **Jan 2–3:** whether the food truck guide, `/move-to-wordpress/`, the salon pages and `/financial-advisor-websites/` are indexed.
- **Jan 8:** town pages, and the suburb searches in `seo/archive/summary-2026-12-14-suburbs.md`.
- **Jan 10:** the site name in Google results.
- **Jan 13–20:** landscaping, catering, cost guide and home builder positions.
- **Jan 16–23:** WordPress pages and the food truck guide, with ChatGPT P39 to P42.
- **Jan 17–24:** salon pages and guide, the financial advisor page and the at-a-glance block, with ChatGPT P43 to P51.
- **Feb 8:** results review, including the Hinsdale and Oak Brook bet. **Mar 15:** 90-day review against the plan's targets.
- **Monthly:** the AI answer check in `seo/ai-prompts.md`. The full check (every prompt on ChatGPT, Gemini, Perplexity and Google AI Mode) is still due.

## Hashim's side

Not tracked here. His SEO tasks and decisions live in Claude's memory (`/areas/elimenti-seo.md`). Before calling anything of his "open", check the live source: Gmail (hashim@elimenti.com), Clutch, the Business Profile, LinkedIn, Bing Webmaster Tools.

He sometimes submits pages to Brave and Google himself. Before submitting, ask whether he already has, and log his submissions in `seo/ledger.csv` with a note saying so.

Questions Claude has put to him (check memory for an answer before asking again):

- Keep the dollar budget brackets on the contact and homepage forms? Asked December 20.
- Should the example guides offer a free "three written fixes" review? Asked December 15.
- Cover the North Shore ("web design evanston", 260 a month)? Asked December 14.

## Submissions

Bing is automatic (IndexNow on every push to `main`). Brave and Google: run `python3 seo/tools/changed_urls.py` to see what changed since its last submission, submit, then add one row per URL to `seo/ledger.csv`. This round's pages are logged with the round. The December 20 build changed `og:site_name` on every page; `changed_urls.py` counts words, so that isn't a reason to resubmit anything.

## Idea backlog

Ideas, not orders. Each round adds its own, cuts stale ones and re-ranks by data.

1. **Competitor round (next, Hashim's call December 20).** Start with what Olive Street Design and Chris Depa show that Elimenti doesn't. In the Hinsdale and Western Springs results Chris Depa wins through its Business Profile and reviews, so read their pages, their profiles and what AI Mode says about each. Then the town-page networks above Elimenti on page 1 (Weblinx, Visual Website, Tip the Scales).
2. **Accountants and CPAs, the next professional-firm page.** "cpa website design" 210 a month at $45 a click, "accountants website design" 320. Oak Brook's offices make it the same local thread as the advisor page. Wait for the advisor page's January check before building.
3. **WordPress directory listings (Hashim's side).** Bing's top 10 for "wordpress developer chicago" is mostly directories, and ChatGPT's picks cite Clutch ratings.
4. **A dedicated Elementor page.** ChatGPT puts A&B Consulting first for an Elementor takeover because its page names Elementor and the western suburbs. ABN's site (Elementor and Neuron) is a truthful basis. "elementor developer" is 70 a month at $85 a click.
5. **Contractor website study.** About 150 homepages, totals only. The plan's way to earn links, set for Dec 31–Jan 10.
6. **Local pitches and "you're featured" notes.** Town papers and chambers, each with its own town's numbers; and notes, with no link request, to the firms in the six example guides.
7. **Beauty follow-ups, only if the January 17–24 check shows the salon pages moving.** Nail salons, stylists in salon suites, a skincare studio cost guide.
8. **Next higher-paying examples guide:** luxury custom home builders or interior designers ("best interior designer websites" 480).
9. **Never measured yet:** Google Images for the guides' screenshots, starting with the salon guide.

Checked and set aside: restaurants and wineries (December 19); "salon booking website" and consumer-intent "nail salon website" and "barbershop websites" (December 20); building up Western Springs (already #1 with almost no searches, December 20); Barrington and LaSalle impressions (Google testing the Hinsdale and Oak Brook pages, December 20).

## Last rounds

Newest first, one line each. Keep five.

- **Dec 20 (PR #75):** `/financial-advisor-websites/` with the SEC and FINRA rules linked; dated at-a-glance block moved to the top of `/about/`; "Elimenti Web Studio" as the site name; Oak Brook and Hinsdale links; price sweep of the site, repo, listings and AI answers; Bing sitemap confirmed fixed.
- **Dec 20 (PR #72):** `/salon-websites/`, `/esthetician-websites/` and a salon and spa examples guide (16 sites); ChatGPT P43–P47 and four Google salon searches as baselines.
- **Dec 19:** WordPress page rebuilt for Chicago WordPress searches and takeovers; new `/move-to-wordpress/`; food truck examples guide (20 trucks); first Bing Webmaster and ChatGPT read.
- **Dec 18:** set up this system: this file, `ledger.csv`, `data/keywords.csv`, `tools/changed_urls.py`, old notes moved to `seo/archive/`.
- **Dec 16 (PR #67):** landscaping and catering example guides; stronger landscaping, catering, home builder, cost and "designer disappeared" pages.
