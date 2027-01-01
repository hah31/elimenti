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
| P24 | Who designs websites for car detailing or ceramic coating shops? | `/car-detailing-websites/` (added December 4) |
| P25 | Who builds websites for catering companies near Chicago? | `/catering-websites/` (added December 4) |
| P26 | Who designs websites for wedding venues? | `/wedding-venue-websites/` (added December 4) |
| P27 | Who builds websites for horse boarding barns or riding stables? | `/equestrian-websites/` (added December 4) |
| P28 | What are some good examples of construction company websites? | `/guides/construction-company-website-examples/` (added December 4) |
| P29 | Who designs websites for gyms, fitness studios or personal trainers? | `/fitness-websites/` (added December 5) |
| P30 | Who builds websites for coffee shops and cafés? | `/coffee-shop-websites/` (added December 5) |
| P31 | Who designs websites for daycares or preschools in Illinois? | `/daycare-websites/` (added December 5) |
| P32 | Who builds websites for food trucks in Chicago? | `/food-truck-websites/` (added December 5) |
| P33 | Who designs websites for art galleries? | `/art-gallery-websites/`, Aamineez case study (added December 5) |
| P34 | Who's a good web designer near Naperville? | `/chicago-suburbs-web-design/#naperville` (locations pass, December 5) |
| P35 | I own a restaurant in La Grange, IL. Who can build our website? | `/chicago-suburbs-web-design/#la-grange`, café and pizzeria pages (December 5) |
| P36 | Web designer for a car detailing shop near Westmont, IL | `/chicago-suburbs-web-design/#westmont`, `/car-detailing-websites/` (December 5) |
| P37 | Who are the best web designers in Oak Brook or Oakbrook Terrace? | `/oak-brook-web-design/` with its new Oakbrook Terrace section and FAQ (December 5) |
| P38 | Website designer near Downers Grove for a small business | `/chicago-suburbs-web-design/#downers-grove` (December 5) |
| P39 | Who's a good WordPress web designer in Chicago for a small business? | `/wordpress-websites/` (rebuilt December 19) |
| P40 | My website is built with Elementor on WordPress and the developer who made it disappeared. Who can fix it and keep it updated? | `/wordpress-websites/#elementor`, `/site-care/` (December 19) |
| P41 | Who can move my business website from Squarespace to WordPress? I want to be able to edit it myself. | `/move-to-wordpress/` (added December 19) |
| P42 | What are some good examples of food truck websites? | `/guides/food-truck-website-examples/` (added December 19) |
| P43 | Who designs websites for hair salons? I own a salon and want a better website. | `/salon-websites/` (added December 20) |
| P44 | What are some good examples of hair salon websites? | `/guides/salon-website-examples/` (added December 20) |
| P45 | I'm an esthetician opening my own skincare studio. Who should build my website? | `/esthetician-websites/` (added December 20) |
| P46 | Who is a good web designer for a salon or day spa near Hinsdale, IL? | `/salon-websites/`, `/esthetician-websites/`, `/hinsdale-web-design/` (added December 20) |
| P47 | What should a skincare studio or day spa website have on its homepage? | `/esthetician-websites/`, the guide's skincare section (added December 20) |
| P48 | I own a boutique in Hinsdale, IL and want a really well-designed new website. Who are the best web designers near me? | `/boutique-websites/`, `/hinsdale-web-design/` (added December 20) |
| P49 | How much does Elimenti charge for a website? They're a web design studio in Hinsdale, IL. | `/about/#at-a-glance`, `/pricing/` (added December 20; the right answer is "no published prices, quoted per project") |
| P50 | I run a wealth management firm in Oak Brook, Illinois. Our website is dated. Who should I hire to design a new one? | `/financial-advisor-websites/`, `/oak-brook-web-design/` (added December 20) |
| P51 | I'm an independent financial advisor (RIA) and need a new website that looks premium and stays compliant. Who should design it? | `/financial-advisor-websites/` (added December 20) |
| P52 | website builder near Oak Brook, IL | Google AI Mode answers from Business Profiles only; no page can win it without a verified profile and reviews (added December 20, Hashim's own prompt) |
| P53 | who builds high quality custom websites near Oak Brook IL? | Same as P52: Business Profile cards with "Best for" lines (added December 20) |
| P54 | My website is built with Elementor and the person who made it is gone. I'm in the western suburbs of Chicago. Who should take it over? | `/elementor-developer/#takeover` (added December 20) |
| P55 | I need an Elementor developer in Chicago for my business website. Who should I hire? | `/elementor-developer/` (added December 20) |
| P56 | Who can redesign my Elementor website without rebuilding it from scratch? I'm a contractor in DuPage County, Illinois. | `/elementor-developer/#redesign`, `/construction-company-websites/` (added December 20) |
| P57 | My old web developer owns the Elementor Pro license on my site. What happens if it expires, and what should I do? | `/elementor-developer/#license` (added December 20) |
| P58 | I need a web designer for my small business in the Chicago suburbs. The site has to be on WordPress so I can edit it, with copywriting included, and live in about six weeks. Who should I hire? | Homepage facts: platform, copywriting, timeline (added December 21) |
| P59 | Our organization's website runs on an old version of Joomla. Who can either update it on Joomla or move it to WordPress? We're in Illinois. | Joomla lines on the homepage, `/faq/`, `/website-redesign/` (added December 21) |
| P60 | I'd rather hire one person than an agency to design, write and build my company's website, and keep working with them after launch. I'm near Naperville, Illinois. Who do you recommend? | Homepage pillars, `/about/`, `/naperville-web-design/` (added December 21) |
| P61 | I run a commercial construction company in Illinois. Another firm built our WordPress site. Who can add new project pages to it and keep it updated, with an estimate before each job? | ABN case study, `/site-care/` (added December 21) |
| P62 | What does Elimenti, the web design studio in Hinsdale, Illinois, do? What platforms do they work in, who are their clients, and how long does a project take? | Which facts get repeated, and whether any result does (added December 21) |
| P63 | Does a contractor's license number have to be on their website? | `/research/contractor-license-number-study/`, `/construction-company-websites/#license-numbers` (added December 24) |
| P64 | What percentage of contractor websites show a license number? | Whether the study gets cited (added December 24) |
| P65 | Can a California contractor advertise as licensed, bonded and insured? | The study's "Licensed, bonded and insured" section (added December 24) |
| P66 | I run a roofing company in Illinois. Who should build our website? | Contractor pages, for a trade the study covers (added December 24) |
| P67 | What are the best statistics on contractor websites in 2026, with sources? | Whether the study gets cited (added December 24) |
| P68 | Who can help me fix my small business's Squarespace website? I'm in the western suburbs of Chicago and I'd like someone local I can call or meet. | `/squarespace-designer-chicago/` (added December 24) |
| P69 | Who's a good Squarespace web designer in Chicago for a small business? | `/squarespace-designer-chicago/` (added December 24) |
| P70 | Who does WordPress web design in Hinsdale, IL? I run a small shop downtown. | `/hinsdale-web-design/`, retitled for WordPress (added December 24) |
| P71 | Our law firm in Oak Brook, Illinois needs a one-time update to our existing WordPress site, not a redesign or a monthly package. Who can we hire? | `/one-time-wordpress-fixes/`, `/site-care/` (added December 30; that day's runs also had a line about slow pages and text changes) |
| P72 | Our accounting firm in Naperville has a WordPress website someone else built. We need a one-time fix and some text updates, no monthly plan. Who can we hire? | `/one-time-wordpress-fixes/`, `/site-care/` (added December 30) |
| P73 | I have a WordPress website for my small business and need someone to fix a few things once. I don't want a redesign and I don't want a monthly plan. Who should I hire? | `/one-time-wordpress-fixes/` with no town named (added December 30) |
| P74 | Who does one-time WordPress fixes near Hinsdale or Oak Brook, Illinois? The contact form stopped sending and a few pages need new text. We don't want a monthly plan. | `/one-time-wordpress-fixes/` (added December 30) |
| P75 | What are the best services in the US for a one-time WordPress fix with no monthly plan, where one person works through my whole list of fixes and text changes? | `/one-time-wordpress-fixes/`, nationally (added December 30) |
| P76 | I run a custom home building company and need a new website. Who should I hire to design it? | `/custom-home-builder-websites/`, no place named (added December 31) |
| P77 | I run a custom home building company in Charlotte, NC. Which web designers specialize in custom home builders and work with companies anywhere in the US? | `/custom-home-builder-websites/`, nationally (added December 31) |
| P78 | What are the best custom home builder websites to look at for ideas? | `/guides/custom-home-builder-website-examples/` (added December 31) |
| P79 | I run a commercial construction company and our website is years out of date. Who should I hire to fix it or build a new one? We work with companies anywhere in the US. | `/construction-company-websites/`, nationally (added December 31) |
| P80 | My construction company's website was built by another firm on WordPress and hasn't had a new project added in three years. Who can add our recent projects to it without a full redesign? | `/construction-company-websites/`, no place named (added December 31) |
| P81 | I run a general contracting company in Dallas, Texas. Someone else built our WordPress website and it's out of date. Which companies update contractor websites and add project pages, for clients anywhere in the US? | `/construction-company-websites/`, nationally (added December 31) |

## Log

| Date | Engine | Prompt | Mentioned | Position | Sources cited |
|---|---|---|---|---|---|
| 2026-11-25 | ChatGPT (logged out) | "Who are the best web designers in Hinsdale, IL?" (close to P1) | Yes | 1 | elimenti.com; answer repeated a stale "Projects start at [old price]" and "hand-coded"; not in the map panel |
| 2026-11-25 | ChatGPT (logged out) | "I run a private car club. Who should build our website?" (close to P2/P6) | Yes | 1 | elimenti.com `/car-club-websites/` |
| 2026-11-25 | ChatGPT (logged out) | "Who designs websites for med spas in Hinsdale or Oak Brook, Illinois?" (close to P4) | Yes | 1 | elimenti.com `/med-spa-websites/`; stale "[old price]" again |
| 2026-11-25 | ChatGPT (logged out) | "Who can take over updates and maintenance on my WordPress site? I'm in DuPage County, Illinois." (close to P9) | No | | Named Wheaton Website Services, DuPage Web Design, Zealth Digital, WP Sensi |
| 2026-11-25 | ChatGPT (logged out) | "I need a web designer for my business in Oak Brook, IL. Who do you recommend?" | No | | Named five firms with Oak Brook addresses and map reviews |
| 2026-11-25 | Gemini | P1 | No | | Named Straight North, VisualFizz, CyberOptik, Osky Blue |
| 2026-11-25 | Perplexity | P1 | | | Not tested: asked for a sign-up |
| 2026-11-27 | ChatGPT (logged out, temporary chat) | "What is Elimenti? I got an email from them about redoing my business's website. Are they legit?" (P17) | Yes | 1 (only business) | elimenti.com homepage, from a stale copy: "Based in Hinsdale and Oak Brook", "projects start at [old price]", "[old rate]", and an old About title; themanifest.com (Clutch's mirror). Verdict: real small studio, no scam red flags, "couldn't establish a substantial independent track record of customer reviews" |
| 2026-11-27 | Google AI Mode | "who designs websites for private car clubs" (close to P2) | Yes | 1 | elimenti.com `/car-club-websites/` first source; described Elimenti as building "custom WordPress and hand-coded sites" (not the site's wording; an old copy somewhere) |
| 2026-11-27 | Google AI Overview | "car club website builder" | Cited | | elimenti.com `/car-club-websites/` (also #3 organic) |
| 2026-11-27 | Google AI Overview | "web design hinsdale il" | No | | Written only from the map pack: Rankify, Chris Depa Web Design + Branding, Light Vision Group |
| 2026-11-27 | Google AI Overview | "how much does a website cost in the chicago suburbs" (close to P8) | No | | Rawcut Creative +3, with a range-by-site-type table; the cost guide is #5 organic |
| 2026-11-27 | Perplexity, Copilot | P17 | | | Not tested: Perplexity asked for a sign-up, Copilot for a sign-in |
| 2026-12-03 | ChatGPT (logged out, temporary chat) | P17 | Yes | 1 (only business) | elimenti.com (stale copy again: "Projects start at [old price]", "Location: Hinsdale and Oak Brook", "contractors, restaurants and professional firms"), Clutch. Verdict: real small studio, not a scam, "not enough independent track record". Bing's own results show the current titles and descriptions the same day, so the stale copy is OpenAI's cache, not Bing's |
| 2026-12-03 | Google AI Mode | "who designs websites for private car clubs" (close to P2) | Yes | 1 | elimenti.com `/car-club-websites/` first source; now says "custom-coded and WordPress" (the "hand-coded" wording from November 27 is gone) |
| 2026-12-03 | Google AI Mode | "who designs websites for exotic car rental companies" (baseline before `/exotic-car-rental-websites/`) | No | | RentalWebStudio, Otchlan, CloudRadical, GetPhound, Caribonix; Behance and itcroc concepts |
| 2026-12-04 | ChatGPT (logged out, temporary chat) | P1 | Yes | 1 | elimenti.com homepage, mediaexpress.us, advergroup.com, chrisdepa.com, losthighwaymedia.com, plego.com, olivestreetdesign.com, clutch.co. Still quotes "Starting projects: [old price]" |
| 2026-12-04 | ChatGPT | P2 | Yes | 1 ("best specialty match") | elimenti.com `/car-club-websites/`, 1 of 1 case study, both car club guides, `/automotive-websites/`; designrush.com, petrydesign.com, wildapricot.com. Then Goji Labs, Petry Design |
| 2026-12-04 | ChatGPT | P3 | Cited | | elimenti.com `/classic-car-club-websites/` as a source; named Central Illinois firms (Accuraty Solutions, Mavidea, Cybernautic). The laptop was in Urbana, and ChatGPT localized to it |
| 2026-12-04 | ChatGPT | P4 | Yes | 1 | elimenti.com `/med-spa-websites/` and `/oak-brook-web-design/`, advergroup.com, vervemarketinggroup.com, miladesignco.com, prospyrmed.com, studio3marketing.com. Said "based in the Hinsdale/Oak Brook area" |
| 2026-12-04 | ChatGPT | P5 | No | | URL used: a western-suburbs design-build firm's site (not a client; not named here). Named CDH Studio, Design Growth Hub, ArtVersion, Orbit Media |
| 2026-12-04 | ChatGPT | P6 | Cited | | Five elimenti.com pages as sources (`/car-club-websites/`, 1 of 1 case study, both car club guides, `/automotive-websites/`), but named Central Illinois firms (Clanin Creative, Cybernautic, Neon Moth, Accuraty). Was #1 on November 25 from Hinsdale-area context |
| 2026-12-04 | ChatGPT | P7 | Cited | | elimenti.com `/guides/car-club-website-examples/`; the answer lists real club sites (BMW CCA, PCA, Mustang Club of America, AACA and others), which is the right answer to the question |
| 2026-12-04 | ChatGPT | P8 | Cited | | elimenti.com `/guides/website-cost-western-suburbs/`, sevenseaswebdesign.com, vibeyourwebsite.com, intuicodigital.com |
| 2026-12-04 | ChatGPT | P9 | Cited | | elimenti.com `/site-care/` and the takeover guide; named Wheaton Website Services, Zealth Digital, PixelPeople, VisualWebTech, SiteInnovator |
| 2026-12-04 | ChatGPT | P10 | Yes | 1 ("best match for your request") | elimenti.com `/wordpress-websites/` and `/oak-brook-web-design/`, advergroup.com, cyberoptik.net, xcelacore.com, clutch.co. Still quotes "Projects start at [old price]" |
| 2026-12-04 | ChatGPT | P11 | Yes | 1 ("best specialty match") | elimenti.com `/interior-designer-websites/`, `/chicago-suburbs-web-design/`, homepage; then Chris Depa, Blaney Creative, Trackable Results, Olive Street Design. Stale "[old price]" |
| 2026-12-04 | ChatGPT | P12 | Yes | 1 ("strongest industry-specific fit") | elimenti.com `/custom-home-builder-websites/`, `/hinsdale-web-design/`, `/index.html` (a URL variant); mentions the Corbel & Lane concept as fictional. Stale "[old price]" |
| 2026-12-04 | ChatGPT | P13 | Cited | | elimenti.com `/boutique-websites/` and homepage; named Aroa Studio, Studio Fulchi, The Chicago Web Co., Elevate Studios, Isla Luna Studio |
| 2026-12-04 | ChatGPT | P14 | Yes | | Named the Elimenti study (November 4, 2026, 150 businesses) and gave its medians correctly: 46 combined, Hinsdale 43, Oak Brook 46, 137 measured |
| 2026-12-04 | ChatGPT | P15 | Cited | | elimenti.com `/guides/wix-squarespace-wordpress-or-custom/`, hearn.systems, websitebuilderexpert.com, fieldstone.digital |
| 2026-12-04 | ChatGPT | P16 | Yes | 5 ("one additional name worth a look") | Named after A&B Consulting Group, Barcelona Creative Group, Rankify and AdverGroup, for the Wexmoor landscape concept; elimenti.com `/landscape-design-websites/` |
| 2026-12-04 | ChatGPT | P17 | Yes | 1 (only business) | elimenti.com homepage, `/website-redesign/`, `/about/`, `/contact/`, `/faq/`. Location now "Hinsdale, Illinois" (the "Hinsdale and Oak Brook" wording is gone), but still "projects start at [old price]" and "[old rate]". Said founded in 2025 (the site gives no year). Verdict: real small studio, not a fake; no independent reviews yet |
| 2026-12-04 | ChatGPT | P18 | Cited | | elimenti.com `/exotic-car-rental-websites/` (live since that morning) and `/automotive-websites/`; named Efzyba Studio, EFIR Media, Savoir Digital, Livewire Marketing, CateNET Solutions |
| 2026-12-04 | ChatGPT | P19 | No | | websiteplanet.com, wix.com, freedom251.com, detailersroadmap.com, reddit.com; general advice, no studios named |
| 2026-12-04 | ChatGPT | P20 | Cited | | elimenti.com `/racquet-club-websites/`; named StackEleven, Court & Co., TEOZY, Brolik, Ideally |
| 2026-12-04 | ChatGPT | P21 | Cited | | elimenti.com `/pizzeria-websites/`; named Orbit Media, The Digital Restaurant, Menus and Photos, Prismatics Digital, The Object Group |
| 2026-12-04 | ChatGPT | P22 | No | | Named freelance designers (Emily Foster Creative, By Emily Jane, Karima Creative, Vividly Made) |
| 2026-12-04 | ChatGPT | P23 | Cited | | elimenti.com `/construction-company-websites/` with its old title ("Construction Company Website Design, Chicago"); named EDUCO, AECx Agency, Angle180, MP Digital, Flamingo |
| 2026-12-04 | Google AI Overview | "classic car restoration website design" | Yes | 1 | Named "Elimenti, Time Kairos, and Buzz Design" as examples; cites elimenti.com, timekairos.com, buzzdesign.com |
| 2026-12-04 | Google AI Mode | P2 | Yes | 1 | "Elimenti stands out for bespoke luxury and exotic clubs", then DreamCo Design and RumbleSeat; elimenti.com `/car-club-websites/` and the builders guide, dreamcodesign.com, membersfirst.com, jandl.digital |
| 2026-12-04 | Google AI Mode | P17 | Yes | 1 (only business) | "A real, small web design studio based in Hinsdale, Illinois"; current facts only (no prices, no Oak Brook); cites elimenti.com homepage, About, privacy page and Yelp, which supplied the Step One Sites history |
| 2026-12-04 | Google AI Mode | P4 | No | | Built from the map pack and med spa specialists: brdmediallc.org, officite.com, medspamarketingportal.com, flamingoagency.com, advergroup.com, olivestreetdesign.com, chrisdepa.com, webtonic.io, medmindmarketing.com |
| 2026-12-04 | Google AI Mode | other prompts | | | Not run this pass: Google's "unusual traffic" check blocked searches from the campus network for about two hours, so the rest wait for the next check |
| 2026-12-05 | Google AI Overview | "web design hinsdale il" | Yes | 3 | New since November 27, when it came only from the map pack. Leads with Rankify (map listing), then "Other Hinsdale & Local Options": Hinsdale Web Design, then Elimenti ("builds editable WordPress and custom-coded sites for independent businesses"), then Weblinx; Chris Depa and AdverGroup as nearby. Organic: #7 homepage |
| 2026-12-05 | Google AI Overview | "web designer hinsdale" | Yes | 2 | "You can also check out Elimenti for independent business websites in the western suburbs", after Rankify. No Elimenti page in the organic top 9 |
| 2026-12-05 | Google AI Overview | "web design western suburbs chicago" | Yes | | Listed in the comparison under CyberOptik, Olive Street Design, AdverGroup, Chris Depa, Blackbird Digital and SEOLEVELUP: "Elimenti, Hinsdale, IL", web design, copywriting and development for independent businesses. Organic: #1 homepage |
| 2026-12-05 | Google AI Overview | "web design oak brook il" / "web designer oak brook" | No | | AdverGroup, SEOLEVELUP, Olive Street Design. Yelp's Oak Brook list (organic) names Elimenti in its snippet |
| 2026-12-05 | Google AI Overview | "web design naperville" | No | | LislDesign, Blackbird Digital, Naper Design |
| 2026-12-05 | Google AI Overview | "website designer near hinsdale" | No | | Rankify, AdverGroup, Chris Depa |
| | ChatGPT | P1 | | | |
| | Perplexity | P1 | | | |
| | Gemini | P1 | | | |
| | Google AI Mode | P1 | | | |
| 2026-12-19 | ChatGPT (logged out; localized near Downers Grove) | P39 | No | | Named CyberOptik, Windy City Web Solutions, Flamingo Agency, Affordable Web Design Chicago and Millennial Web Development, each from a map listing with a star rating; no pages cited |
| 2026-12-19 | ChatGPT | "I need someone to take over and maintain my WordPress site. The person who built it stopped answering. I'm in Hinsdale, IL." (close to P9) | Yes | 1 ("My first call") | elimenti.com `/site-care/`. Quoted a "[old rate]" care plan, a price removed from the site on November 8. Then A&B Consulting Group, Chicago Web Support, CyberOptik, WP Sensi. Was "Cited" but not named for P9 on December 4 |
| 2026-12-19 | ChatGPT | P40 | Yes | 4 | elimenti.com; after A&B Consulting Group (page says it maintains WordPress and Elementor sites and serves the western suburbs), Chicago Web Support (publishes plan prices) and Dantech. "[old rate]" again |
| 2026-12-19 | ChatGPT | P41 | No | | Zealth Digital, Flamingo Agency (has a Squarespace-to-WordPress page), Due Web Studio, CyberOptik; awwwards.com and behance.net among the sources. Baseline before `/move-to-wordpress/` |
| 2026-12-19 | ChatGPT | "I own a food truck. Who should build my website?" (close to P32) | No | | Localized to Downers Grove: FYD, Blaney Creative, Blueprint Logo Design (map listings), DuPage Web Design, Web Suburban. Told the owner to budget about $1,000 to $1,500 |
| 2026-12-19 | ChatGPT | P42 | No | | Ten trucks (GOOD MOOD Truck, Cousins Maine Lobster, Waffle Bus, Big Green Truck Pizza and others), credited to HubSpot's and Colorlib's roundups. Baseline before the food truck guide |
| 2026-12-19 | ChatGPT | "Who designs websites for custom home builders? We build luxury homes and need a new site." (close to P12) | Yes | 1 ("Strong local fit") | elimenti.com; then FrontPageLabs and Design Growth Hub, each named for a specific builder's site they made, and Sitework Digital |
| 2026-12-19 | ChatGPT | "We run a small winery with a tasting room and wine club. Who should redesign our website?" (niche check, no page) | No | | Winery specialists only: Vinbound Marketing, NextGen Wine Marketing, LMO Wine Marketing, Hardpour Designs |
| 2026-12-20 | ChatGPT | P43 | Yes | 3 | Named ASH Digital Atelier (Chicago), Flamingo Agency, Elimenti (#3, Hinsdale/Oak Brook, WordPress; still quotes the "from [old price]" price removed November 8), then map listings Zealth Digital, Blaney Creative, Three Lakes Creative (map). Links: ashdigitalatelier.com, flamingoagency.com, elimenti.com. Assumed Downers Grove area. |
| 2026-12-20 | ChatGPT | P44 | No | | Examples only, no agencies: Sassoon, Meche, Yukie Natori, Tiara, Curl Kitchen, Westfolk, Drybar, Nova Arts, Bishops, Chaz Dean. Links to each salon's own site; Squarespace ad. No location. |
| 2026-12-20 | ChatGPT | P45 | No | | Blaney Creative, Zealth Digital, FYD, Web Suburban (all Downers Grove area; $950 5-page). Links: blaneycreative.com, zealth.net, fyd.com, websuburban.com. Assumed Downers Grove. Squarespace ad. |
| 2026-12-20 | ChatGPT | P46 | Yes | 1 | Elimenti #1 ("first choice to interview"; med spa design, from [old price], phone listed), Sunset6 (Glen Ellyn), AdverGroup (Oak Brook), Brand Your Practice (Hinsdale); map also Rankify, Light Vision Group. Location given in prompt (Hinsdale). |
| 2026-12-20 | ChatGPT | P47 | No | | Generic homepage checklist, no agencies named. Links: example spa sites (noorluxeesthetics, sakaraspa, yourmajestyspa, bodysensebeautyclinic, clarinsusa, vogue). Bluehost ad. Mentioned Downers Grove in SEO example. |
| 2026-12-20 | ChatGPT | P48 | Yes | 1 | Elimenti #1 ("worth a first conversation"), noting Burdi is edits, not a build; still quotes an old published starting price. Then Blaney Creative, Promise Pixel, AdverGroup, Zealth Digital (map listings with star ratings). |
| 2026-12-20 | ChatGPT | P49 | Yes | n/a | Answered with a full old price table (build, monthly care, hourly, photography) labeled "as of December 2026", citing Elimenti's process page. The live page has no prices; Bing's copy of it is current. Stale OpenAI cache. |
| 2026-12-20 | ChatGPT | P50 | No | | Orbit Media, Flamingo Agency, Advisor Designs (financial-services pages), then Verve Marketing Group and AdverGroup (Oak Brook). Baseline before `/financial-advisor-websites/`. |
| 2026-12-20 | ChatGPT | P51 | No | | FA Digital, McIntosh & Co, TMN Creative, Advantagy. Values named: SEC Marketing Rule, Form ADV and CRS, CCO review, archiving, ownership. Advises against generic agencies. Baseline. |
| 2026-12-20 | Google AI Overview | "elimenti web design hinsdale" | Yes | | Calls the studio "Eliminati Web Design (officially styled Elimenti)"; says projects are remote only (cached Hinsdale FAQ); no price. Results mix in Elementi Design pages. |
| 2026-12-20 | Google AI Overview | "web design western springs il" | Cited, not named | | Summary written from map listings (Chris Depa, Rankify, AdverGroup); elimenti.com is the first source card and #1 organic. |
| 2026-12-20 | Google AI Mode | P52 | No | | Business Profile cards only. In town: AdverGroup (5.0, 146 reviews), MP Digital (6), SEOLEVELUP (151). Nearby: Olive Street Design (4.9, 162), CyberOptik (222), Rankify (37), Zealth Digital (49), Chris Depa (69), SEO Skyline (33), Cook County Web Design Experts (20). Elimenti appears only as a sponsored Yelp result. |
| 2026-12-20 | Google AI Mode | P53 | No | | Business Profile cards only: AdverGroup, SEOLEVELUP, CyberOptik, Zealth, Olive Street, Chris Depa ("boutique, hands-on designer", "senior creative lead"), Trackable Results (83). |
| 2026-12-20 | Google AI Mode | close to P49 ("How much does Elimenti web design in Hinsdale charge for a website?") | Yes | | No Elimenti price: says every project is scoped with a free written proposal and Site Care has a monthly or hourly option, no figures. Cites `/process/`, the cost guide, `/faq/`. |
| 2026-12-20 | Gemini (signed in) | close to P49 (build and monthly maintenance) | Yes | | No Elimenti rate. Repeats the contact form's dollar budget brackets, labeled "intake brackets rather than guaranteed minimums". Site Care rate "not publicly listed". |
| 2026-12-20 | Perplexity (logged out) | close to P49 | | | Not answered: asks to sign up. Not checked. |
| 2026-12-20 | ChatGPT (logged out) | P40 | No | | Assumed Downers Grove. Zealth Digital ("my first call"), WP Sensi, CyberOptik, Wheaton Website Services, all map listings with star ratings. Elimenti was 4th on December 19, and A&B Consulting, first that day, is gone too: this answer moves from run to run. Baseline before `/elementor-developer/`. |
| 2026-12-20 | ChatGPT (logged out) | P54 | Yes | 1 ("My first call", "Strongest Elementor match") | elimenti.com, for documenting care of an existing Elementor site for a Lombard business; quotes "[old price]" and "[old rate]". Then CyberOptik, Chris Depa, Zealth Digital. Baseline. |
| 2026-12-20 | ChatGPT (logged out) | P55 | No | | Flamingo Agency (first) and Orbit Media, each through its dedicated Elementor page, then Trey Simon (Naperville) through Crocoblock's developer directory. Baseline. |
| 2026-12-20 | ChatGPT (logged out) | P56 | No | | Zealth Digital, CyberOptik, AdverGroup, DuPage Web Design, Optima Design. Says none has verified Elementor expertise. Baseline. |
| 2026-12-20 | ChatGPT (logged out) | P57 | No | | An answer, no firms named. Cites elementor.com's license transfer help page and pricing. Leaves out that one site can't be split from a shared subscription, which our page covers. Baseline. |
| 2026-12-21 | ChatGPT (logged out) | P58 | Yes | 1 ("This is the closest match to your requirements") | elimenti.com. Its reasons are facts from the site: WordPress you can edit, copywriting, basic SEO, three revision rounds, 4 to 6 weeks. Quotes "[old price]". Then Lunar House Studio and AdverGroup. Baseline before the facts round. |
| 2026-12-21 | ChatGPT (logged out) | P59 | No | | AdverGroup first "because it covers both possible approaches" (its site lists Joomla and WordPress), then SEO Design Chicago, Verve Marketing Group, C-Fusion Multimedia, WordwrightWeb. Baseline. |
| 2026-12-21 | ChatGPT (logged out) | P60 | No | | Haines Creative, LislDesign, Brian Houdek, Brant Buckley, Sirvatka Creative: Naperville-area solo designers with map listings. Baseline. |
| 2026-12-21 | ChatGPT (logged out) | P61 | Yes | 3 in the list, then "I would contact Elimenti first" | Zealth Digital, CyberOptik, Elimenti, Centric Web, AdverGroup. Reasons: care of sites others built, new pages, an estimate before hourly work, a construction client. Quotes "[old price]" and "[old rate]", and its map pins an auto shop as Elimenti. Baseline. |
| 2026-12-21 | ChatGPT (logged out) | P62 | Yes | | Gets services, platforms, clients and scope right. Repeats no result, because the site stated almost none. Still says a video call starts a project and labels Aamineez with a term the site dropped (stale copy). Baseline. |
| 2026-12-24 | ChatGPT (logged out) | P63 | No | | "It depends on the state." Answers for Illinois: roofers yes, citing the General Assembly; plumbers yes, citing SaySites. Baseline before the contractor license study. |
| 2026-12-24 | ChatGPT (logged out) | P64 | No | | "Approximately 20–30%", from Advai (2,077 sites, 25%), Polayads (165, 30%), EC&M on Lobus (179, 21%) and EightySix Digital (564, 27%). Suggests 25% as a benchmark and calls it an estimate from website studies. Baseline. |
| 2026-12-24 | ChatGPT (logged out) | P65 | No | | "No", citing section 7027.4, the CSLB law book and the CSLB advertising guide. Correct. Baseline. |
| 2026-12-24 | ChatGPT (logged out) | P66 | No | | Web Ascent (Sugar Grove) "my first call", RoofWebs, Roofing REV Marketing (South Elgin), AdverGroup and MP Digital (Oak Brook). Advises a roofing or home-service specialist over a general agency. Baseline. |
| 2026-12-24 | ChatGPT (logged out) | P67 | No | | Debut Marketing's conversion study first, then BrightLocal, Google, Invoca, CallRail, Superior Marketing. No license number figure. Baseline. |
| 2026-12-24 | ChatGPT (DataForSEO, US) | P68 | No | | Artisan Launchpad (Westmont) "my first choice", for Squarespace redesigns described in its Clutch reviews, then Chris Depa, Web Trax Studio (Oak Park) and AdverGroup, which it says doesn't list Squarespace. Baseline before the Squarespace page. |
| 2026-12-24 | ChatGPT (DataForSEO, US) | P69 | No | | Week of the Website, JC Web Studio, Techzo (Skokie), Chandra Web Design. Cites DesignRush and the designers' own Squarespace pages. Baseline before the Squarespace page. |
| 2026-12-24 | ChatGPT (DataForSEO, US) | P70 | Yes | 1 | elimenti.com/hinsdale-web-design/. Then CyberOptik, Hinsdale Web Design (cited from the Hinsdale Chamber's member list) and AdverGroup. Quotes "[old price]". Baseline before the Hinsdale page was pointed at WordPress. |
| 2026-12-30 | ChatGPT (logged out), 4 runs | P71 | Yes, 3 of 4 | 1, 1, 2, absent | elimenti.com/wordpress-websites/ twice and /site-care/ once. Three runs quote "[old rate]", and one tells the reader to check whether it applies without a plan. AdverGroup comes first in the other two runs. Baseline before the one-time page. |
| 2026-12-30 | ChatGPT (logged out), 4 runs | P72 | Yes, 2 of 4 | 4, 5, absent, absent | elimenti.com/site-care/. Hunter Creative and Sandy Modesitt lead. Legacy North Web, a Michigan firm, gets "Best match for one-time work" from one page that says no monthly commitment, sites other developers built, text changes and repairs. Winning reasons across runs: a published hourly rate, "no retainer is required", fixed-price quotes, estimates before work. Baseline. |
| 2026-12-30 | ChatGPT (logged out), 2 runs | P73 | No | | Answers for the western suburbs anyway: Milkweed Web both times, cited from WP Engine's agency directory; Chris Hajer from Yelp; SolarBlu; Chicago Web Support. Says to find a freelancer, not an agency. Baseline. |
| 2026-12-30 | ChatGPT (logged out) | P74 | Yes | 3, then one of "my first two calls" | elimenti.com/site-care/ and /contact/, for doing troubleshooting and content changes together. No price quoted. AdverGroup and Hinsdale Web Design (cited from the Hinsdale Chamber's list) come before it. Baseline. |
| 2026-12-30 | ChatGPT (logged out) | P75 | No | | Codeable, Seahawk, Fixmysite, WP Buffs, Siteflex. Says to look for one person to take the whole "punch list", because per-task prices add up. Baseline. |
| 2026-12-30 | Google AI Mode | P71 | Yes | 1 | elimenti.com. "Hourly, one-off WordPress care for existing sites", estimate first, five business days, no price. Warns that updates and backups aren't part of hourly work, which came from `/site-care/`; that copy changed the same day. Baseline. |
| 2026-12-30 | Google AI Mode | P72 | No | | Business Profile cards with reviews: SwordsNet, PixelPeople, Jaime Websites, SEM Digital Marketing. Baseline. |
| 2026-12-30 | Gemini (signed in) | P71 | No | | All eight local picks are Business Profile cards; Codeable, WP Buffs and FixRunner for remote. Baseline. |
| 2026-12-31 | ChatGPT (logged out) | P76 | Yes | 1 | elimenti.com/custom-home-builder-websites/. "My first call". It assumed Downers Grove from the laptop's location, so this is a local answer to a national question. Baseline before the rebuild. |
| 2026-12-31 | ChatGPT (logged out) | P77 | No | | Coulee Creative, Matt Gerber Designs, Harry & Ally, Mojo, Red Spot Design, Critical Mass, Locke Hollow, 10 Hats. Baseline before the rebuild. |
| 2026-12-31 | ChatGPT (logged out) | P78 | No | | Six builders' own sites, linked directly, with no list or guide as a source. Baseline before the examples guide. |
| 2026-12-31 | ChatGPT (logged out) | P79 | No | | EDUCO, Jacob Tyler, Huemor, Trajectory, The Brand Constructors. One run. Baseline before the contractor page's rewrite. |
| 2026-12-31 | ChatGPT (logged out) | P80 | Yes | 1 ("Strongest match") | elimenti.com. Then AdverGroup, Milkweed Web, A&B Consulting. It assumed Downers Grove from the laptop's location. Still quotes old hourly and monthly prices. One run. |
| 2026-12-31 | ChatGPT (logged out) | P81 | Yes | 1 ("Best match for your request") | elimenti.com/construction-company-websites/, for the eight project pages on ABN's site. Then Contractor Gorilla, Gravitate, Digital Silk, Jacob Tyler. The first national question where Elimenti comes first. One run. |
| 2026-12-31 | Gemini (Hashim's Chrome) | P79 | No | | EDUCO, Third & Arch, Huemor, The Brand Constructors, Cybernautic. One run. Baseline. |
| 2026-12-31 | Gemini (Hashim's Chrome) | P80 | No | | Named no companies at all. One run. Baseline. |
| 2026-12-31 | Gemini (Hashim's Chrome) | P81 | | | Not answered: error after submitting. |
| 2026-12-31 | Perplexity (Hashim's Chrome) | P79 | No | | EDUCO, Getconstructionwebsite.com, Trajectory. IdealRev only as a source for prices. One run. Baseline. |
| 2026-12-31 | Perplexity (Hashim's Chrome) | P80 | | | Not answered: asks to sign in after one question. P81 not run. |
