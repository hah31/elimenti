# Catch-up pass, December 11, 2026: files untouched since November

Branch `claude/friendly-clarke-uggeml`. Hashim's brief: bring every file that hadn't changed in weeks up to date with how Elimenti works now. Every file last committed before December was read against `CLAUDE.md` and the December 10 passes. Dated reports and summaries (`seo/summary-*.md`, `seo/baseline-*.md`, `seo/audit-2026-11.md`, the research docs) are records of their day and were left as written.

## Changed

| File | What was out of date | Now |
|---|---|---|
| `assets/img/og-image.png` | Still public, though no page uses it: "Custom websites for high-end businesses", "custom-coded, with no templates or page builders", "Start a project" | A copy of the current homepage card (`assets/img/og/home.png`) |
| `seo/off-site-assets/work-elimenti-site.jpg` | The listing photo showed the November homepage (logo-mark hero, "Start a project") | The December 10 homepage, rebuilt by the new `seo/tools/listing_images.js` |
| `privacy/` | Said budget, source and message were optional (only the current website is now) and that we reply "and set up a call" | Lists the required fields; a call is "if you'd like one". Effective date December 11, 2026 |
| `seo/off-site-kit.md` | "Projects run over video calls"; Burdi review ask named two of four event pages; 1 of 1 review and site-credit asks still live; service areas missing the four December 5 towns; Clutch shown as "under review"; Daily Illini pitch said custom-coded only | Calls optional, one-business-day replies, four event pages, 1 of 1 asks marked don't-send, 14 service areas matching the schema, Clutch published, WordPress or custom-coded |
| `seo/off-site-kit-v2.md` | Pitch said "This month I tested" (the study is from November 4) | "In November"; notes the pitches are already drafted in Gmail |
| `seo/cloudflare-redirects.md`, `seo/todo-hashim.md` item 7 | Last status was November 25 | Rules weren't set up as of the morning of December 11. Hashim then created all three, and the live test passed: one 301 for each retired, www and http URL, zero hops on real pages |
| `seo/todo-hashim.md` item 9 | — | Replace the old site photo wherever it was uploaded |
| `seo/decisions.md`, `seo/data/README.md` | `sameAs` described as empty; rebuild steps stopped before `build.py` | Notes the Yelp, Clutch and Manifest profiles; adds `build.py` and `llms.py` |
| `PLAN.md`, `SEO-AUDIT.md` | Read as current guidance but describe prices, FormSubmit, "high-end businesses", "Start a project", Glen Ellyn and a 15-page site | A status banner at the top of each lists what changed and says `CLAUDE.md` wins |
| `seo/tools/audit.py` | Flagged the homepage hero's `data:` placeholder as two broken links (added December 10) | Skips `data:` URIs; 0 problems |
| `seo/tools/overlap.py` | `--all` compared only the 10 pages from November 5 | Location pages plus every page in `INDUSTRY_PAGES` (32 pages); highest pair 12% |

## Checked and left alone

All 68 OG cards (regenerated with `og.js`: pixel-identical), the research PDF, the concept sites (fictional prices are the clients'), `_headers`, `_redirects`, `_config.yml`, `robots.txt`, the redirect stubs, `attribution.js` (its field list matches both forms), the IndexNow workflow and key.

## Checks

`check.py`: all passed (212 URLs, 68 indexable, 68 in the sitemap). `schema_vocab_check.py`: 0 problems. `llms.py --check`: up to date. `audit.py`: 0 problems. The official Schema Markup Validator passed the first three pages, then returned HTTP 405, as on November 27 and December 10.
