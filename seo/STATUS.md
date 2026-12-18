# elimenti.com SEO status

The one live file for SEO work. Every SEO round and the weekly scorecard **rewrite** it; nobody appends to it. History lives in git and `seo/archive/`. Every number carries the date it was read: recheck anything older than 7 days before acting on it.

**Last rewritten:** December 18, 2026, when this system was set up. No site pages changed that day.

## Scoreboard

Search Console for `sc-domain:elimenti.com`, read December 18, 2026 (its data runs about two days behind).

| | Last 7 days | Last 28 days | Last 3 months |
|---|---|---|---|
| Clicks | 1 | 8 | 8 |
| Impressions | 1,270 | 2,930 | 3,300 |
| Average position | | 42.9 | 43.7 |

- **Sites linking in:** 3 (aamineez.art, hashim-hassan.com, realconstructionusa.com), from the Links report on December 18. The plan's goal is 15 by March 15, 2027.
- **Clutch reviews:** 0. The profile said "Not yet reviewed" on December 18.
- **Inquiries from search:** counted in the CRM's Source column, never here, because this repo is public.
- **Indexed:** 79 pages on December 15 (12 of the rest are noindex on purpose).

**Pages that matter** (last 3 months; last 7 days in brackets where it moved):

| Page | Impressions | Clicks | Position |
|---|---|---|---|
| `/guides/car-club-website-examples/` | 90 | 3 | 12.7 |
| `/guides/car-club-website-builders/` | 76 | 3 | 15.0 |
| `/work/abn-construction-group/` | 54 | 1 | 12.5 |
| `/car-club-websites/` | 48 | 1 | 20.8 |
| `/guides/construction-company-website-examples/` | 1,080 | 0 | 39.9 (664 impressions at 38.3 in the last 7 days) |
| `/oak-brook-web-design/`, `/hinsdale-web-design/` | 587, 327 | 0 | 60.2, 58.8 |
| `/wordpress-websites/` | 159 | 0 | 48.1 (18.2) |
| `/hilton-head-web-design/` | 129 | 0 | 51.1, all of it in the last 7 days |
| `/work/burdi-clothing/` | 98 | 0 | 11.5 |
| `/guides/website-cost-western-suburbs/` | 80 | 0 | 35.7 (19.3, retitled December 16) |

**Searches closest to page 1** (last 28 days): "best contractor websites" 128 impressions at 24.0, "car club website design" 36 at 20.7, "best construction websites" 24 at 20.8, "construction website examples" 16 at 20.4, "custom wordpress websites chicago" 16 at 18.6, "best construction company websites" 26 at 25.8.

**Searches Google tries the site on with no page for them** (last 28 days): "web design barrington" 147 at 73, "website design lasalle il" 81 at 69.5, "web design elgin" and "website design elgin" about 37 at 74, "web design brookfield" 20 at 82.8.

## Strategy in force

The 90-day plan Hashim approved on December 15, 2026 (Claude Doc "Elimenti national SEO plan", https://claude.ai/artifact/NCqqRRQsdYEi3CXRvgkX28):

1. Win contractor searches nationwide.
2. Earn links.
3. Lift the pages that are close to page 1.
4. Make the site read as national.

Town pages are paused until the January 8 check. Hashim wants to keep growing into more industries.

A round may change course. When it does, it names the data that justifies the change and writes the new direction here. A new prompt by itself isn't a reason to change course.

## Active bets

Each bet is judged on its date, not before.

| Bet | Live since | Judge on | Pass if | Now |
|---|---|---|---|---|
| Contractor guide rebuilt to 25 firms with screenshots | Dec 15 | Dec 29 first look, then mid-January | Heading under 20; "best contractor websites" in the top 10 by Mar 15 | 39.9 overall, 38.3 last 7 days; "best contractor websites" 24.0 |
| Car club pages | Ongoing | Dec 29 | All three under 8 by Mar 15 | 12.7, 15.0, 20.8 |
| Landscaping and catering example guides | Dec 16 | Dec 30 (indexed, first impressions), then Jan 13–20 (positions) | Each guide becomes the page Google shows for its "best ... websites" search | Not in the data yet |
| Cost guide retitled for "web design cost chicago" | Dec 16 | Jan 13–20 | Top 20 for its three cost searches | 35.7 overall, 19.3 last 7 days |
| Eight town pages outside Chicagoland | Dec 11 | Jan 8 | 3 or more in the top 20 for their own town search, which restarts town pages | Hilton Head 51.1; the rest barely show |
| Naperville, Downers Grove, La Grange and Western Springs pages | Dec 14 | Jan 8 | Top 20 for their town searches | Downers Grove 37.2 last 7 days; the others have little data |

## Frozen until their check

Until the December 29 look, add links only to the contractor guide, `/construction-company-websites/` and the three car club pages, and change nothing else on them. That way the check shows what the December 15 changes did.

## Measurement calendar

- **Sundays:** the weekly scorecard (a scheduled task). First run December 20.
- **Dec 29–30:** contractor and car club first look; whether the landscaping and catering guides are indexed.
- **Jan 8:** town pages, and the suburb searches listed in `seo/archive/summary-2026-12-14-suburbs.md`.
- **Jan 13–20:** landscaping, catering, cost guide and home builder positions. Baselines are in `seo/archive/summary-2026-12-16-landscaping-catering.md`.
- **Feb 8:** results review. **Mar 15:** 90-day review against the plan's targets.
- **Monthly:** the AI answer check in `seo/ai-prompts.md`. Last run December 4, so it's due.

## Hashim's side

Not tracked here. His SEO tasks and decisions live in Claude's memory (`/areas/elimenti-seo.md`), which updates from any chat. Before calling anything of his "open", check the live source: Gmail (hashim@elimenti.com), Clutch, the Business Profile, LinkedIn.

Questions Claude has put to him (check memory for an answer before asking again):

- Should the example guides offer a free "three written fixes" review? Asked December 15.
- Cover the North Shore ("web design evanston", 260 a month)? Asked December 14.

## Submissions

Bing is automatic (IndexNow on every push to `main`). Brave and Google: run `python3 seo/tools/changed_urls.py` to see what changed since its last submission, submit, then add one row per URL to `seo/ledger.csv`. On December 18 it listed 17 pages, mostly from the December 15 contractor pass. Six of them went to Brave that evening without being logged, so some resubmissions will repeat.

## Idea backlog

Ideas, not orders. Each round adds its own, cuts stale ones and re-ranks by data.

1. **Contractor website study.** About 150 homepages, totals only. It's the plan's way to earn links, set for Dec 31–Jan 10.
2. **Local pitches.** Town papers and chambers, each pitched with its own town's numbers from the studies (13 towns).
3. **"You're featured" notes** to firms in the four example guides, with no link request.
4. **Next example guide:** food trucks ("best food truck websites" 720 a month, and the service page exists) or home builders ("websites for home builders" 480).
5. **"Web designer disappeared" and "taking over a WordPress site"** (37.7 and 30.7): link them to each other and to Site Care, and add a checklist for getting logins back.
6. **Why does Google try the site for Barrington, LaSalle, Brookfield and Elgin?** Brookfield borders La Grange and Western Springs; the other three are farther out. Find which page Google is testing before deciding anything, and remember CLAUDE.md's rule for town pages.
7. **Never measured yet:** Bing Webmaster Tools data, Google Images for the guides' screenshots, AI answers since December 4.

## Last rounds

Newest first, one line each. Keep five.

- **Dec 18:** set up this system: this file, `ledger.csv`, `data/keywords.csv`, `tools/changed_urls.py`, old notes moved to `seo/archive/`. No site changes.
- **Dec 16 (PR #67):** landscaping and catering example guides; stronger landscaping, catering, home builder, cost and "designer disappeared" pages.
- **Dec 15 (PR #66):** contractor guide grown from 14 to 25 firms with screenshots; construction, custom website and Site Care pages made national; car club guides rechecked; in-person meeting wording.
- **Dec 14 (PR #65):** Naperville, Downers Grove, La Grange and Western Springs pages.
- **Dec 10–11 (PRs #58–63):** pages that rank strengthened, a conversion pass, eight town pages outside Chicagoland.
