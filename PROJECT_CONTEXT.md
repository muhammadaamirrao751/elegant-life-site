# Elegant Life Guides — project context

Last reviewed: 12 December 2026  
Repository: https://github.com/muhammadaamirrao751/elegant-life-site  
Production domain: https://elegantlifeguides.com  
Default branch: `main`

## Next session: start here (updated 12 December 2026, 14:20 UTC, Claude)
**Done on 12 December (all published):**
- 157 calculators live; EV charging and time zone calculators fixed.
- All 150 guides have extra sections and common questions. 15 of them were written around real searches (with new titles); 117 were written in bulk as general advice, not checked against outside sources.
- Two launch badges in the home page footer (source `pipeline/motion.py`): websitelaunches.com and fazier.com. The Fazier one links to fazier.com; the owner may bring a listing link to use instead.
- Broken-link and SEO check: no broken internal links found.

**Waiting on the owner:**
- Monitoring plan (proposed, not approved, nothing built): Sunday scripts for broken links and mobile speed; one AI report on the 1st and 15th (Google clicks, views, position); a weekly AI review of Muse's writing and backlinks that only reports. Open question: may the checker fix our own broken links by itself?
- Fazier verification.

**Check next:**
- Compare Google Search Console numbers around 26 December to 2 January.
- First 6-hour run from the outside timer was due 18:00 UTC on 12 December: not yet seen. The 5-minute test runs stopped after run 42 (13:00 UTC).
- Shop deal ending 14 December: check it is hidden afterwards.
- 6 beauty pins added on 12 December showed no new guide pages; cause not looked into.

**How things work:**
- Robot timer: Cloudflare Worker `site-timer` (`0 */6 * * *` UTC, code in `timer/`). Its key (`GH_TOKEN`, a Cloudflare secret) expires 12 December 2027. `pipeline/gate.py` stops double runs. The robot also starts on pushes under `muse/`.
- Guide extra text: `pipeline/extras.py` and `pipeline/priority.py` (titles). Text there wins over Muse's `inbox/` file for the same guide, so tell Muse not to rewrite guides already listed there.
- Not checked: a real phone, formulas against every cited source, total pages indexed by Google.
- **Owner:** reply in short, simple English. Ask before publishing, spending, sending, accepting terms or deleting.

**13 December:** 34 guides have search-led improvements. See `GUIDES_IMPROVED.md` before improving any guide.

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
