# Elegant Life Guides — project context

Last reviewed: 12 December 2026  
Repository: https://github.com/muhammadaamirrao751/elegant-life-site  
Production domain: https://elegantlifeguides.com  
Default branch: `main`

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
`README.md` states that Netlify publishes site changes after the GitHub Actions updater commits them. The repository also has a `CNAME` and GitHub Pages metadata, so the exact active hosting configuration should be confirmed in the Netlify and GitHub settings before changing deployment. This inspection did not establish which provider currently serves production.

The Pinterest updater runs every six hours and can also be started manually. It checks feeds, rebuilds featured pins and guide data, runs a self-check, then commits generated changes to `main`. Other scheduled workflows include the SEO guard and Substack article checks. Several automation workflows have write permission and push directly to `main`.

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
