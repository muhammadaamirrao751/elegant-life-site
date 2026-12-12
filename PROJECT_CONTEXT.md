# Elegant Life Guides — project context

Last reviewed: 12 December 2026  
Repository: https://github.com/muhammadaamirrao751/elegant-life-site  
Production domain: https://elegantlifeguides.com  
Default branch: `main`

## Next session: start here (12 December 2026, Claude)
- **Done:** 157 calculators are live. EV charging and time zone calculators were fixed.
- **Done:** robot runs were green by push, button and the outside timer. Full list of 12 December work: `CHANGELOG.md`. Open tasks: `TASKS.md`.
- **Done:** the timer now offers a slot every half hour; `pipeline/gate.py` runs the work when the last run is over 5.5 hours old.
- **Robot timer:** a Cloudflare Worker `site-timer` presses Run workflow every 6 hours (`0 */6 * * *`, UTC; code in `timer/`). It started run 41 on 12 December. The owner then changed it from the 5-minute test to 6 hours.
- **Check first:** the timer should now run only near 00, 06, 12 and 18 UTC. A run at 13:00 UTC on 12 December was still from the 5-minute test; if runs keep coming every 5 minutes, the owner must fix the cron in Cloudflare. Its key (`GH_TOKEN`, a Cloudflare secret) expires 12 December 2027.
- **GitHub's own timer:** none of its runs were seen after 07:12 UTC on 12 December. It stays as a backup; `pipeline/gate.py` stops it doubling up. The robot also starts on any push under `muse/`.
- **Watch:** the status page said a shop deal ends on 14 December.
- **Check:** the 6 beauty pins added on 12 December showed no new guide pages (newest was 9 December). Cause not looked into.
- **Not checked:** a real phone, Search Console, formulas against every cited source.
- **Owner:** short, simple English. Ask before spending, sending, accepting terms or deleting.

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
