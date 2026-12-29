# Elegant Life Guides — project context

Last reviewed: 12 December 2026  
Repository: https://github.com/muhammadaamirrao751/elegant-life-site  
Production domain: https://elegantlifeguides.com  
Default branch: `main`

## START HERE: handover of 24 December 2026 (Claude)
**Owner rules:** reply in English only, short and simple. No website change may break Google's or any platform's policy. Zero spend. Ask before publishing something the owner has not asked for, and before spending, sending messages, accepting terms, creating accounts or deleting. This file is public: no emails, keys, earnings or contact lists.

**Goal:** Google page one through white-hat backlinks. No paid links, no link exchange.

**Done 21-22 December:** new calculators (carbon footprint, country population, country area, density, days until Christmas), Christmas DIY guide, named sources and tables on guides, internal links, shorter titles, longer calculator guides, clearer data study page, keratin guide title and timing table. See `muse/report.md`.

**Outreach:** the CEO note of 24 December says approved pitches were sent; Claude has not checked this.

**Done 24 December (evening, owner asked for the fixes):** whole-site check. Analytics consent check passed: nothing loads before Accept or after Decline. Fonts are now hosted in `assets/fonts/` (the waiting font fix), so pages no longer jump. Calculators print their starting answers: run `python calcexamples.py` in `pipeline/` after changing a calculator, and commit `calcstart.json`. Cookie settings link in every main footer; Decline removes this site's analytics cookies. Room Studio scripts are in `assets/vendor/` because the Cloudflare security rule blocks outside scripts; the reel is no longer pinned (it covered the studio). `subscribe.html` is now built by `write_subscribe` in `pipeline/guides.py`.

**AIO and SXO fixes, 24 December (late, owner asked):** the "Quick answer" on 150+ guides was only a slogan; it now gives the real steps (`quick_answer` in `pipeline/guides.py`) and sits above the picture on phones. The FAQ data uses the same words as the page (150 guides did not match before). Eight comparison guides got an at-a-glance table. The "Also searched as" keyword lines are gone from calculators (keyword stuffing risk). Binary, hex, Pythagorean and rounding calculators got charts. The AIO 65 and SXO 55 scores are our helper's own estimates, not Google numbers. The income tax page: 85 of its 97 impressions (24 Nov to 21 Dec) came from Vietnam, so its 0 clicks are not proof of a page problem.

**Weak guides, batch 1 (24 December):** new named sources and small tables in `pipeline/evidence.py`; every source page was read first. Style-only guides stay without a source, because no trusted page fits them. Do not add links just to raise the count.

**Calculator quick answers (24 December):** all 162 have one under the title, from `pipeline/calcquick.py`. When you change a calculator, run `calcexamples.py`; `tests/test_quick.py` fails if an example no longer matches the calculator. The guide count in `llms.txt` is now counted from the pages.

**Clarity: fixed 24 December.** The owner changed the Cloudflare rule. Tested live: nothing loads before Accept, Clarity sends data after Accept, nothing loads after Decline. Cloudflare's own visitor counter stays blocked on purpose.

**Awin cards and men's section, 29 December (owner asked):** 20 product cards on 16 guides (`pipeline/cards.py`) and a men's black shirt section (`pipeline/menshirt.py`), commit ddaefaf. Three CozySpiritStudio poster pages still need a check at the shop. Ahrefs fixes checked and done the same day (commit c40a25e); the dead bedroom address stays a 404 unless the owner adds a Cloudflare redirect. Still open from Muse: the 5 guide test, after the 4 January check.

**NEXT CHECK: on or after Monday 4 January 2027.** The owner does not want a scheduled reminder (it uses tokens), so do this when he next opens a chat on or after that date. Read Google Search Console, 28 days, and compare with the 28 days to 21 December 2026: 4 clicks, 1,659 impressions, average position 40.8. Tell him in a few lines what moved. This check only reads numbers.

**Until that check: no big website changes,** so we can see what the 24 December work did. Left for after it: longer calculator pages, new titles for more clicks, question data on every page. Muse's "AIO and SXO above 95" plan (`muse/report.md`, 24 December) is advice, not owner approval.

**Open:** keratin picture, owner's own photos for the weakest style guides, SEO score check, backlinks. The income tax page stays for any country unless the owner says otherwise.

## Older: handover of 19 December 2026 (Claude)
**Owner rules:** reply in English only, short and simple. No website change may break Google's or any platform's policy. Ask before publishing something the owner has not asked for, and before spending, sending messages, accepting terms, creating accounts or deleting.

**Live now (all on `main`):**
- Redesign: one shared menu (Home decor, Fashion, Beauty, Calculators, Studio, Shop, Search), site search (`search.html`), light magazine look.
- New home page is built by `pipeline/home.py` (not by `build_motion`). Room Studio is on `motion.html#studio` (noindex).
- Guide pages: byline and date, contents list, share links, real photo on top where `assets/hero/` has one (`pipeline/article.py`, `pipeline/guides.py`).
- Calculators page has a finder box; six calculators link to a related guide (`CALC_GUIDES` in `pipeline/article.py`).
- All 14 guide briefs of 19 December are done. New guide pages are still paused.

**Open, not approved yet:**
- Better photos (only 7 guides have a real photo), longer guides, and links from other sites (Ahrefs Domain Rating was 0 on 19 December). Claude offered a list of 20 sites and draft pitches.
- Bamboo sheets guide has two unsupported lines ("get softer with every wash", "colour stays rich"). Owner has not decided.
- No pictures yet: messy bun, French twist, earring stack, keratin mask.
- Muse's redesign order D1-D9 (`muse/new-ceo-website-redesign-d1-d9-2026-12-19.md`) is a suggestion, not owner approval.

**How to work on it:**
- Publish: `git pull --rebase origin main`, then `git push origin HEAD:main`. The robot rebuilds on a push only if it touches `inbox/` or `muse/`, so add a line to `muse/report.md`.
- Tests: `node --test tests/*.test.js` and `python -m unittest discover tests`. The robot uses Python 3.11: inside an f-string never reuse its own quote (`tests/test_old_python.py` checks this).
- Do not edit built pages; change `pipeline/`.
- Building on Windows: copy the repo to a short folder (long file names), change `%-d` to `%#d`, and stub `_thumb` and `_srcset` in `motion.py` if Pillow is missing. Never commit those patches. `monitor.py` counts 0 guides on Windows; that is a path quirk.

## Older notes (13 December 2026, partly out of date)
**Language rule (owner, 15 Dec 2026):** Always reply to the owner in English only, never Hindi. See `CLAUDE.md`.

**Owner's direction:** no new guides for now. Improve keywords and quality on the existing pages. The owner will bring help from ChatGPT.

**Done on 13 December (published):**
- Audit against Google's current rules. Manual actions: none. Indexed: 35 pages; 12 crawled but not indexed. Search (to 10 Dec): 156 impressions, 0 clicks, average position about 50.
- Main risk found: many pages published within days with AI help (Google's scaled content abuse policy).
- 10 more guides improved (`pipeline/improved.py`). All 34 improved guides are listed in `GUIDES_IMPROVED.md`.
- New guide pages paused: `NEW_GUIDES_PAUSED` in `pipeline/guides.py`. The rest of the robot still runs, including look pages (noindex).

**Waiting on the owner:**
- Font fix for page jumping on phones. DONE 24 December. To redo: self-host Archivo 400/600 and Cormorant Garamond 600 in `assets/fonts/`, preload them with `font-display: optional` in place of the Google Fonts link in `pipeline/guides.py`. Local mobile test: layout shift about 0.12 before, 0 after.
- Monitoring plan (proposed, not approved). Fazier listing link.

**Next:**
- Improve the other 116 guides in batches of 10, starting with those Google shows most. Do not redo the 34.
- Fact-check the bulk-written text, starting with skin, hair and food.
- Around 26 December to 2 January: compare Search Console numbers.
- 14 December: check the ending shop deal is hidden.
- OpenSEO free credits are used up. No search-volume data.

**On hold until the owner returns:** the ChatGPT prompt is saved in `CHATGPT_JOB.md`.

**ChatGPT's part:** suggest search questions and titles for guides not in `GUIDES_IMPROVED.md`, on a separate branch or pasted to the owner. Suggestions are not facts or approval. No invented search volumes. Claude checks before publishing.

**How things work:**
- Robot timer: Cloudflare Worker `site-timer` (`0 */6 * * *` UTC, code in `timer/`). Its key expires 12 December 2027. `pipeline/gate.py` stops double runs. The robot also starts on pushes under `muse/`.
- Guide extra text: `pipeline/improved.py` wins over `pipeline/priority.py`, `pipeline/extras.py` and Muse's `inbox/`.
- **Owner:** reply in English, short and simple. Ask before publishing, spending, sending, accepting terms or deleting.

## Shared rules for Claude, Muse, ChatGPT and the robot
| Who | Job | How to save work |
|---|---|---|
| Muse | Daily guides, Pins, blog, reports | Only the files `muse/autopilot.md` allows; commits start with `muse:` |
| ChatGPT | Notes, reviews, ideas | A separate branch and a pull request; the owner approves it |
| Claude | Code, calculators, fixes, only when the owner asks | Pulls first; publishes to `main` when the owner has approved the work |
| Robot (automatic) | New Pins, rebuild, self-check | Commits to `main` by itself |

1. Pull the latest `main` before you start, and again before you push.
2. One job, one helper at a time. Do not edit a file another helper is working on.
3. Never force-push. `main` is not protected.
4. The robot keeps its own version when the same lines clash, so check that your change is still there after a push.
5. Do not edit built pages by hand; change the source in `pipeline/`.
6. This repo is public: no passwords, keys, earnings or personal details.
7. Say what you did and did not check. Never invent numbers.

## What this project is
Elegant Life Guides is a content-led website covering home, fashion and beauty. The repository also contains a large calculator section, content-generation pipelines, automated quality checks, SEO tooling and Muse operating instructions.

## Source-of-truth hierarchy
1. `SYSTEM.md` — overall operating model and owner approvals.
2. `muse/autopilot.md` — Muse's permitted daily work and strict file allowlist.
3. `muse/board.md` — current owner-to-Muse tasks and constraints.
4. `muse/report.md` — Muse's progress log; newest entry is at the top.
5. `pipeline/`, `assets/toolbox.js`, `calculators/` and `tests/` — implementation sources. Do not treat generated pages as the only source of calculator logic.
6. This documentation layer — orientation, inventory, formula traceability, QA notes and task triage. It does not override the files above.

## Website publishing and automation
GitHub Pages serves the site, behind Cloudflare (confirmed from live response headers, 12 December 2026). Netlify is not what serves it.

The Pinterest updater runs about every six hours (see `pipeline/gate.py`) and can also be started manually. It checks feeds, rebuilds featured pins and guide data, runs a self-check, then commits generated changes to `main`. Other scheduled workflows include the SEO guard and Substack article checks. Several automation workflows have write permission and push directly to `main`.

## Calculator architecture
- Calculator pages are HTML files under `calculators/`.
- Calculator metadata, fields, validation rules and calculation functions are defined in `pipeline/toolbox.py`.
- `assets/toolbox.js` provides shared browser-side helpers and conversion logic.
- `tests/dump.py` extracts calculator definitions for tests.
- `tests/vectors.json` contains worked-answer and refusal test cases.
- `tests/calculators.test.js` checks answers, invalid inputs and broad calculator coverage.
- `tests/units.test.js` checks unit-select behaviour.
- BMI is a special case excluded by `tests/dump.py` because its tool lives on the home page rather than as a calculator form.

## Collaboration protocol
- Use a feature branch for proposed documentation or code work.
- Keep changes narrowly scoped and inspect the diff before opening a PR.
- Do not merge to `main` without the owner's explicit approval.
- Avoid editing generated calculator pages by hand; follow the pipeline's source-of-truth approach.
- Coordinate with existing automation because scheduled jobs can write to `main`.
- Muse's allowlist remains binding. This documentation addition does not expand Muse's permitted files.

## Safety and owner approval
Never commit passwords, API keys, tokens, payment details, private numbers or personal email addresses. Spending, sending messages or emails, accepting terms and deleting content require owner approval as set out in `SYSTEM.md`. A task-board note is not itself permission to perform those actions.

## Current verified snapshot
- 157 individual calculator HTML pages, excluding `calculators/index.html`.
- Calculator CI workflow: `.github/workflows/calc-tests.yml`.
- Main site update workflow: `.github/workflows/update.yml`.
- Other reviewed workflows: `.github/workflows/seo-guard.yml` and `.github/workflows/article-check.yml`.
- Existing content collaboration files are under `muse/`.
- Repository was inspected on 12 December 2026. Counts and workflow details can change; refresh before relying on them.
