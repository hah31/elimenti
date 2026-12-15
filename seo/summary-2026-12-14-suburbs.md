# SEO pass, December 14, 2026: the western suburbs

Branch `claude/seo-western-suburbs-dec-14`. Hashim's brief: improve the Chicago-suburb pages so they rank higher, without changing the homepage much or the pages people elsewhere in the US see. He was away, so every call below was made without him.

## What Google showed on December 14

Built-in browser on Hashim's laptop, desktop Google, searches about a minute apart, no "unusual traffic" check. Google set the location from the query ("Naperville, IL · Choose area" on the Naperville search).

| Search | Elimenti | Since December 5 | Who ranks |
|---|---|---|---|
| web design naperville | Not on page 1 (no page existed) | Same | Map: LislDesign, Blackbird Digital, Naper Design. Organic: Blackbird, Yelp, Straight North, Haines Creative, then four out-of-town town pages (Weblinx, Tip the Scales, webdesign309, pzmeer) |
| web design hinsdale il | `/hinsdale-web-design/` about #15 (page 2). Not in the AI Overview | Homepage was #7 and the AI Overview named Elimenti | hinsdalewebdesign.com, Yelp, visualwebsite, Weblinx, a Facebook page, Tip the Scales, and two new Hinsdale pages from out-of-town firms (webconsultant247, blueoakweb). The AI Overview is built from map listings again (Rankify, Hinsdale Web Design, Chicago Small Business Web Design, Chris Depa, AdverGroup) |
| web design oak brook il | Not in the top 8; Yelp's snippet names Elimenti | Same | AdverGroup, then out-of-town pages (visualwebsite, visionfriendly, Weblinx, webconsultant247, Tip the Scales), Yelp, Facebook |
| web design lombard il | Not in the top 8 (the page is indexed) | Page new December 10 | Weblinx, Yelp, visionfriendly, plego, Thumbtack, webconsultant247, blueinkweb, neurdesigns |
| web design western springs il | Not in the top 8; Yelp's snippet lists Elimenti first ("3.4 mi") | Same | webact, Yelp, holicky, ariaserv ("$89/month"), DRVN, a business association listing, MJM, Facebook |
| web design burr ridge il | Not in the top 9 | Same | Yelp twice, secondcity, A&B Consulting, visualwebsite, plego, ariaserv, holicky, rizkad |
| web design la grange il | Not in the top 8 | Same | visionfriendly, Yelp, Chris Depa (La Grange Park), Toptal, two printers, MapQuest |
| web design clarendon hills il | Not in the top 8; Yelp's snippet names Elimenti | Same | Yelp twice, webact, ariaserv, DRVN, Indeed, Weblinx, blueoakweb's Hinsdale page |
| web design downers grove il | Not in the top 9; Yelp's snippet names Elimenti | Same | secondcity, Yelp twice, inova, Tip the Scales, Simply Works, divine-growth, Facebook, Zion Creative |

**The read.** Same as December 5, only clearer: Google ranks a page about the town, and the hub's town sections ranked for none of them. In every small town, most of page 1 is other agencies' copy-paste town pages that rank on URL and title alone. The homepage dropped out of the Hinsdale results after the December 10 homepage rewrite, and Google now picks `/hinsdale-web-design/` for that search, so the Hinsdale page is the one to strengthen.

**Search volume** (seodata.dev, US monthly, December 14; 45 lookups). The Naperville cluster is the only suburban demand with a measurable figure: "web design naperville", "naperville web design", "website design naperville il", "web developer naperville" and their variants share 320 a month (CPC about $10, competition 0.06), and "website development services naperville" adds 70. Outside the western suburbs: Evanston 260, Schaumburg 70, Elgin 70. Below the tool's threshold: Burr Ridge, Western Springs, Clarendon Hills, Lombard, La Grange, Westmont, Oakbrook Terrace, "oakbrook", Lisle, Willowbrook, Darien, Bolingbrook, St. Charles, Geneva, Arlington Heights, Orland Park, Winnetka, Lake Forest, Highland Park, Barrington, Wilmette, Northbrook, Glenview, Oak Lawn, Tinley Park, Palatine, Hoffman Estates, every Hinsdale and Oak Brook variant, and "chicago suburbs web design".

## Decisions

1. **Town pages for Naperville, Downers Grove, La Grange and Western Springs.** The December 5 pass named the fact that would flip Naperville to a page: its own numbers. `towns.py`, built on December 11 for the towns outside Chicagoland, now produces them for any town, so each new page has its own website checks plus local facts opened at the source, which is the bar `CLAUDE.md` sets. The small towns qualify for the same reason: weak results that a real page can beat, and close to home.
2. **No pages for Burr Ridge or Clarendon Hills.** OpenStreetMap has only 10 and 8 independent businesses with a website inside them, too few to report. Their hub sections got new sourced facts instead (Burr Ridge began as Harvester, where International Harvester tested the Farmall; Clarendon Hills incorporated in 1923 to avoid being annexed by Hinsdale).
3. **No Evanston, Schaumburg or Elgin pages.** They have volume but sit outside the western suburbs Elimenti serves, with no client or connection there. Evanston (260 a month) is the strongest candidate if Hashim wants the North Shore.
4. **The homepage changed only in link targets.** Four town links in "Do you work outside Hinsdale?" now go to the new pages instead of hub anchors; the visible text is identical. National pages changed only in the footer, which is generated, plus one link each on the ABN and Burdi case studies.
5. **The suburbs table lives on the hub, not on `/areas/`.** `/areas/` is the national page, and its table is unchanged.
6. **The hub keeps every old anchor.** Each town with a page has an `id` on its line in "Towns with their own page" (`#naperville`, `#la-grange` and so on), so old links still land on it.

## What the checks found (December 14 in Chicago, December 15 UTC)

Same method as the December 11 towns: every business mapped in OpenStreetMap inside the municipal boundary with a website, chains and public bodies removed, one entry per website, 60 at random where more qualified. The seven suburbs ran together, so a website mapped in two of them counted as a chain.

| Town | Mapped with a website | Eligible | Loaded | Phone not tap-to-call | Copyright 2+ years old | No business markup | No contact link | WordPress |
|---|---|---|---|---|---|---|---|---|
| Naperville | 1,409 | 569 (60 sampled) | 48 of 60 | 6 of 38 | 6 of 39 | 31 of 48 | 10 of 48 | 25 of 48 |
| Downers Grove | 171 | 57 | 46 of 57 | 10 of 37 | 3 of 26 (all 5+ years) | 35 of 46 | 8 of 46 | 20 of 46 |
| Lombard | 139 | 41 | 29 of 41 | 3 of 16 | 4 of 18 | 21 of 29 | 13 of 29 | 5 of 29 |
| La Grange | 122 | 40 | 33 of 40 | 7 of 25 | 6 of 23 | 25 of 33 | 11 of 33 | 15 of 33 |
| Western Springs | 38 | 19 | 17 of 19 | 6 of 13 | 4 of 12 | 8 of 17 | 5 of 17 | 7 of 17 |
| Burr Ridge (not published) | 29 | 10 | 7 of 10 | 1 of 4 | 1 of 4 | 3 of 7 | 0 of 7 | 3 of 7 |
| Clarendon Hills (not published) | 18 | 8 | 8 of 8 | 3 of 6 | 1 of 6 | 4 of 8 | 2 of 8 | 4 of 8 |
| Western suburbs report (Nov.) | | 150 | 122 of 150 | 17 of 89 | 7 of 85 | 76 of 122 | | 60 of 122 |

Also quoted on the pages: Naperville 15 of 48 with no meta description and 5 of 53 with an HTTPS problem; Downers Grove 11 of 46 with no meta description; Lombard 4 of 34 with an HTTPS problem; La Grange 4 of 38 with an HTTPS problem; Western Springs 9 of 17 with business markup and none of 17 with a mobile layout problem. `towns_pages.py --check` confirms every "N of M" on the five pages.

## What changed

| Page | Change |
|---|---|
| `/naperville-web-design/` | New. Fourth-largest city in Illinois, second in the state for retail sales (the mayor citing Melaniphy & Associates' 2023 report), downtown and the Riverwalk, Block 59 replacing a big-box center (its first openings were Shake Shack, The Cheesecake Factory and Stan's Donuts), Ogden and the shopping centers, the I-88 offices; what each kind of business needs; the checks; an honest section on comparing Naperville's own design firms; FAQ; sources |
| `/downers-grove-web-design/` | New. 300+ downtown businesses around the Main Street station (23-minute express), the Tivoli, the monthly downtown events; Dover and Univar's headquarters and the firms that serve them; one of the highest teardown rates in the Chicago area; the checks; FAQ for business-to-business firms and builders; sources |
| `/la-grange-web-design/` | New. 300+ organizations in the business association, Restaurant Week (February 18 to March 1, 2027), the Holiday Walk, the first Sweets Stroll, the 80th Pet Parade; what an events-driven downtown needs from a site; the checks; FAQ; sources |
| `/western-springs-web-design/` | New. A village of regulars (43.9% of households with children), the 112-foot stone water tower (museum since 1970, National Register 1981) at 914 Hillgrove, the station at 914 Burlington, the Theatre since 1929, the business association's events on the Tower Green; the checks, with a small-sample warning; FAQ; sources |
| `/chicago-suburbs-web-design/` | "Towns with their own page" now lists seven, each with its anchor; long sections for the towns that got pages replaced by those lines; new facts for Burr Ridge and Clarendon Hills; the generated town table (`#website-checks`); the November study section now points to it |
| `/hinsdale-web-design/` | New "Hinsdale's calendar sends people downtown" section from the Hinsdale Chamber's own pages (farmers market since 1977 on Chicago Avenue, Uniquely Thursdays in Burlington Park, the Wine Walk at about 1,000 people, the Christmas Walk billed as the 60th); the Burdi winter car show photo on Hinsdale Avenue; an FAQ on event pages; nearby links to the new pages |
| `/lombard-web-design/` | Its own website checks (13 of 29 homepages with no contact link); Naperville in the nearby links |
| `/oak-brook-web-design/` | Nearby links to Downers Grove, Lombard and Naperville |
| `/areas/` | The Chicago suburbs list names the four new pages; the national table is unchanged |
| `/`, `/contact/`, four industry pages | Town links now point at the new pages; text unchanged |
| `/work/abn-construction-group/`, `/work/burdi-clothing/` | One line each linking to the Lombard and Hinsdale pages |
| Footer, every page | Areas: Chicago suburbs, Hinsdale, Oak Brook, Naperville, Downers Grove, Lombard, La Grange, Western Springs, All areas (Burr Ridge's anchor dropped) |
| `seo/tools/build.py` | `SUBURBS` lastmod, four registry entries, `AREA_PAGES`, footer |
| `seo/tools/research/towns.py` | Seven suburb entries; one selector per Overpass query on the area, with retries on partial results and a per-selector cache; `admin_level` filter; malformed URLs excluded; `OVERPASS_URL` override |
| `seo/tools/research/towns_pages.py` | The hub's suburbs table (`SUBURB_PAGES`), and the numbers check covers the suburb pages |
| `seo/data/us-towns-2026-summary.json`, `seo/data/README.md` | Seven suburbs added (aggregates only); the December 11 towns are byte-for-byte unchanged |
| `CLAUDE.md` | The rule for western suburbs pages |

## Facts checked at the source, December 14

Every local fact on the new and changed pages was opened at its source that day, in the shell or the built-in browser; nothing came from search snippets or memory. No quote is over fifteen words.

- **Naperville:** Wikipedia (149,540 in 2020; fourth-largest city in Illinois; Freedom Commons, Springbrook Prairie Pavilion and the Ogden corridor; over 11 dealerships; Riverwalk Fine Art Fair since 1984; Duly Health and Care's 16 locations; districts 203 and 204; the Technology and Research Corridor), each with a citation on the page except the population rank, which follows from the cited figure. NCTV17 on the 2024 State of the Real Estate and on the Block 59 ribbon cutting. The Downtown Naperville Alliance homepage now says "over 150" stores and spas and no longer gives a restaurant count, so the page says "plus the restaurants". The City's Riverwalk page. Wikipedia's Route 59 station (busiest of 236 outlying stations, October 2025; on the Aurora border). Not used: Wikipedia's "only large Illinois city with only one hospital", which carries no citation of its own.
- **Downers Grove:** the Downtown Downers Grove Management Corporation's business page (300+ businesses; 23-minute express; an event a month; a monthly calendar to about 2,100 people; the domain blocks the shell, so it was read in the browser). Wikipedia (50,248 in 2020; between I-88 and I-55, I-355 on the western edge; headquarters and regional offices; teardown rate; three Metra stops; the Tivoli first in DuPage County with talking pictures) and the Tivoli's own article (opened Christmas Day 1928). Advocate Aurora Health, named in the same Wikipedia sentence, was left out because its headquarters couldn't be confirmed as current from the page's sources.
- **La Grange:** Wikipedia (16,321 in 2020; about 13 miles from the Loop; two Metra stations). The La Grange Business Association's homepage, Restaurant Week, Holiday Walk and Sweets Stroll pages. The Pet Parade's own site (80th parade, May 30, 2026; Cossitt Avenue and La Grange Road; thousands of spectators and participants), which answers the shell with HTTP 406 and was read in the browser. Not used: Wikipedia's 1990s downtown revival ("citation needed") and its Frank Lloyd Wright and historic district lines, which carry no citation.
- **Western Springs:** Wikipedia (13,629 and 43.9% of households with children in 2020; the water tower, cited to the Library of Congress and the Chicago Tribune; the Theatre since 1929). Wikipedia's Western Springs station (914 Burlington Avenue). The business association's events page (Gathering on the Green on the Tower Green, 914 Hillgrove; Jammin' in July; Harvest Fest; Small Business Saturday; Winter Wonderland). Not used: the dry-town history, which has no citation.
- **Hinsdale:** the Hinsdale Chamber's events, farmers market, Uniquely Thursdays, Wine Walk and Christmas Walk pages (the farmers market and Uniquely Thursdays pages already show 2027 dates).
- **Burr Ridge and Clarendon Hills:** Wikipedia, read in the browser (Burr Ridge: Harvester and the Farmall, the 1961 rename, five corporate parks, Ambriance, median age 53.3 and 31.3% 65 or older; Clarendon Hills: laid out like Olmsted's Riverside, incorporated in 1923 to avoid annexation by Hinsdale, cited).

## Checks before merging

- `check.py` against a local server: all passed, 225 URLs crawled, 81 indexable, 81 in the sitemap. Fewest inbound links: Greenwich and Hilton Head (3), Napa (4).
- Official Schema Markup Validator: 0 errors and 0 warnings on every location page, the four new ones included, before it returned HTTP 405 (as on November 27 and December 10). `schema_vocab_check.py`: 81 files, 0 problems.
- `llms.py --check`: up to date (81 pages). `towns_pages.py --check`: OK. `audit.py`: 0 problems.
- `overlap.py`: the new pages share at most 6.8% of their five-word phrases with any other page (Naperville and Lake Geneva); the first La Grange draft shared 9.2% with Naperville and was rewritten. The site's highest pair is still 12.0%.
- Screenshots at 375 and 1280 px of the hub, the four new pages, Hinsdale and Lombard: existing styles, no sideways scrolling, the table stacks on phones.
- OG cards generated for the four new pages only; the cards `og.js` re-rendered with pixel-level differences were restored.

## After merging

- **IndexNow** runs on the merge and tells Bing about every changed page (the footer changed, so that's every page).
- **Brave:** submit the new and most-changed URLs one at a time at https://search.brave.com/submit-url, about a minute apart:
  1. https://elimenti.com/naperville-web-design/
  2. https://elimenti.com/downers-grove-web-design/
  3. https://elimenti.com/la-grange-web-design/
  4. https://elimenti.com/western-springs-web-design/
  5. https://elimenti.com/chicago-suburbs-web-design/
  6. https://elimenti.com/hinsdale-web-design/
  7. https://elimenti.com/lombard-web-design/
- **Google (optional, faster):** URL Inspection → Request indexing for the same seven.
- **Check on January 8, 2027,** with the December 11 towns: the nine searches above, plus "web design naperville il" and "naperville web design". New pages on a young domain take weeks to settle.

## Not done, and why

- **The map pack.** Every suburb search showed one, and the Hinsdale AI Overview is built from it again. A verified Google Business Profile with reviews (`seo/todo-hashim.md` item 1) is still the biggest lever for "near me" and town searches, and no page change substitutes for it.
- **Search Console.** Still not readable from the browser's Google account (todo item 5), so positions come from live searches.
- **Oak Brook** got links, not new sections: it has no client work to show, and its facts were rechecked on December 5.
