# SEO pass, December 11, 2026: town pages outside Chicagoland

Branch `seo-national-dec-11`. Hashim's brief: start ranking for "web design [town]" and "web design near me" outside the Chicago suburbs, beginning with towns that are easy to win, and put most of the effort there before crowded markets.

## Next

1. **Brave:** submit the nine new URLs one at a time at https://search.brave.com/submit-url (list at the end).
2. **Google:** URL Inspection → Request indexing for `/areas/` and the eight town pages (`seo/todo-hashim.md` item 10).
3. **Check on January 8, 2027:** the Google searches in the table below, 15+ seconds apart. A new page from a young domain usually takes weeks to settle.
4. **Wave 3 (next chat):** Aspen, Vero Beach and Galena. Their OpenStreetMap downloads failed on December 11 (the mirror timed out for Aspen and Galena; Vero Beach's boundary returned 2 listings), so start by re-running `towns.py frame` for them. After that, the medium markets where a national agency's town page already ranks (Bozeman, Destin, Palm Springs) are the next step up in difficulty.

## What can and can't rank

- **No map pack outside Chicagoland.** Google's Business Profile guidance says a service area shouldn't reach past about two hours' drive from where the business is based. The target in these towns is the regular results below the map.
- **Doorway risk.** Google's spam policies name doorway abuse, including substantially similar pages built to rank for similar searches. Every page here has its own website checks and sourced local facts, and `overlap.py` puts the highest pair of new town pages at 8.5% shared five-word phrases (the site's highest pair is 12.0%).
- **No pages for New York, San Francisco and similar.** They won't rank for a young domain, and a thin page is exactly the doorway pattern. Hashim can overrule this; the reasoning is in the chat.

## Market research, December 11

**Search volume** (seodata.dev, US monthly, exact phrase "web design [town]"; both daily quotas used, 70 lookups). Below threshold: Aspen, Vail, Jackson Hole, Sun Valley, Ketchum, Telluride, Nantucket, Martha's Vineyard, the Hamptons, Sedona, Whitefish, Lake Geneva, Hilton Head, Carmel CA, 30A, Door County, Saratoga Springs, Key West, Steamboat Springs, Breckenridge, Westport CT, Lake Oswego, Fredericksburg TX, Sandpoint, Marco Island.

| Volume/mo | Towns |
|---|---|
| 880–1,300 | Charleston SC 1,300, Sarasota 1,000, Santa Barbara 880, Scottsdale 880 |
| 300–720 | Ann Arbor 720, Naples FL 480 (720 for "web design naples"), West Palm Beach 590, Bend 390, Boca Raton 390, Asheville 390, Missoula 390, Wilmington NC 390, Boulder 320 |
| 100–260 | Destin 260, Cape Cod 260, Savannah 210, Bozeman 210, Traverse City 210, St. Augustine 170, Prescott 170, Santa Fe 140, Flagstaff 140, Burlington VT 140, Park City 110, Palm Beach 110, Palm Springs 110 |
| 20–90 | Franklin TN 90, Vero Beach 90, Monterey 70, San Luis Obispo 70, St. George 50, Napa 50, Annapolis 50, Carmel IN 50, Princeton 50, Kalispell 50, Greenwich 40, Coeur d'Alene 40, Durango 30, Portsmouth NH 30, Newport RI 20, Jupiter 20 |

**Google, December 11.** Built-in browser on Hashim's laptop, 22 searches about 20 seconds apart, no "unusual traffic" check. "Out-of-town page" means another agency's town page.

| Search | What ranks | Read |
|---|---|---|
| web design new buffalo mi | 5 out-of-town pages (nwi-marketing, dunelandmedia, webact, oakharborwebdesigns, a project page), one local firm, Yelp | Very weak |
| web design saugatuck | A local firm, an About page, a Contact page, an out-of-town page, webact, the city's Facebook post | Very weak |
| web design lake geneva wi | Yelp, 4 out-of-town pages, 2 local firms, a Facebook post, an Indeed jobs page | Very weak |
| web design door county | An out-of-town page, a directory listing, About pages, a case study, Facebook | Weak |
| web design greenwich ct | Yelp, 4 out-of-town pages, 3 local firms | Weak |
| web design vero beach | Yelp, 3 out-of-town or generated pages, 3 local firms, LinkedIn | Weak |
| web design hilton head | 4 local firms (one listed three times), Yelp, an out-of-town page | Weak |
| web design aspen | 3 local studios, brand-name matches, Yelp, an out-of-town page | Weak to medium |
| web design park city | 3 local firms with 17 to 21 reviews hold #1, #2 and #8; out-of-town pages at #3, #5, #7 | Medium |
| web design napa | Local freelancers, Yelp, an out-of-town page | Medium |
| web design jackson hole | Local studios, a Webflow profile | Medium |
| web design bozeman, destin, palm springs | Local firms, exact-match domains, Thrive Agency's town page | Medium |
| web design savannah, santa fe, prescott, st augustine, franklin tn | Mostly local firms with 50 to 100+ reviews | Medium to hard |
| web design traverse city, cape cod, naples fl, palm beach | Established local firms throughout | Hard |

## Decisions

1. **Wave 1: Lake Geneva, New Buffalo and Harbor Country, Saugatuck and Douglas, Park City, Greenwich.** The weakest results among towns with a fit, plus the only measured volume among them (Park City 110, Greenwich 40). The three Michigan and Wisconsin towns are Chicago weekend towns: their customers are Chicago-area customers, which is the true, specific reason for the pages.
2. **A new study instead of Lighthouse.** The chamber directories the November study read now sit behind a Cloudflare bot check (HTTP 403 "Just a moment" from the shell, December 11, including Hinsdale's). OpenStreetMap works the same way in every town, so `seo/tools/research/towns.py` samples from it and runs `audit_pages.js` unchanged. Lighthouse took 65 seconds a run here and this machine's CPU benchmark (1,557) is well below the November runs (median 2,560), so scores wouldn't compare. The pages quote page checks only.
3. **Aggregates only.** The towns are small (21 to 47 sites loaded), so no site-level CSV is committed for them, unlike the western suburbs study. Names, URLs and the ID key stay in the private folder.
4. **Hand-written findings.** Each town page describes its own numbers in its own words; a shared template paragraph would have made the pages near-duplicates. `towns_pages.py --check` confirms every "N of M" in a town's findings is a pair the summary produces, and regenerates the `/areas/` table.
5. **Town areas stay out of the shared `areaServed`.** Each new page's Service node names its own area. The shared LocalBusiness block still says Chicagoland plus the United States.
6. **An `/areas/` hub** with the comparison table, linked from the footer on every page, gives the pages a browseable parent and a crawl path.

## What the checks found (December 11)

| Area | Loaded | Phone not tap-to-call | Copyright 2+ years old | No business markup | WordPress |
|---|---|---|---|---|---|
| Lake Geneva, WI | 39 of 49 | 13 of 29 | 2 of 22 | 32 of 39 | 15 of 39 |
| New Buffalo and Harbor Country, MI | 24 of 29 | 4 of 13 | 4 of 12 | 17 of 24 | 3 of 24 |
| Saugatuck and Douglas, MI | 21 of 23 | 7 of 18 | 1 of 14 | 19 of 21 | 9 of 21 |
| Park City, UT | 47 of 60 | 5 of 28 | 4 of 33 | 32 of 47 | 10 of 47 |
| Greenwich, CT | 37 of 44 | 5 of 24 | 4 of 21 | 32 of 37 | 8 of 37 |
| Western suburbs report (Nov.) | 122 of 150 | 17 of 89 | 7 of 85 | 76 of 122 | 60 of 122 |

Also quoted on the pages: Lake Geneva 7 of 46 with an HTTPS problem; Park City 16 of 47 homepages with no contact link and 3 of 31 contact links broken, Wix on 8 of 47; Greenwich 0 HTTPS problems, 3 of 21 copyright years five or more years old, 12 of 37 with no meta description; Saugatuck 8 of 21 with no meta description; Harbor Country Squarespace on 7 of 24.

## What changed

| Page | Change |
|---|---|
| `/lake-geneva-web-design/` | New. Visitors from Chicago and Milwaukee, the 1871 estates, the Shore Path, Walworth County's $1.05 billion 2025 tourism figure, the study, FAQ |
| `/new-buffalo-web-design/` | New. The eight towns, New Buffalo's Chicago history, Amtrak and I-94, **the Eastern/Central time gap** (label times "Eastern"), the study, FAQ |
| `/saugatuck-web-design/` | New. The art colony, summer population, galleries selling after visitors go home, the Douglas lumber tie to 1871 Chicago, the study, FAQ |
| `/park-city-web-design/` | New. Tourists outnumber residents, Park City Mountain and Deer Valley's growth, 2034 Olympics, **January without Sundance**, the study, FAQ |
| `/greenwich-web-design/` | New. Nine places and five ZIP codes (name the neighborhood), the New York standard, discreet project pages, the study, FAQ |
| `/areas/` | New hub: every location page, why each exists, the comparison table and the method |
| Footer, every page | "All areas" link in the Areas group |
| `/faq/`, `/contact/`, `/chicago-suburbs-web-design/` | Links to the new pages and `/areas/` |
| `seo/tools/build.py` | `NATIONAL` lastmod, `US_TOWN`, `AREA_PAGES`, six registry entries, footer link |
| `seo/tools/llms.py` | Areas section takes `/areas/` and every `*-web-design/` page |
| `seo/tools/overlap.py` | `--all` covers every page in `AREA_PAGES` |
| `seo/tools/research/towns.py`, `towns_pages.py` | New study pipeline and table generator |
| `seo/data/us-towns-2026-summary.json` | New, aggregates only |

## Facts checked in the browser, December 11

Every local fact on the new pages was opened in the built-in browser. No quote is over fifteen words.

- **Lake Geneva:** Wikipedia's Lake Geneva, Wisconsin (8,277 in 2020; 75 miles from Chicago, 40 from Milwaukee; Chicago estates after the 1871 fire; "Newport of the West") and Geneva Lake (public shore path, 21 to 26 miles, past the Schwinn, Swift, Wacker and Wrigley estates; the mail-jumping line is marked "citation needed" and wasn't used). TMJ4, July 1, 2026, citing Travel Wisconsin: Walworth County tourism impact $1.05 billion in 2025, the first year over $1 billion, on $807 million of visitor purchases.
- **Harbor Country:** Wikipedia's Harbor Country (eight towns in Berrien County), New Buffalo (1,708 in 2020; a Chicago getaway since the 19th century; tourism the primary industry; Four Winds opened August 2, 2007 with more than 2,000 jobs; Amtrak's Blue Water and Wolverine, three trains a day), Time in Michigan (Eastern except four Upper Peninsula counties) and Interstate 94 in Michigan (enters the state south of New Buffalo).
- **Saugatuck and Douglas:** Wikipedia's Saugatuck (865 in 2020; about 1,000 year-round and nearly 3,000 in summer; art colony since the late 1800s; more than a dozen galleries; hand-cranked chain ferry; weekend visitors from Chicago, Grand Rapids and Detroit) and Douglas (1,378 in 2020; local sawmills supplied lumber to rebuild Chicago after 1871). The Ox-Bow School of Art page returned 404 and wasn't used.
- **Park City:** Wikipedia's Park City (8,396 in 2020; tourists outnumber residents; $529.8 million a year to Utah in 2021 data, $80 million of it Sundance; both resorts expected at the 2034 Olympics), Park City Mountain Resort (largest lift-served resort in the US since joining Canyons) and Deer Valley (3 new lifts in 2024/25 and 7 in 2025/26; 4,300 acres as of 2026, from 2,026). KSL, March 28, 2025: Sundance moves to Boulder starting in 2027 after 40 years in Park City. sundance.org's page didn't render text, so KSL is the cited source.
- **Greenwich:** Wikipedia's Greenwich, Connecticut (63,518 in 2020; twice Manhattan's area; nine census places; separate postal names for Cos Cob, Old Greenwich and Riverside; draws residents with its taxes, schools and Manhattan). Greenwich Avenue has no Wikipedia article and isn't mentioned.

## Checks before merging

- `check.py` against a local server: all passed, 218 URLs, 74 indexable, 74 in the sitemap. Fewest inbound links: Greenwich (3), Park City (4).
- `schema_vocab_check.py`: 74 files, 0 problems. `llms.py --check`: up to date. `audit.py`: 0 problems. `towns_pages.py --check`: OK.
- `overlap.py`: new town pages share 2.9% to 8.5% of five-word phrases with each other and with Hinsdale.
- Screenshots at 375 and 1280 px of `/areas/` and the Lake Geneva findings: the table stacks into labeled blocks on phones; no sideways scrolling.
- OG cards generated for the six new pages only (`og.js` re-rendered 36 existing cards with pixel-level differences; those were restored).

## Wave 2, same day: Door County, Hilton Head and Bluffton, Napa Valley

Picked from the same research: weak results in Door County and Hilton Head, medium in Napa (local freelancers), and OpenStreetMap frames big enough to sample 60 sites each (130, 76 and 121 eligible).

| Area | Loaded | Phone not tap-to-call | Copyright 2+ years old | No business markup | WordPress |
|---|---|---|---|---|---|
| Door County, WI | 49 of 60 | 10 of 36 | 5 of 28 | 40 of 49 | 16 of 49 |
| Hilton Head Island and Bluffton, SC | 46 of 60 | 4 of 29 | 1 of 31 | 34 of 46 | 17 of 46 |
| Napa Valley, CA | 56 of 60 | 5 of 42 | 3 of 39 | 37 of 56 | 18 of 56 |

Also quoted: Door County 18 of 49 with no contact link and 3 of 31 contact links broken, 17 of 49 with no meta description; Hilton Head 8 of 54 with an HTTPS problem (about twice the western suburbs share) and 13 of 46 with no contact link; Napa 0 HTTPS problems, 7 of 56 with a tap-to-call link whose number isn't 10 or 11 digits (`towns_pages.py --check` now accepts that pair), 17 of 56 with no contact link.

**Facts checked in the browser:**

- **Door County:** Wikipedia's Door County (30,066 in 2020; 44th in Wisconsin by population, 8th by tourism impact, over $600 million in 2023; 298 miles of shoreline; six state parks; ten historic lighthouses still lit; Chicago tourists by train and steamboat; about 1.9 million visitors by 1995; Fish Creek, Ephraim, Egg Harbor, Baileys Harbor, Sister Bay and Washington Island named on the page).
- **Hilton Head and Bluffton:** Wikipedia's Hilton Head Island (37,661 in 2020, up to 150,000 in summer; 12 miles of beach; 2.5 million visitors a year; the RBC Heritage at Harbour Town; about 70% of the island, including most tourist areas, inside gated communities; 20 miles from Savannah, 95 from Charleston) and Bluffton (27,716 in 2020, up more than 120% since 2010; Old Town on the May River bluff; Buckwalter to the northwest). "Every April" for the Heritage wasn't on the page and was cut.
- **Napa Valley:** Visit Napa Valley's 2025 study release (3.8 million visitors spent $2.2 billion; $2.8 billion impact; about one job in seven; day-trippers 62% of visitors, overnight guests 88% of spending); Wikipedia's Napa Valley AVA (established 1981; 475 wineries in the infobox); Tom Wark, Fermentation, March 2, 2010 (the 1990 Winery Definition Ordinance kept newer wineries from opening tours and tastings to the public; "by appointment only" signs).

**Overlap.** The first drafts shared up to 13.7% of five-word phrases with each other (the lede, the client-work sentence and the method link were word for word). After rewriting those per page, the highest pair among all eight town pages is 8.7%.

## Brave submissions (Hashim, one at a time)

1. https://elimenti.com/areas/
2. https://elimenti.com/lake-geneva-web-design/
3. https://elimenti.com/new-buffalo-web-design/
4. https://elimenti.com/saugatuck-web-design/
5. https://elimenti.com/park-city-web-design/
6. https://elimenti.com/greenwich-web-design/
7. https://elimenti.com/door-county-web-design/
8. https://elimenti.com/hilton-head-web-design/
9. https://elimenti.com/napa-web-design/
