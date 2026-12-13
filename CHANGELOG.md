# Documentation workspace changelog

This log records changes to the shared documentation layer. It is not a replacement for Git commit history.

## 2026-12-12 — Initial documentation workspace
- Added `PROJECT_CONTEXT.md` to map the repository, source-of-truth hierarchy, automation and calculator architecture.
- Added `TASKS.md` as a triage index pointing back to Muse's existing task board.
- Added `CHANGELOG.md` for future documentation updates.
- Added `CALCULATOR_MASTER_INVENTORY.md` with the 157 calculator page filenames verified from the `main` branch tree, excluding the calculator hub.
- Added `CALCULATOR_FORMULA_REFERENCE.md` to identify canonical formula sources, shared helpers, test vectors and review standards.
- Added `CALCULATOR_QA_REPORT.md` to record inspected test coverage and distinguish static inspection from tests actually executed.
- No website HTML, calculator source, workflow, automation, Pinterest content or production configuration was changed.

## 2026-12-12 — Everything completed that day (Claude, with the owner)

**Calculators**
- 157 calculator pages live. Added in batches, each with tests, a guide and a live check.
- Fixed EV charging and time zone converter, which showed errors (`0a5e37c`).
- After the robot rebuild, the 156 on the calculator list were reopened at phone width: all worked (5 date tools wait for a date). BMI lives on the home page.
- 320 calculator tests passed then; 323 after the timer tests. 15 Python tests pass.

**Robot and timer**
- Robot runs seen green: push, Run workflow button and the outside timer. 6 new beauty pins were added.
- `pipeline/gate.py`: GitHub's timer offers half-hour slots; work runs if the last is over 5.5 hours old (`a211919`).
- The robot also starts on any push under `muse/` (`a8e1b4c`).
- Outside timer: owner created a GitHub fine-grained key (this repo, Actions only, expires 12 December 2027) and a Cloudflare Worker `site-timer` (code and steps in `timer/`). It started run 41.

**Notes and teamwork**
- Added a start-here handover, shared rules for Claude, Muse, ChatGPT and the robot, and corrected hosting (GitHub Pages behind Cloudflare, not Netlify).
- Gave the owner prompts to paste to Muse and ChatGPT. Not confirmed that they were pasted.
- Branch `docs/shared-project-workspace` is fully merged into `main`.

**Not done or not checked**
- The 6-hour schedule has not yet been seen running (it was just changed from the 5-minute test).
- The 6 beauty pins had no new guide pages; cause not looked into.
- Shop deal ending 14 December. Real phone, Search Console, keyword volumes, formulas against every source.
- Not built: inventory items marked Hold, some P2 (water intake, clothing, shoe and ring sizes) and P3.

## 2026-12-12: Makeup guide made fuller (Claude, owner approved)
- Added three sections and one question to "7 Ways to Make Your Makeup Last All Day" (source: `pipeline/extras.py`), based on Search Console searches.
- Checked: `tests/test_site.py` passed; phone-width preview. Not checked: effect on ranking.

## 2026-12-12: Six guides made fuller (Claude, owner approved)
- White shirt, ankle boots, winter bag colours, bigger eyes, vitamin C serum, linen bedding: new sections, questions, titles and descriptions (`pipeline/extras.py`, `pipeline/priority.py`), based on Search Console and Google suggestions.
- Checked: `tests/test_site.py` passed, internal link scan, one phone-width preview. Not checked: effect on ranking.

## 2026-12-12: Eight more guides made fuller (Claude, owner approved)
- Easy makeup, red lipstick, throw blankets, night skincare, tote bag outfits, denim rules, gel vs acrylic, rug or no rug: new sections, questions, titles and descriptions (`pipeline/extras.py`, `pipeline/priority.py`).
- Checked: `tests/test_site.py` passed, internal link scan, one local preview. Not checked: effect on ranking.

## 2026-12-12: Remaining 117 guides made fuller (Claude, owner approved)
- Every guide in `pipeline/extras.py` or the inbox now has extra sections and common questions; 117 added today.
- General advice written in bulk: not checked against outside sources. Titles unchanged. Look pages not changed.
- Checked: `tests/test_site.py` passed, internal link scan, one phone-width preview. Not checked: effect on ranking.

## 2026-12-12: Badges and handover (Claude, owner approved)
- Added websitelaunches.com and Fazier badges to the home page footer (`pipeline/motion.py`, `index.html`). Checked live.
- Updated the start-here notes and task list for the next session.

## 2026-12-13: Ten more guides improved (Claude, owner approved)
- New search titles, descriptions, sections and questions for the 10 guides listed in `GUIDES_IMPROVED.md`, chosen from Search Console impressions (`pipeline/improved.py`).
- Skin and hair points follow American Academy of Dermatology public guidance; not every sentence was checked against a source.
- Checked: `python -m unittest discover tests` passed. Not checked: search volumes, effect on ranking.

## 2026-12-13: New guide pages paused (Claude, owner asked)
- `NEW_GUIDES_PAUSED = True` in `pipeline/guides.py`; status check and site wording changed to match.
- Updated the start-here handover in `PROJECT_CONTEXT.md` with the day's audit and changes.

## Update convention
For each future entry include date, concise change summary, files affected, validation performed and any known limitation. Link to the pull request or commit when available.
