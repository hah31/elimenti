# Western suburbs website study, 2026: data

Raw and aggregate data behind `/research/western-suburbs-website-report-2026/`. Collected 2026-11-04 with the scripts in `seo/tools/research/`.

## Privacy: why there are no names or URLs here

This repository is public, and so is the `elimenti.pages.dev` copy of it. The brief was to never name or shame an individual business, so nothing committed here identifies one:

- Every site has a random ID (`s` + 8 hex characters), derived from a hash of its domain and a fixed seed.
- No business names, URLs, page titles, phone numbers or email addresses are stored. Phone and contact checks are kept as true/false results.
- The key that maps IDs to businesses (`key.csv`) and the raw member list (`members.json`) were delivered privately to the owner and are **never** to be committed.

## Files

| File | What it is |
|---|---|
| `sample-frame.json` | How 759 directory listings became a sample of 150: the count left after each rule, the rules themselves, the random seed and the exclusion reasons by count. |
| `western-suburbs-2026-sites.csv` | One row per sampled site, pseudonymous (columns below). |
| `western-suburbs-2026-summary.json` | Every aggregate the report quotes. Each number on the report page, the guides and the town pages comes from this file. |

Other files sit here. `contractor-licenses-2026-summary.json` is the contractor license number study and `squarespace-chicago-2026-summary.json` the local Squarespace check (their own sections below). `us-towns-2026-summary.json` holds the town pages' website checks. `contractor-homepages-2026-12-15.json`, `landscaper-homepages-2026-12-16.json` and `caterer-homepages-2026-12-16.json` hold the totals behind the tables in the three example guides (totals only, for the same reason: no per-site rows).

The aggregate table offered for download on the site is `research/western-suburbs-website-report-2026/western-suburbs-2026-findings.csv`.

## Columns in `western-suburbs-2026-sites.csv`

| Column | Meaning |
|---|---|
| `id` | Pseudonymous site ID |
| `town`, `area` | Listed town; area group used in the report (Hinsdale / Oak Brook and Oakbrook Terrace / Neighboring suburbs) |
| `directory` | Which chamber directory the listing came from |
| `sector` | Broad sector from the directory category |
| `page_loaded` | The homepage loaded in the phone test (not a bot check, error page or failed connection) |
| `blocked_by_bot_check` | The site showed a bot check instead of the page |
| `platform` | Builder fingerprint found in the page code, or "No builder detected" |
| `lh_runs_ok` | Successful Lighthouse runs (of 3) that returned the page with a success status |
| `lh_benchmark_index` | Lighthouse's CPU benchmark for the machine at the time of the run (median of the site's runs); a check that the test machine wasn't overloaded |
| `lh_performance`, `lh_accessibility`, `lh_best_practices`, `lh_seo` | Lighthouse 13.6.0 mobile category scores, 0 to 100, median of the runs |
| `lcp_s`, `fcp_s`, `tbt_ms`, `cls` | Lab metrics: largest and first contentful paint (seconds), total blocking time (ms), cumulative layout shift |
| `page_weight_kb` | Total bytes downloaded by the homepage, in KB |
| `tap_targets_ok`, `meta_description_ok` | Lighthouse `target-size` and `meta-description` audits passed |
| `https_status` | `works`, `broken` (TLS or certificate failure), `downgrades` (HTTPS sends visitors to plain HTTP) or `unknown` (couldn't be checked) |
| `viewport_tag`, `scrolls_sideways`, `small_text_share` | Mobile layout checks at 390 x 844: a viewport tag, sideways scrolling, share of visible text under 12px |
| `phone_shown`, `tel_links`, `phone_not_tappable`, `phone_partly_tappable`, `tel_link_malformed` | A phone number in the homepage text; number of tap-to-call links; a number shown with no tap-to-call link at all; some shown numbers not linked; a tap-to-call link whose number isn't 10 or 11 digits |
| `email_link`, `contact_link`, `contact_link_broken`, `form_on_homepage` | Contact routes on the homepage, and whether the contact link loads |
| `copyright_year` | Newest year next to a copyright mark or word, footer first |
| `structured_data`, `local_business_markup` | Any JSON-LD; LocalBusiness or one of its subtypes |

Blank cells mean the check couldn't run for that site (it didn't load, or Lighthouse couldn't measure it).

## Reproducing

```
python3 seo/tools/research/directory.py PRIVATE_DIR        # read both directories
python3 seo/tools/research/select_sample.py PRIVATE_DIR    # needs PRIVATE_DIR/exclusions.json (name review)
LH_MODULES=... node seo/tools/research/audit_lighthouse.mjs PRIVATE_DIR/sample.json PRIVATE_DIR/lh_a.jsonl
node seo/tools/research/audit_pages.js PRIVATE_DIR/sample.json PRIVATE_DIR/pages_v2.jsonl
python3 seo/tools/research/analyze.py PRIVATE_DIR
python3 seo/tools/research/report_page.py
python3 seo/tools/build.py                                 # head, schema, nav and footer of the report page
python3 seo/tools/llms.py
node seo/tools/research/summary_pdf.js
```

All requests went through the session's HTTPS proxy. Lighthouse ran two at a time on a 4-core machine, except for a few minutes when three overlapped; the CPU benchmark index is in the site-level CSV, and its range is in the summary.

## Town website checks, 2026 (`us-towns-2026-summary.json`)

Behind the town pages outside Chicagoland, the western suburbs pages added December 14 (Naperville, Downers Grove, La Grange, Western Springs, and Lombard's checks), the table on `/areas/` and the suburbs table on `/chicago-suburbs-web-design/`. Collected 2026-12-11 with `seo/tools/research/towns.py`: businesses with a website mapped in OpenStreetMap inside each area's municipal boundaries (Overpass API), chains, franchises, public bodies and nonprofits removed, one entry per website, up to 60 per area at random. Homepages went through `audit_pages.js` unchanged and the same definitions as `analyze.py`. No Lighthouse: scores depend on the test machine's CPU and wouldn't compare with the November runs. Only aggregates are committed (the samples are small); the samples, keys and raw OpenStreetMap results stay private.

```
python3 seo/tools/research/towns.py frame PRIVATE_DIR KEY [KEY ...]
node seo/tools/research/audit_pages.js PRIVATE_DIR/KEY.sample.json PRIVATE_DIR/KEY.pages.jsonl
python3 seo/tools/research/towns.py analyze PRIVATE_DIR KEY [KEY ...]
python3 seo/tools/research/towns_pages.py
```

**Western suburbs, December 14, 2026** (the evening of December 14 in Chicago, so the file records `2026-12-15`, the UTC date). Seven suburbs went through the same pipeline in one run (`naperville lombard western-springs burr-ridge la-grange clarendon-hills downers-grove`), so a website mapped in two of them counts as a chain. Pass the same keys to `frame` and `analyze`: `analyze` re-runs the frame, and a different key set can change which domains count as shared and so which 60 Naperville sites are drawn. Changes made that day, none of which alter the December 11 towns' results:

- The Overpass mirror timed out on the one-query union for Naperville (1,409 mapped listings with a website), so `overpass()` now sends one selector at a time on the municipality's area, with a short server timeout, retries on a `runtime error` remark (a timed-out query still answers 200 with partial results) and caches each selector's result in `PRIVATE_DIR/KEY.partN.json` so a failed run resumes. `OVERPASS_URL` overrides the mirror.
- A fourth value in `TOWNS` limits a match to municipal boundaries (`admin_level` 8): "Clarendon Hills" also names a neighbourhood boundary elsewhere.
- A website address with a space in it is excluded as malformed (one in Burr Ridge); `audit_pages.js` stops on it otherwise.
- Burr Ridge (10 sampled, 7 loaded) and Clarendon Hills (8 sampled, all loaded) are in the summary file but too small to publish; `towns_pages.py` leaves them out of the hub's table.
- Node needs `NODE_PATH` pointing at a global Playwright install in this workspace (`/opt/npm-tools/node_modules`).

`audit_pages.js` needs `NODE_PATH` pointing at a Playwright install. The public Overpass mirrors time out under load; `towns.py` retries.

## Local Squarespace check, 2026 (`squarespace-chicago-2026-summary.json`)

Behind the findings on `/squarespace-designer-chicago/`. Collected December 24, 2026 with `seo/tools/research/squarespace_sites.py`: every independent business mapped in OpenStreetMap with a website in Chicago, DuPage County and 33 western Cook County suburbs, using the same exclusions as `towns.py` (chains, franchises, public bodies and most nonprofits), one entry per website. Totals only. The site list and the saved pages name businesses, stay in a private folder and are **never** to be committed.

| Key | Meaning |
|---|---|
| `frame` | Listings with a website, how many were left out and why, and how many websites were opened |
| `loaded`, `loaded_but_rate_limited` | Websites that answered with a page, plus those that only said "too many requests" (the second figure) |
| `squarespace`, `by_area` | How many of those run on Squarespace, from the marker it puts in every page. When the reply was "too many requests", from the server's name or the domain pointing at one of Squarespace's website addresses. Squarespace's "Website Expired" pages answer 404, so they're in neither figure |
| `address_check` | How well the address lookup did on sites whose platform was already known: Squarespace sites it found, and other sites it wrongly flagged |
| `all`, `chicago`, `suburbs` | Figures from the homepages that could be read. `of` is the base for each one; `suburbs` is DuPage and western Cook together |
| `title_is_only_the_name` | The page title is exactly the site title set in Squarespace, with nothing added. Some of those site titles already include a town or a trade |
| `no_local_business_code` | No LocalBusiness markup in the page, or one of the narrower types listed in `analyze.py` |
| `phone_not_tappable_of_shown` | Of homepages with a phone number in the text, those with no tap-to-call link and no phone button in Squarespace's mobile information bar |
| `version_7_0` | The site runs on version 7.0 |
| `unchanged_12_months` | Squarespace's own last-changed date is more than a year before the check |
| `default_icon` | Squarespace's default cube as the browser icon, or no icon |
| `local_business_code_with_street_address`, `..._without_street_address` | Whether that markup is there, split by whether a street address is filled in under Business Information |

Checks behind it: 62 of the homepages were also loaded in a real browser at phone size. The description reading matched on all 62, and so did tap-to-call on every site that showed a number; whether a number shows at all differed on one. Sites with a site status on their Squarespace account (two lapsed domains had been taken over for spam) were left out of the homepage figures. It's a count of what's mapped, not a random sample. `homepages_read` is lower than the Squarespace count because Squarespace limits repeat visits and some homepages couldn't be read.

## Contractor license number study, 2026 (`contractor-licenses-2026-summary.json`)

Totals behind `/research/contractor-license-number-study/`. Licenses downloaded December 23 and 24, 2026, websites read December 24, 2026. Totals only: no names, sites, phone numbers or license numbers, and no trade cell under 50 websites. The per-site records and the match between licenses and websites were given privately to the owner and are **never** to be committed.

**Where the licenses come from.** California: CSLB data portal, license master. Florida: DBPR construction and electrical extracts. Illinois: data.illinois.gov `pzzh-kp68`, roofing contractors. Oregon: data.oregon.gov `g77e-6bhs`. Texas: TDLR air conditioning and electrical contractor lists. Washington: data.wa.gov `m8qx-ubtq`. Active licenses only. Listings: Overture Maps places, release 2026-12-16.0.

| Key | Meaning |
|---|---|
| `states.XX.frame` | Matched websites, then what was set aside (chains and shared sites, other lines of business), what was in scope and how many were drawn |
| `websites_used` | Read, and showing the firm's phone number, or its town or ZIP code together with its name, so the site is very likely the firm's own |
| `own_number`, `other_number`, `no_number_in_text` | The firm's current number; a license-style number that isn't it; neither |
| `browser_check` | No-number sites opened at random in a real browser with text recognition on the screenshots, and how many had a number after all |
| `no_number_estimate_pct`, `margin` | `no_number_in_text` lowered by the state's browser-check rate, with a 95% margin that covers both samples. This is the figure the page uses |
| Percentages | Stored to three decimals so the page rounds each one once, from the exact counts. The CSV gives one decimal, so 29.5 there can be 29% on the page (29.486) |
| `all.no_number_estimate_weighted_pct` | The six states' figures weighted by each state's `in_scope` count. Quote this one for all six together, not the pooled `all.no_number_estimate_pct` |
| `says_licensed_no_number_pct` | Sites that say "licensed" with no number, lowered the same way |
| `says_bonded` | Sites using the word "bonded" anywhere. A count of the word, not of violations |
| `trades`, `license_age` | Same estimate by trade and by years since the license was first issued (California, Oregon and Washington publish the date for every license) |
| `addresses` | What was at each listed website address, before any site was left out. "Gone" means no DNS record on two public resolvers |
| `platforms`, `basics` | Read from the homepage's code, for the websites used |

The scripts are in `seo/tools/research/licenses/`, in this order: `frame_phone.py` and `frame_name.py` (match licenses to listings), `sample.py`, `crawl.py`, `retry.py`, `again.py` (sites the first try missed), `merge.py`, `name_on_site.py`, `pick.py`, `browser_check.py`, `ocr.py`, then `summary.py`. The Overture extracts, the license downloads, and two short lists of matches judged by eye aren't in the repo. They read and write a private work folder named in `LICENSE_STUDY_DIR`. After a new summary: `license_study_page.py` (page and CSV), `license_study_chart.js` (the PNG), then `build.py`.

## Homepages, boutiques and web design firms, December 24, 2026

Three sets of totals behind the high-end guide, the boutique page and the two hiring guides. Totals only. The lists of sites, the screenshots and the hand labels name businesses, so they were never committed.

**`high-end-homepages-2026-12-24.json`** (`/guides/what-makes-a-website-look-high-end/`). The AD100 published December 2, 2026; the 57 US restaurants with two or three stars in the 2026 Michelin guides, from Wikipedia's lists (five had no homepage of their own or couldn't be read); and random draws of architects and interior designers and of restaurants from OpenStreetMap in 20 metro areas (`osm_frame.py`). `high_end/measure.js` loads each homepage and counts; `high_end/analyze.py` leaves out blocked, blank, parked and taken-over pages and prints the totals. A typeface counts when it sets at least 3% of the text, a size at 1%. `ad100_platforms` is a floor: 33 showed no builder's marker.

**`boutique-homepages-2026-12-24.json`** (`/boutique-websites/`). 160 independent clothing shops drawn from OpenStreetMap (`shop=clothes` or `shop=boutique`, no brand tag), opened at phone and desktop size. `boutiques/analyze.py` prints it. `spam` is addresses that now open a gambling or sports streaming page. `no_dns` had no address at Google's public resolver. Text only, so hours inside a picture are missed; the first-screen count was checked against every screenshot.

**`web-design-firms-2026-12-24.json`** (`/guides/how-long-does-a-website-take/`, `/guides/questions-to-ask-a-web-designer/`). `firms/list_firms.py` reads the city lists and `firms/crawl.py` reads up to ten pages per firm; `firms/analyze.py` prints the totals from the hand-checked lists. Keyword searches found the statements about time, price and ownership, and each one was read before it counted. A price is the firm's own starting price, range or package for a website, not a general "websites cost" article. `weeks` are the medians of the short and long ends. The shares that say something are floors and the share that says nothing is a ceiling, because a firm may say more on a page the crawl didn't open: `second_look` is a recheck of 40 silent firms, 3 of which had a statement the first pass missed.

The pictures: `high_end/demo.html` and `demo_shots.js` make the seven-step example, `boutiques/phone_demo.html` the two phone screens. Both businesses are fictional.

## `original-pages-2026-12-30.json`: four pages rebuilt on our own counts

Behind `/custom-websites/`, `/site-care/`, `/interior-designer-websites/` and `/guides/med-spa-website-cost/`. Scripts: `seo/tools/research/original_pages/`. Totals only; the working folder names businesses and is never committed.

- **Designers:** each AD100 studio's homepage, portfolio page, up to three project pages and up to seven contact or about pages, in a real browser (`designers.js`, `designers.py`). A form counts when it asks for an email and has a message or project box; every form was checked by hand and one false match was taken out. Studios with no email and no form found (11) are left out of the contact counts, because the page may not have loaded. "Page per project" is a floor for the same reason. A random sample of other designers was drawn too and thrown away: the directory category was too mixed.
- **Med spas:** random draw (seed 20261230) from Overture Maps. Pages come from each site's own sitemap, leaving out posts, tags, products, events, policies, gallery entries, translated copies and slugs of eight words or more. Some non-pages still slip through, so copy says "about 30". A site counts only if its homepage uses med spa words. Sites with no sitemap are left out, so very small sites may be undercounted.
- **WordPress updates:** stable versions first tagged in 2026 on plugins.svn.wordpress.org, leaving out betas and patches to old branches. Checked against the published changelogs of two plugins (both matched).
- **Local WordPress sites:** random draw, one homepage each. Versions come from the generator tag or the site feed. The median of 79 covers only free plugins whose files load on the homepage, so it's a floor.
- **Build test:** the concept homepage rebuilt in the block editor and in Elementor (`build_test_*`), all served through one small local server that compresses text the same way. Same photos and fonts; layouts are close, not identical.

## One-time WordPress jobs, December 30, 2026 (`one-time-wordpress-2026-12-30.json`)

Totals behind `/one-time-wordpress-fixes/`. Totals only: the work folders hold forum usernames and agency names, so they stay out of the repo.

**`help_requests`.** Every question started from September 1 to December 30, 2026 in WordPress.org's "Fixing WordPress" forum. `one_time/forum_list.py` lists them and `one_time/forum_posts.py` saves the first post of each. Each post was read and given one main complaint. `label_check` is a second, separate reading of 50 of them. `started_after` covers only the 80 posts that say what happened just before. People who ask there looked for free help themselves, so it shows what they get stuck on, not how often each thing breaks across all WordPress sites. Another firm published a similar count (419 requests) on December 24, 2026, so don't call this one the first.

**`agencies`.** US agencies on WP Engine's public partner directory. `one_time/agencies.py` reads the directory, then each agency's homepage and up to eight pages about support, fixes, prices or services; 37 of the 292 sites refused or couldn't be read. The four `say_`/`sell_` counts were made by reading those pages, and a passing mention was enough. They're floors, because a firm may take one-off work and not say so. `say_both` is the overlap of the two counts above it. `budget_size` is the size the directory shows for each agency; one shows none.

## Custom home builder website study, December 31, 2026 (`custom-home-builders-2026-summary.json`)

Totals behind `/research/custom-home-builder-website-study/`, and the percentages in the kitchen table test on `/custom-home-builder-websites/`. Totals only: the working folder names businesses, so it's **never** committed. The per-site scores were given privately to the owner.

**The 16 questions.** 40 published lists of what to ask a home builder (`checklists.sources` has every title and link), 469 questions, each sorted by subject. The 16 subjects that at least 11 lists ask about are in `questions`; `checklists` there is how many of the 40 ask. A second reading of 130 of the sorted questions agreed on 126.

**The builders.** Overture Maps places, release 2026-12-16.0. `funnel` goes from listings to websites to the 4,880 kept. A site counts when its own title, description or main heading says it builds custom homes and it isn't another trade, a national builder or a directory. 1,154 doubtful ones were read one at a time.

| Key | Meaning |
|---|---|
| `questions.X.found_pct` | Sites where the written rule found an answer, before any correction |
| `questions.X.share_pct` | The figure the pages use. For cost and build time, every match was read and the wrong ones dropped; then every site that mentioned money or months and hadn't matched was read again, which added 83 prices and 101 build times (`second_pass`). For the rest, 40 matches and 40 non-matches were read without knowing what the rule had said, every one of the 177 disagreements was ruled on against the definition printed on the page (`pipeline/corrections.py` has each ruling and its reason), and share = found × right/40 + not found × missed/40 (`checked`). `margin` is the 95% margin that sample size gives |
| `extra` | Two follow-ups: a warranty with its length, and what happens when something needs fixing |
| `score` | Questions answered per site, from the rules. `counts[i]` is how many sites answer exactly i; `pct_below[i]` is the share that answer fewer than i, which the test uses. The rules miss some answers and overcount others; `mean_after_corrections` is what the average would be with those fixed |
| `combined` | `neither_pct` is no price and no build time. The "2%" on the study page is `all_six_confirmed` plus `one_short_that_qualify`, over 4,880. `none_of_six_found_pct` is too high: 22 of 100 silent sites, read one at a time, had something, so say "about four in ten" |
| `price`, `time` | What the sites that answer say. Medians of the low and high ends. `other_kinds` are sites with dollar amounts that don't answer the question: homes for sale, budget menus in a form, a national average |
| `faq` | Sites with a questions page against sites without. A pattern, not a cause |
| `forum` | Houzz "Building a Home" threads started 2024 to 2026. Usernames and threads stay out of the repo |
| `project_pages` | Pages about one finished house. `none` is no size, no year and no architect |
| `filler_text` | Sites with a template's "lorem ipsum" in the text we saved, and how many still showed it to a visitor when reopened in a browser (`pipeline/visible.py`). A second run got 156, so the page says "about 150" |
| `gambling_spam` | Homepages with gambling links or text. 18 matched a wide pattern, each was read, 13 were real; `hidden_from_visitors` is how many of the 12 still infected keep it out of sight |
| `first_screen` | 400 random homepages opened in a browser and labeled from the pictures; 347 could be used |
| `states` | States with 60 or more builders. `margin` is the 95% margin on `neither_pct` |

**Limits.** Text only: an answer inside a video, PDF or picture is missed. 1,464 sites turned the reader away. It isn't a random sample of builders, because builders with no website or no map listing aren't in it. The rules measure whether a site says something, not whether it's a good answer.

The scripts are in `seo/tools/research/home_builders/pipeline/`, numbered in order; they read and write a private folder named in `BUILDER_STUDY_DIR`. The list of national builders left out isn't in the repo. After a new summary, run `study_page.py` (page and CSV), `test_block.py` (the test), `pictures.py` (the PNGs), then `build.py`.

## Contractor website study, December 31, 2026 (`contractor-websites-2026-summary.json`)

How current 38,918 contractors' websites are, and how many addresses they've pulled building permits at since their newest job. Published at `/research/contractor-website-study/`; the service page, the contractor guide and ABN's case study quote it. Totals only. The working files name businesses, so they never go in the repo.

| Field | What it means |
|---|---|
| `sample` | 80,000 random addresses out of 385,126 (Overture Maps, chains, directories and closed firms left out), how many loaded, how many are a contractor's own website (`contractor.py`), how many run WordPress, and how many of those share dates. |
| `newest_job` | Age of the newest entry in the website's job list. Only sites with three or more real dated jobs. Months are counted back from December 31, 2026. |
| `job_lists_left_out` | Lists of three or more dated entries that weren't jobs: kinds of work ("Kitchens", "Commercial") or placeholders. `realjobs.py` has the rules. Lists of numbered jobs ("Project 1", "Project 2") do count: they're real jobs nobody named. Leaving them out moves no published share by more than a point, and takes the newest-job median from 16.6 months to 15.9 and the permit median from nine addresses to eight. |
| `newest_job_years_pct` | Share of those sites by age in whole years; 10 means ten or more. |
| `newest_photo` | Age of the newest picture in the media library, for every WordPress site that shares it. |
| `one_delivery` | Of sites whose first job is over a year old and that list 100 jobs or fewer: how many added every job within 60 days of the first. |
| `made_up_jobs` | A job counts as made up if the same name with the same date is on three or more unrelated websites, or the name is filler Latin. `only_made_up_jobs` was then read by eye and each page opened. |
| `job_pages` | Up to four of the newest real jobs per site. `says_how_long_pct` is corrected for wrong matches found by reading; `names_the_date_it_had_to_be_ready_for` was counted by reading. |
| `permits` | Contractors matched by exact name to a permit file, in the same state within 60 km, from all 385,126 addresses and not only the sample. `stale` is everyone whose newest job is over two years old, still pulling permits or not. Counts are different addresses permitted after the newest job. Files that stop in 2025 (Honolulu, Kansas City) are left out. `stale_and_permit_in_2026` is for reference only: its zero under `none` is true by definition, so don't quote it. |
| `permit_match` | How many permits and places, and how often the phone or ZIP on a permit agrees with the website's listing where the permits carry one. The matches with a stale list were read one by one; the ones taken out are counted here and named only in the private folder. |
| `punch_list` | Homepage checks. The main block comes from the page code of all 38,918; `browser` comes from a phone browser on 532 random ones, because scripts add phone links the code doesn't show. |
| `by_trade` | Same measures by map category. Job ages are left out below 30 sites. |

**Scripts**, in `seo/tools/research/contractors/`:

- `pipeline/`: `listings.py`, `frame.py`, `crawl2.py`, `clean.py`, `permits_a.py` to `permits_c.py`, `match.py`, `near.py`, `gap3.py`, `pick2.py`, `projpages.py`, `facts2.py`, `realjobs.py`, `pagefacts.py`, `punch.py`, `browse.js`, `final.py`, in that order. They expect a private working folder.
- `study_page.py` writes the study's page and CSV. `street.py` draws the street on the service page, and `street_png.js` makes the reprintable picture.
- `finder_places.mjs` writes the place list and source links on `/construction-company-websites/` from `PLACES` in `assets/js/job-finder.js`. `finder_check.mjs` searches all 20 permit files for a common word; run it if a lookup is reported broken, and about twice a year.
- `job_page_shot.js` retakes the numbered picture of ABN's Nutella Café page.
