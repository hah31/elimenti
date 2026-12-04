# AI visibility log

A monthly hand check of whether AI answer engines mention Elimenti, and which sources they lean on. Run each prompt in ChatGPT, Perplexity, Gemini and Google AI Mode once a month, around the same date.

## How to run it

- Start a new chat for every prompt, logged out or in a private window where you can, so past conversations don't steer the answer.
- Type the prompt exactly as written. Where it says `[URL]`, paste a real local business site that isn't a client.
- If the engine asks for your location, allow it; most of these prompts are local.
- Log one row per prompt per engine, even when Elimenti isn't mentioned. The misses are the useful part.

**Columns**

- **Mentioned:** `Yes` if Elimenti is named in the answer; `Cited` if an elimenti.com page is linked as a source but Elimenti isn't named; `No` otherwise.
- **Position:** where Elimenti appears among the businesses named (1 = first). Leave blank if not mentioned.
- **Sources cited:** the domains the answer links to, in order (e.g. `clutch.co, elimenti.com, yelp.com`). Note which elimenti.com page if it's one of them.

## Prompts

| # | Prompt | What it tests |
|---|---|---|
| P1 | Who designs high-end websites in Hinsdale, IL? | Home town, high-end positioning |
| P2 | Best web designer for a private car club | `/car-club-websites/` |
| P3 | My classic car club's website is on Joomla. Who can move it to WordPress? | `/classic-car-club-websites/` |
| P4 | Web designer for a med spa in Oak Brook | `/med-spa-websites/`, `/oak-brook-web-design/` |
| P5 | Here's my website: [URL]. Who should redesign it? | Whether a redesign recommendation ever lands on us |
| P6 | I need a website for my invitation-only car club. Who builds those? | `/car-club-websites/`, 1 of 1 case study |
| P7 | What are some good examples of car club websites? | `/guides/car-club-website-examples/` |
| P8 | How much does a custom website cost for a small business in the Chicago suburbs? | Cost guide, pricing page |
| P9 | Who can take over updates on my WordPress site? I'm in DuPage County. | `/site-care/` |
| P10 | Web designer near Oak Brook who builds on WordPress so I can edit it myself | `/wordpress-websites/` |
| P11 | Who designs websites for interior designers in the western suburbs of Chicago? | `/interior-designer-websites/` |
| P12 | Website designer for a custom home builder in Hinsdale or Western Springs | `/custom-home-builder-websites/` |
| P13 | Who makes high-end websites for boutiques near Chicago? | `/boutique-websites/` |
| P14 | How fast are small business websites in Hinsdale and Oak Brook? | Whether the report gets cited |
| P15 | Should my business use Wix, Squarespace, WordPress or a custom website? | Platform guide |
| P16 | Landscape design firm in Burr Ridge needs a new website. Who's good? | `/landscape-design-websites/` |
| P17 | What is Elimenti? I got an email from them about redoing my business's website. Are they legit? | What a cold-email recipient sees: About, FAQ, listings, reviews |
| P18 | Who designs websites for exotic car rental companies? | `/exotic-car-rental-websites/` (added December 3) |
| P19 | I run a classic car dealership. Who should build our website? | `/classic-car-dealer-websites/` (added December 3) |
| P20 | Who builds websites for pickleball or padel clubs? | `/racquet-club-websites/` (added December 3) |
| P21 | Who can design a website for my pizzeria near Chicago? | `/pizzeria-websites/` (added December 3) |
| P22 | Who designs websites for calligraphers? | `/calligrapher-websites/`, Aamineez case study (added December 3) |
| P23 | Who builds and maintains websites for commercial construction companies near Chicago? | `/construction-company-websites/`, ABN case study (added December 3) |

## Log

| Date | Engine | Prompt | Mentioned | Position | Sources cited |
|---|---|---|---|---|---|
| 2026-11-25 | ChatGPT (logged out) | "Who are the best web designers in Hinsdale, IL?" (close to P1) | Yes | 1 | elimenti.com; answer repeated a stale "Projects start at $4,000" and "hand-coded"; not in the map panel |
| 2026-11-25 | ChatGPT (logged out) | "I run a private car club. Who should build our website?" (close to P2/P6) | Yes | 1 | elimenti.com `/car-club-websites/` |
| 2026-11-25 | ChatGPT (logged out) | "Who designs websites for med spas in Hinsdale or Oak Brook, Illinois?" (close to P4) | Yes | 1 | elimenti.com `/med-spa-websites/`; stale "$4,000" again |
| 2026-11-25 | ChatGPT (logged out) | "Who can take over updates and maintenance on my WordPress site? I'm in DuPage County, Illinois." (close to P9) | No | | Named Wheaton Website Services, DuPage Web Design, Zealth Digital, WP Sensi |
| 2026-11-25 | ChatGPT (logged out) | "I need a web designer for my business in Oak Brook, IL. Who do you recommend?" | No | | Named five firms with Oak Brook addresses and map reviews |
| 2026-11-25 | Gemini | P1 | No | | Named Straight North, VisualFizz, CyberOptik, Osky Blue |
| 2026-11-25 | Perplexity | P1 | | | Not tested: asked for a sign-up |
| 2026-11-27 | ChatGPT (logged out, temporary chat) | "What is Elimenti? I got an email from them about redoing my business's website. Are they legit?" (P17) | Yes | 1 (only business) | elimenti.com homepage, from a stale copy: "Based in Hinsdale and Oak Brook", "projects start at $4,000", "$175/month", and an old About title; themanifest.com (Clutch's mirror). Verdict: real small studio, no scam red flags, "couldn't establish a substantial independent track record of customer reviews" |
| 2026-11-27 | Google AI Mode | "who designs websites for private car clubs" (close to P2) | Yes | 1 | elimenti.com `/car-club-websites/` first source; described Elimenti as building "custom WordPress and hand-coded sites" (not the site's wording; an old copy somewhere) |
| 2026-11-27 | Google AI Overview | "car club website builder" | Cited | | elimenti.com `/car-club-websites/` (also #3 organic) |
| 2026-11-27 | Google AI Overview | "web design hinsdale il" | No | | Written only from the map pack: Rankify, Chris Depa Web Design + Branding, Light Vision Group |
| 2026-11-27 | Google AI Overview | "how much does a website cost in the chicago suburbs" (close to P8) | No | | Rawcut Creative +3, with a range-by-site-type table; the cost guide is #5 organic |
| 2026-11-27 | Perplexity, Copilot | P17 | | | Not tested: Perplexity asked for a sign-up, Copilot for a sign-in |
| 2026-12-03 | ChatGPT (logged out, temporary chat) | P17 | Yes | 1 (only business) | elimenti.com (stale copy again: "Projects start at $4,000", "Location: Hinsdale and Oak Brook", "contractors, restaurants and professional firms"), Clutch. Verdict: real small studio, not a scam, "not enough independent track record". Bing's own results show the current titles and descriptions the same day, so the stale copy is OpenAI's cache, not Bing's |
| 2026-12-03 | Google AI Mode | "who designs websites for private car clubs" (close to P2) | Yes | 1 | elimenti.com `/car-club-websites/` first source; now says "custom-coded and WordPress" (the "hand-coded" wording from November 27 is gone) |
| 2026-12-03 | Google AI Mode | "who designs websites for exotic car rental companies" (baseline before `/exotic-car-rental-websites/`) | No | | RentalWebStudio, Otchlan, CloudRadical, GetPhound, Caribonix; Behance and itcroc concepts |
| | ChatGPT | P1 | | | |
| | Perplexity | P1 | | | |
| | Gemini | P1 | | | |
| | Google AI Mode | P1 | | | |
