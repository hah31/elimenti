# elimenti.com SEO status

The one live file for SEO work. Every SEO round and the weekly scorecard **rewrite** it; nobody appends to it. History lives in git and `seo/archive/`. Every number carries the date it was read: recheck anything older than 7 days before acting on it.

**Last rewritten:** December 20, 2026, at the end of the salon and skincare round (PR #72). The scoreboard below is still the December 19 read; the Sunday scorecard refreshes it.

## Scoreboard

Search Console for `sc-domain:elimenti.com`, read December 19, 2026 (its data runs about two days behind).

| | Last 7 days | Last 28 days | Last 3 months |
|---|---|---|---|
| Clicks | 2 | 9 | 9 |
| Impressions | 1,300 | 3,110 | 3,510 |
| Average position | 42.1 | 43.1 | 43.9 |

- **Sites linking in:** 3 in Google's Links report (aamineez.art, hashim-hassan.com, realconstructionusa.com). Bing sees 2 (steponesites.com, aamineez.art). The plan's goal is 15 by March 15, 2027.
- **Clutch reviews:** 0 on December 18. Recheck at the live profile.
- **Inquiries from search:** counted in the CRM's Source column, never here, because this repo is public.
- **Indexed:** 79 pages on December 15 (12 of the rest are noindex on purpose).

**Pages that matter** (last 28 days, December 19):

| Page | Impressions | Clicks | Position |
|---|---|---|---|
| `/guides/car-club-website-builders/` | 84 | 3 | 15.0 |
| `/guides/car-club-website-examples/` | 75 | 3 | 11.6 |
| `/guides/construction-company-website-examples/` | 1,154 | 1 | 41.2 |
| `/work/abn-construction-group/` | 32 | 1 | 13.2 |
| `/car-club-websites/` | 31 | 1 | 21.0 |
| `/oak-brook-web-design/`, `/hinsdale-web-design/` | 510, 274 | 0 | 58.9, 58.4 |
| `/hilton-head-web-design/` | 149 | 0 | 50.9 |
| `/wordpress-websites/` | 117 | 0 | 41.5 (3 months: 162 at 48.0; rebuilt December 19) |
| `/work/burdi-clothing/` | 83 | 0 | 10.7 |
| `/guides/website-cost-western-suburbs/` | 58 | 0 | 27.9 |
| `/site-care/` | 41 | 0 | 54.4 |
| `/guides/taking-over-a-wordpress-site/` | 23 | 0 | 30.7 |

**Searches closest to page 1** (last 28 days): "best contractor websites" 131 impressions at 24.8, "car club website design" 35 at 21.0, "custom wordpress websites chicago" 16 at 18.6 (11.1 over 3 months, on `/wordpress-websites/`), "hire food truck website developers" 4 at 5.5.

**Chicago WordPress searches** (last 28 days): "wordpress custom website chicago" 31 at 35.7, "wordpress design chicago" 14 at 46.6, "website maintenance chicago" 13 at 57.8, "wordpress maintenance chicago" 7 at 59.9. "chicago wordpress theme" (45 at 57.1) is people looking for themes, not designers.

**Searches Google tries the site on with no page for them** (last 28 days): "web design barrington" 147 at 73.0, "website design lasalle il" 79 at 69.8.

## Bing and AI answers (first look, December 19)

- **Bing Webmaster Tools:** the sitemap has shown **Error** since its only fetch on November 9, with 0 URLs discovered. The file is valid today (85 URLs after this round), so it needs resubmitting in Hashim's account. Search performance November 6 to December 17: 30 impressions, 3 clicks, mostly brand searches; "web design agency hinsdale il wordpress" at 2.5 and "car club website examples" at 2.5. Bing's top recommendation: not enough links from quality sites. IndexNow lists Cloudflare as its only source (3,700 URLs, many of them images and fonts); the repo's IndexNow workflow also runs green.
- **Copilot citations** (Bing's AI Performance report, 3 months): 14, all to `/about/` (7), `/faq/` (4), the homepage (2) and the car club examples guide (1). No service page has been cited.
- **Bing's results for "wordpress developer chicago"** are mostly directories: GoodFirms, Clutch, DesignRush (twice), G2, Thumbtack, Yelp and Upwork, plus two developers. Keyword Research had no volumes for these phrases.
- **ChatGPT** (logged out, localized near Downers Grove; rows in `seo/ai-prompts.md`): Elimenti is the first pick for a WordPress takeover in Hinsdale and for a luxury custom home builder site, and fourth for an Elementor takeover. It's absent for "WordPress web designer in Chicago" (answered from map listings with star ratings), Squarespace to WordPress (firms whose pages name that exact service) and food trucks. ChatGPT still quotes the Site Care price removed on November 8. For food truck examples it credits HubSpot's and Colorlib's roundups.
- **Google's page 1 for "wordpress web designer chicago"** has three solo freelancers (John Schuster, Terry Fadz, Andriy Haydash) beside agencies and directories. Competitor notes from this round: 10 of 13 ranking or recommended pages show reviews or testimonials; most name a person.

## Salons and skincare (first look, December 20)

- **Google** (built-in browser): "best hair salon websites", "salon website design", "esthetician website design" and "spa website design" all show AI Overviews, and page 1 is mostly galleries and roundups (Dribbble, Websitevice, Webflow, Colorlib, SiteBuilderReport, Mangomint's blog) plus Wix and Squarespace. elimenti.com appeared on none. Only the esthetician search has agency pages on page 1 (two esthetician specialists), so it's the least crowded.
- **ChatGPT** (P43–P47, rows in `seo/ai-prompts.md`): Elimenti 3rd for P43 (salon owner) and 1st for P46 (salon or day spa near Hinsdale); absent for P44 (examples), P45 (esthetician) and P47 (homepage checklist). It still quotes the "[old price]" price removed November 8.
- **Volumes** (in `data/keywords.csv`): "best hair salon websites" 1,300 (shared), "spa websites" 590, "salon website design" 260 (shared with "web design for salons"), "esthetician website" 260, "spa website design" 170, "hair salon website design" 110 at $16 a click, "nail salon website design" 70 at $64.80 a click. "salon booking website" (4,400) is booking-software intent.

## Strategy in force

The 90-day plan Hashim approved on December 15, 2026 (Claude Doc "Elimenti national SEO plan", https://claude.ai/artifact/NCqqRRQsdYEi3CXRvgkX28):

1. Win contractor searches nationwide.
2. Earn links.
3. Lift the pages that are close to page 1.
4. Make the site read as national.

**Hashim's calls on December 19** (his decisions; memory is the source if this file disagrees):

- This round: about 60% of the build on WordPress pages, 40% on the food truck guide. In hindsight he'd have put 70–80% on WordPress: it's the bigger, better-paying market, so weight future WordPress work heavily.
- **Skincare, salons and similar beauty businesses** (he wants industries that pay more than food trucks): done December 20 (PR #72).
- **Next round: a deep round on Hinsdale and Oak Brook, plus building up Western Springs** (decided December 19), so local search around home is excellent. Oakbrook Terrace is out (resident income below the state median). Lombard and Downers Grove already have pages.

Town pages outside those suburbs stay paused until the January 8 check. A round may change course. When it does, it names the data that justifies the change and writes the new direction here. A new prompt by itself isn't a reason to change course.

## Active bets

Each bet is judged on its date, not before.

| Bet | Live since | Judge on | Pass if | Now |
|---|---|---|---|---|
| Contractor guide rebuilt to 25 firms with screenshots | Dec 15 | Dec 29 first look, then mid-January | Heading under 20; "best contractor websites" in the top 10 by Mar 15 | 41.2 overall (28 days); "best contractor websites" 24.8 |
| Car club pages | Ongoing | Dec 29 | All three under 8 by Mar 15 | 11.6, 15.0, 21.0 |
| Landscaping and catering example guides | Dec 16 | Dec 30 (indexed, first impressions), then Jan 13–20 (positions) | Each guide becomes the page Google shows for its "best ... websites" search | Landscaping guide 56.1 (17 impressions); catering guide not in the data yet |
| Cost guide retitled for "web design cost chicago" | Dec 16 | Jan 13–20 | Top 20 for its three cost searches | 27.9 (28 days) |
| Eight town pages outside Chicagoland | Dec 11 | Jan 8 | 3 or more in the top 20 for their own town search, which restarts town pages | Hilton Head 50.9; the rest barely show |
| Naperville, Downers Grove, La Grange and Western Springs pages | Dec 14 | Jan 8 | Top 20 for their town searches | Downers Grove 35.1; the others have little data |
| WordPress page rebuilt for Chicago WordPress searches and takeovers, plus `/move-to-wordpress/` | Dec 19 | Jan 16–23 | `/wordpress-websites/` in the top 20 for "wordpress web designer chicago" or "wordpress developer chicago"; ChatGPT names Elimenti for P39 or P41 and puts it first for P40 | Page 41.5 overall; 11.1 for "custom wordpress websites chicago"; P39 and P41 not named, P40 fourth |
| Food truck examples guide (20 trucks) | Dec 19 | Jan 2 (indexed), then Jan 16–23 (positions) | Top 20 for "food truck website examples" or "best food truck websites"; ChatGPT cites it for P42 | Live; sent to Brave and Google by Hashim |
| `/salon-websites/`, `/esthetician-websites/` and the salon and spa examples guide (16 sites) | Dec 20 | Jan 3 (indexed), then Jan 17–24 (positions) | `/esthetician-websites/` top 20 for "esthetician website design"; the guide top 20 for "best hair salon websites" or "spa website examples"; ChatGPT names Elimenti for P45 and cites the guide for P44 | Baseline: absent from all four Google searches; P43 3rd, P46 1st, P44 and P45 not named |

## Frozen until their check

Until the December 29 look, add links only to the contractor guide, `/construction-company-websites/` and the three car club pages, and change nothing else on them. Until their January 16–23 check, the same goes for `/wordpress-websites/`, `/move-to-wordpress/`, `/guides/food-truck-website-examples/` and `/food-truck-websites/`, and until January 17–24 for `/salon-websites/`, `/esthetician-websites/` and `/guides/salon-website-examples/`. That way each check shows what its round did.

## Measurement calendar

- **Sundays:** the weekly scorecard (a scheduled task, 3:33pm Chicago time). First run December 20.
- **Dec 29–30:** contractor and car club first look; whether the landscaping and catering guides are indexed.
- **Jan 2–3:** whether the food truck guide, `/move-to-wordpress/` and the three salon pages are indexed.
- **Jan 8:** town pages, and the suburb searches listed in `seo/archive/summary-2026-12-14-suburbs.md`.
- **Jan 13–20:** landscaping, catering, cost guide and home builder positions. Baselines are in `seo/archive/summary-2026-12-16-landscaping-catering.md`.
- **Jan 16–23:** WordPress pages and the food truck guide, with ChatGPT P39 to P42.
- **Jan 17–24:** salon pages and guide, with ChatGPT P43 to P47.
- **Feb 8:** results review. **Mar 15:** 90-day review against the plan's targets.
- **Monthly:** the AI answer check in `seo/ai-prompts.md`. On December 19 only eight ChatGPT prompts ran; the full check (P1 to P42 on ChatGPT, Gemini, Perplexity and Google AI Mode) is still due.

## Hashim's side

Not tracked here. His SEO tasks and decisions live in Claude's memory (`/areas/elimenti-seo.md`), which updates from any chat. Before calling anything of his "open", check the live source: Gmail (hashim@elimenti.com), Clutch, the Business Profile, LinkedIn, Bing Webmaster Tools.

He sometimes submits pages to Brave and Google himself (he sent the four December 19 pages after merging PR #70; they're in the ledger). Before submitting, ask whether he already has, and log his submissions in `seo/ledger.csv` with a note saying so.

Questions Claude has put to him (check memory for an answer before asking again):

- Bing sitemap: Hashim is resubmitting it himself (December 19). Confirm in Bing Webmaster Tools that it reads Success before asking again.
- Should the example guides offer a free "three written fixes" review? Asked December 15.
- Cover the North Shore ("web design evanston", 260 a month)? Asked December 14.

## Submissions

Bing is automatic (IndexNow on every push to `main`). Brave and Google: run `python3 seo/tools/changed_urls.py` to see what changed since its last submission, submit, then add one row per URL to `seo/ledger.csv`. The 17 pages changed December 15–16 and the four December 19 pages were sent by Hashim and are logged. The December 20 pages are logged with this round. The footer gained a Salons link on every page that day; `changed_urls.py` ignores footer changes, so that isn't a reason to resubmit anything.

## Idea backlog

Ideas, not orders. Each round adds its own, cuts stale ones and re-ranks by data.

1. **Hinsdale and Oak Brook deep round, plus Western Springs (next round, Hashim's call). It must also include items 2 and 2a.** Hinsdale and Oak Brook pages sit at 58–59. Median household income, from aggregators citing the Census ACS (recheck at census.gov before any number goes on a page): Hinsdale $250,000+ (the Census top code), Downers Grove about $115,000, Lombard about $97,000 to $100,000, Oakbrook Terrace $71,000 to $77,000, below the Illinois median of about $82,000. Older figures put Western Springs near $184,000, Burr Ridge near $152,000 and Oak Brook at $141,000 to $176,000. Lombard and Downers Grove already have pages; Burr Ridge and Clarendon Hills stay hub sections. A&B Consulting (Burr Ridge, 48 Google reviews) names Hinsdale, Oak Brook and Oakbrook Terrace in its schema. ChatGPT already puts Elimenti first for a salon or day spa near Hinsdale (P46), so local beauty businesses are a natural thread for that round. CLAUDE.md's town rules still apply.
2. **"Elimenti at a glance" on `/about/` (in the next round, Hashim's call December 20).** Copilot cites `/about/` more than any other page, and ChatGPT was still quoting the old "[old price]" price on December 20 (P43, P46). A dated fact block (founder, base, services, clients in order, contact, reply time; no prices) gives AI answers something current to quote. Small, cheap, and it touches every AI prompt.
2a. **Price sweep (in the next round, Hashim's call December 20): no Elimenti price may appear anywhere.** He quotes every price himself, scoped per contract. Check and report each of these: the live site, `llms.txt`, OG cards, the PDF and schema (`check.py` covers the site); this public repo's current files (on December 20, `PLAN.md` still named Elimenti's own Site Care rates and a project floor, and `seo/archive/` and `ai-prompts.md` quote the old "[old price]"; scrub or move them out of the public repo, and tell Hashim git history still holds them); third-party profiles that show a minimum project size or hourly rate (Clutch, DesignRush, The Manifest, Bing Places, Yelp, LinkedIn; read only, changes are Hashim's); and AI answers (ChatGPT, Perplexity, Gemini, Copilot, Brave) to prompts like "how much does Elimenti charge". Log every price found with its source. Third-party prices on the site with their sources stay, as CLAUDE.md allows.
3. **WordPress directory listings (Hashim's side).** Bing's top 10 for "wordpress developer chicago" is mostly directories, and ChatGPT's picks cite Clutch ratings. Listing WordPress as a service on Clutch and The Manifest, and on DesignRush and GoodFirms, needs his accounts and real reviews.
4. **A dedicated Elementor page.** ChatGPT puts A&B Consulting first for an Elementor takeover because its page names Elementor and the western suburbs. ABN's site (Elementor and Neuron) is a truthful basis. "elementor developer" is 70 a month at [old rate] a click; aim it at takeovers and fixes.
5. **Contractor website study.** About 150 homepages, totals only. It's the plan's way to earn links, set for Dec 31–Jan 10.
6. **Local pitches and "you're featured" notes.** Town papers and chambers, each with its own town's numbers (13 towns); and notes, with no link request, to the firms in the six example guides.
7. **Beauty follow-ups, only if the January 17–24 check shows the salon pages moving.** A nail salon section or page ("nail salon website design" 70 a month at $64.80 a click), a page for stylists who rent salon suites ("website for hair stylist" 480 at $19.25, though its similar list is mostly booking searches), and a skincare studio cost guide alongside the med spa one.
8. **Next higher-paying examples guide:** luxury custom home builders (ChatGPT already names Elimenti first; "websites for home builders" 480 a month) or interior designers ("best interior designer websites" 480, mixed intent).
9. **Why does Google try the site for Barrington, LaSalle, Brookfield and Elgin?** Find which page Google is testing before deciding anything, and remember CLAUDE.md's rule for town pages.
10. **Never measured yet:** Google Images for the guides' screenshots. Every salon search on December 20 showed image-heavy results (Dribbble, Pinterest), so the salon guide is a good first test.

Checked and set aside: restaurants and wineries (December 19); "salon booking website" (booking software, December 20); consumer-intent "nail salon website" and "barbershop websites" (December 20).

## Last rounds

Newest first, one line each. Keep five.

- **Dec 20 (PR #72):** `/salon-websites/`, `/esthetician-websites/` and a salon and spa examples guide (16 sites with screenshots); links from industries, guides, homepage, footer and the med spa pages; ChatGPT P43–P47 and four Google salon searches as baselines.
- **Dec 19:** WordPress page rebuilt for Chicago WordPress searches and takeovers; new `/move-to-wordpress/`; food truck examples guide (20 trucks) linked from `/food-truck-websites/`, the guides hub and the industries page; first Bing Webmaster and ChatGPT read.
- **Dec 18:** set up this system: this file, `ledger.csv`, `data/keywords.csv`, `tools/changed_urls.py`, old notes moved to `seo/archive/`. No site changes.
- **Dec 16 (PR #67):** landscaping and catering example guides; stronger landscaping, catering, home builder, cost and "designer disappeared" pages.
- **Dec 15 (PR #66):** contractor guide grown from 14 to 25 firms with screenshots; construction, custom website and Site Care pages made national; car club guides rechecked; in-person meeting wording.
