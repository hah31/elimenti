# SEO pass, December 5, 2026: locations

Branch `seo-locations-dec-5`. The goal was ranking for "web design [town]" and "website designer near [town]" across Chicago's western suburbs, and for Chicago where that's realistic, and getting named in AI answers for those searches. It ran the same day as the trades pass in `seo/summary-2026-12-05.md`, after PR #54.

## What was measured

**Search volume.** US monthly volume and cost per click from seodata.dev (signed-in account), December 5. "Below threshold" means seodata returned no figure for the exact phrase. The account's 50 daily lookups ran out after 11 keywords, so the smaller towns weren't looked up. Wheaton and Downers Grove, about 50,000 people each, came back below threshold, so the smaller towns almost certainly would too.

| Search | Volume/mo | CPC | Note |
|---|---|---|---|
| web design chicago | 3,600 | $13.34 | "chicago web design" 2,900 ($24.93), "website design chicago" 2,900, "web design company chicago" 3,600 |
| web design naperville | 320 | $9.66 | Competition 0.11. Close variants ("naperville web design", "website design naperville", "web developer naperville") share the 320; "web design company naperville il" 30 |
| web design hinsdale, oak brook, elmhurst, downers grove, wheaton, glen ellyn, oak park, aurora il, dupage county | below threshold | | |

**Google, December 5.** Built-in browser on Hashim's laptop. Google placed it in Urbana, IL (from the IP address). Top 8 to 9 organic results. 16 searches, about 25 to 30 seconds apart, and Google showed no "unusual traffic" check.

| Search | Elimenti | Before | Who ranks |
|---|---|---|---|
| web design hinsdale il | **#7 homepage**; **AI Overview names Elimenti** (third) | #7 (Dec 4); AI Overview from the map pack only (Nov 27) | hinsdalewebdesign.com, Weblinx, Yelp, tipthescalesdesign, primemediaconsulting, secondcitywebdesign |
| web designer hinsdale | not in top 9; **AI Overview names Elimenti** (second) | #16 `/hinsdale-web-design/` (Nov 25) | Same set plus 20twentydesign's town page |
| website designer near hinsdale | not in top 8 | | Same set plus a Facebook group thread |
| web design oak brook il | not in top 8; Yelp's Oak Brook list names Elimenti in its snippet | #15 (Nov 25) | Yelp, AdverGroup, Weblinx, visualwebsite, a Facebook group thread, tipthescales, secondcity |
| web designer oak brook | not in top 8 | #17 (Nov 25) | AdverGroup, Yelp, Weblinx, tipthescales, primemediaconsulting, visualwebsite |
| web design western suburbs chicago | **#1 homepage**; AI Overview lists Elimenti | | Yelp, windycitywebdesigns, AdverGroup's Hinsdale page, Thumbtack, Aaronetics, Built In Chicago |
| web design naperville | not in top 8 | | Blackbird Digital and LislDesign (both in Naperville), Straight North, Zion Creative, Weblinx, Yelp |
| web design burr ridge / western springs / lombard il / clarendon hills | not in top 8 | | Mostly other agencies' copy-paste town pages (Weblinx, secondcity, primemediaconsulting, plego, holicky, webact, visualwebsite), directories, and at most one firm based in town. Clarendon Hills has none based in town; Yelp's list there names Elimenti |
| web design elmhurst il | not in top 8 | | CyberOptik (Elmhurst, 222 reviews in the AI Overview), Trackable Results, a local freelancer, town pages |
| web design glen ellyn | not in top 9 | | Sunset6 and Belniak Media (both in Glen Ellyn), town pages |
| web design la grange il | not in top 8 (no section yet) | | Town pages, Technet Design, BBB |
| web design downers grove | not in top 8 (no section yet); Yelp's list names Elimenti | | Town pages, J Murray, a Facebook group thread |
| web design chicago | not in top 8 | | Yelp, Orbit Media, One Design, Clutch, EDUCO, Upwork, Wojo Design |

What it shows:

1. **The hub's town sections don't rank for any town.** Google picks a page about the town. Agencies' thin copy-paste town pages rank on the strength of the URL and title. That's the tradeoff behind the town-page rule in `CLAUDE.md`.
2. **The homepage is the URL that ranks** for Hinsdale and "western suburbs" searches, not `/hinsdale-web-design/` or the hub.
3. **Google's AI Overviews now name Elimenti** for "web design hinsdale il", "web designer hinsdale" and "web design western suburbs chicago". On November 27 the Hinsdale overview came only from the map pack.
4. **The map pack still sets the "near me" answers.** The overviews for Oak Brook, Naperville and "website designer near hinsdale" were built from businesses with map listings and reviews (`seo/todo-hashim.md` item 1).

## Ranking the towns

| Town | Volume | Competition | Fit | Call |
|---|---|---|---|---|
| Hinsdale | below threshold | Medium | Home base, Burdi, study numbers | Strengthen the page |
| Oak Brook + Oakbrook Terrace | below threshold | Medium-high (AdverGroup, SEOLEVELUP) | Next door; the study counts the two together | Strengthen the page, add Oakbrook Terrace |
| Naperville | 320 | High (two Naperville firms, Straight North) | 25 minutes away; no clients; not in the study | Bigger hub section |
| Clarendon Hills, Burr Ridge, Western Springs, Lombard | not looked up | Low | Next door or close; study sites; ABN in Lombard | Keep the sections |
| La Grange, Westmont, Downers Grove | below threshold / not looked up | Low to medium | Close; Westmont is an automotive town | New sections |
| Elmhurst, Glen Ellyn | below threshold | Medium | Farther; firms based in town | Keep the sections |
| Wheaton, Oak Park, Aurora | below threshold | not checked | Farther | No section this round |
| Chicago | 3,600 | Very high | 1 of 1 Car Club; Chicago-specific industry pages | No page |

## Decisions

1. **No new town pages.** `CLAUDE.md` and the brief allow a town page only with genuinely distinct content, including that town's own numbers from `seo/data/western-suburbs-2026-summary.json`. Only Hinsdale and "Oak Brook and Oakbrook Terrace" have their own. The 20 neighboring-suburb sites are spread over 8 towns, 1 to 4 sites each. That's too few to quote per town, and a one-site figure would describe one business. So the other towns get sections on the hub.
2. **Naperville is the one to revisit.** It has the only measurable suburban volume and plenty of verifiable local material. The fact that would flip it to a page: Hashim deciding a page doesn't need the town's own study numbers, or a Naperville sample added to the study.
3. **No Chicago page.** "web design chicago" is 3,600 a month, held by established agencies, Clutch, Yelp and Upwork. Chicago stays in the service-page titles and the industry pages with Chicago specifics (food trucks, galleries), and the hub's Chicago section now links to both.
4. **Hinsdale title now says "Local Web Designer".** Google's AI Overview names Elimenti for "web designer hinsdale", but no Elimenti page was in the organic top 9. The old title's "WordPress & Custom" matched no search.
5. **Oak Brook's H1 and title add Oakbrook Terrace.** The study already counts the two together, so the page's numbers covered Oakbrook Terrace before its name did.
6. **The stale Naperville line was replaced.** The hub said "more than 300 businesses" downtown, citing the Downtown Naperville Alliance. On December 5 its homepage says 150+ shops and 50+ restaurants instead, so the page now says that.
7. **Every page's HTML changed,** because the shared LocalBusiness block's `areaServed` gained four towns, the City of Chicago and Cook County. Sitemap dates moved only on pages whose content changed, as before.

## What changed

| Page | Change |
|---|---|
| `/chicago-suburbs-web-design/` | New sections for **La Grange** (downtown on La Grange Road and the BNSF line, the Pet Parade since 1947, the business association's event calendar), **Westmont** (the Auto Mile's 10+ dealerships on Ogden, Cruisin' Nights on Cass Avenue) and **Downers Grove** (300+ downtown businesses at the Main Street station, the Tivoli). **Naperville** rewritten around its three business areas (downtown and the Riverwalk, Block 59 on Route 59, the I-88 corridor), its two Metra stations (the busiest outside downtown Chicago) and the retail-sales ranking the mayor cited. The **Chicago** section links the food truck and gallery pages. New **study section** with the overall numbers and the neighboring-suburb figures (median 62.5, 20% phone not tappable, 56% WordPress), with the report's own warning that so few sites can swing on one or two businesses. New description |
| `/hinsdale-web-design/` | The National Register downtown district (2006, 73 buildings), the village's other two shopping districts (Grant Square, Gateway Square), the daily Metra stop; study numbers added (1 of 64 sites at 90+, 7% with a copyright year two or more years old); nearby-towns list adds Westmont, Oakbrook Terrace, La Grange, Downers Grove and Lombard. New title and description |
| `/oak-brook-web-design/` | H1, title, description and Service `areaServed` add Oakbrook Terrace; new **Oakbrook Terrace** section (Oakbrook Terrace Tower, Drury Lane, the Joint Commission); Portillo's and the 1958 incorporation and Sports Core added; study numbers added (0 of 55 at 90+, 7% old copyright year); **new FAQ** (Oakbrook Terrace, compliance review, a full calendar, taking over another agency's WordPress site), which also feeds FAQPage schema; new OG card |
| `/`, `/contact/`, `/faq/` | Town lists and the "outside Hinsdale" answer name the new towns |
| `/car-show-websites/` | One line on Westmont's Cruisin' Nights as a weekly cruise night, linking to the hub's Westmont section |
| `/research/western-suburbs-website-report-2026/` | Links to the hub's study section for the neighboring suburbs (`report_page.py`) |
| `seo/tools/build.py` | `LOCATIONS` lastmod; `TOWNS` adds Oakbrook Terrace, Westmont, La Grange and Downers Grove; `AREA_SERVED` adds the City of Chicago and Cook County |
| `seo/ai-prompts.md` | P34 to P38 (Naperville, La Grange, Westmont, Oak Brook/Oakbrook Terrace, Downers Grove) and the December 5 AI Overview rows |
| `seo/todo-hashim.md` | The Business Profile's role in "near [town]" searches, the Naperville call, and the Facebook thread |

## Facts checked in the browser, December 5

Every new local fact was opened in the built-in browser, and no quote on the site is over fifteen words.

- **Hinsdale:** the village's shopping districts page (National Register downtown; Grant Square "pedestrian and parking friendly"; Gateway Square's in-line shops and courtyard); Wikipedia's Downtown Hinsdale Historic District (listed May 30, 2006; 73 buildings and a park, 58 built for commerce) and Hinsdale station (one of three in the village, the only one open daily).
- **Oak Brook / Oakbrook Terrace:** Wikipedia's Oak Brook (1958 incorporation through Paul Butler; Ace Hardware and Portillo's headquarters; the Sports Core's polo fields and former Western Open course) and Oakbrook Terrace (the 31-story Helmut Jahn tower, the tallest building in Illinois outside Chicago; Drury Lane's theater and banquet facility; the Joint Commission's headquarters). Drury Lane's own site, open with a 2026-27 season and an events arm.
- **Westmont:** the village's Westmont Auto Mile site (more than 10 dealerships on Ogden west of Route 83); Patch, April 30, 2026 (Cruisin' Nights brings hundreds of classic cars and hot rods to Cass Avenue on Thursdays).
- **La Grange:** Wikipedia (downtown on La Grange Road and the BNSF line; two Metra stations; the Pet Parade every year since 1947). The La Grange Business Association's homepage (300+ organizations; Holiday Walk, Sweets Stroll, Restaurant Week). Wikipedia's line about the downtown's 1990s revival is marked "citation needed" and wasn't used.
- **Downers Grove:** the Downtown Management Corporation (300+ businesses; 23-minute express train to the Main Street station); Wikipedia's Tivoli Theatre (opened Christmas Day 1928, second in the US to open with sound films; the page says "one of the first").
- **Naperville:** the Downtown Naperville Alliance homepage (150+ shops, 50+ restaurants); the City's Riverwalk page (1.75 miles, 1981); NCTV17 on Block 59 (ribbon cutting for the whole district, May 14, 2026) and on the 2024 State of the Real Estate (the mayor citing Naperville's second-place retail sales); Wikipedia's Route 59 and Naperville station pages (busiest and second busiest of Metra's non-downtown stations, October 2025); Naperville Magazine on the I-88 corporate corridor.
- **Burr Ridge (existing line):** Kohler Waters Spa at Burr Ridge is still listed as operating, so the line stays.

## Checks before merging

- `check.py` against a local server: all checks passed, 208 URLs crawled, 67 indexable, 67 in the sitemap. Fewest inbound links: five, on the daycare, equestrian and exotic rental pages and two guides.
- `schema_vocab_check.py`: 67 files, 0 problems. `llms.py --check`: up to date (67 pages).
- `overlap.py`: Hinsdale and Oak Brook share 11.6% of their five-word phrases (12.9% before), Hinsdale and the hub 7.1%, Oak Brook and the hub 4.9%. The highest pair on the site is still interior designers and home builders at 12.2%.
- Screenshots at 375 and 1280 px of the hub, Oak Brook and Hinsdale pages: existing styles, no sideways scrolling.
- OG card regenerated for the Oak Brook page only (its H1 changed).

## After merging

PR #55 merged December 5 (merge commit `7714c51`).

- **GitHub Pages:** "pages build and deployment" succeeded at 10:15 UTC. The live hub, Oak Brook and Hinsdale pages show the new sections and titles.
- **IndexNow:** the workflow submitted 67 URLs and got HTTP 200 back. That's every indexable page, because the shared `areaServed` changed each page's head.
- **Live check:** `check.py https://elimenti.com` passed (208 URLs, 67 indexable, 67 in the sitemap).
- **Brave:** no new URLs this pass, only changed ones. Hashim submits them one at a time at https://search.brave.com/submit-url, most important first:
  1. https://elimenti.com/chicago-suburbs-web-design/
  2. https://elimenti.com/oak-brook-web-design/
  3. https://elimenti.com/hinsdale-web-design/
  4. https://elimenti.com/
  5. https://elimenti.com/car-show-websites/
  6. https://elimenti.com/faq/
  7. https://elimenti.com/contact/
  8. https://elimenti.com/research/western-suburbs-website-report-2026/
- **Google:** URL Inspection for the first three (`seo/todo-hashim.md` item 6) speeds up the recrawl. The sitemap dates already moved.

## Brave submissions, December 6

All 23 URLs still waiting from the December 4, December 5 and locations passes went into https://search.brave.com/submit-url, one at a time, from the built-in browser on Hashim's laptop. That's the 10 left over on December 4, the five December 5 trade pages plus `/industries/` (also on the December 4 list, so it went in once), and the eight above. They went in between about 10:45 and 11:12 p.m. Central (04:45 to 05:12 UTC, December 7).

How it ran: the form reloaded fresh for each URL. After typing, the Submit button stays disabled for about 8 seconds while the page runs its own check. It was clicked only once it was enabled. From the fourth URL on, a "Verifying you're a human being" step ran after the click and cleared by itself within a few seconds, with no input. Submissions were about 60 to 70 seconds apart. Every one showed "Success. Thank you for your submission." The form never stalled, unlike the two quick submissions on December 4.

Order submitted (new pages first):

1. https://elimenti.com/wedding-venue-websites/
2. https://elimenti.com/equestrian-websites/
3. https://elimenti.com/guides/construction-company-website-examples/
4. https://elimenti.com/fitness-websites/
5. https://elimenti.com/coffee-shop-websites/
6. https://elimenti.com/daycare-websites/
7. https://elimenti.com/food-truck-websites/
8. https://elimenti.com/art-gallery-websites/
9. https://elimenti.com/industries/
10. https://elimenti.com/chicago-suburbs-web-design/
11. https://elimenti.com/oak-brook-web-design/
12. https://elimenti.com/hinsdale-web-design/
13. https://elimenti.com/
14. https://elimenti.com/automotive-websites/
15. https://elimenti.com/med-spa-websites/
16. https://elimenti.com/landscape-design-websites/
17. https://elimenti.com/custom-home-builder-websites/
18. https://elimenti.com/interior-designer-websites/
19. https://elimenti.com/construction-company-websites/
20. https://elimenti.com/car-show-websites/
21. https://elimenti.com/faq/
22. https://elimenti.com/contact/
23. https://elimenti.com/research/western-suburbs-website-report-2026/

With the two from December 4 (`/car-detailing-websites/` and `/catering-websites/`), every new or changed URL from the December 4 and 5 passes has now been submitted to Brave. "Thank you" means Brave took the request, not that it has recrawled the page. Check at the December 19 review whether Brave shows the current titles. `seo/todo-hashim.md` item 6 used to say Brave got all the December 4 pages on December 4. That was wrong and is now fixed.

## For the December 19 check

- Google: the searches above again, plus "web design oakbrook terrace", "web design westmont il" and "web design la grange il" now that those towns have sections. Keep the 15-second spacing.
- Watch whether `/oak-brook-web-design/` comes back into the top 10 for the Oak Brook searches, and whether Google swaps the homepage for `/hinsdale-web-design/` on the Hinsdale searches.
- Run P34 to P38 in ChatGPT (logged out) and AI Mode along with P1 to P33.
- seodata: look up the towns the quota cut off (Burr Ridge, Western Springs, Clarendon Hills, Lombard, La Grange, Westmont, Oakbrook Terrace).
