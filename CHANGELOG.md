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

## 2026-12-12 — Calculators, robot and timer
- Published the rest of the calculators (157 live) and fixed the EV charging and time zone ones (`0a5e37c`).
- Ran the robot twice (green). Made the timer reliable with `pipeline/gate.py` and `tests/test_gate.py` (`a211919`).
- Updated `PROJECT_CONTEXT.md` (handover, hosting), `TASKS.md` and `README.md`.
- Not yet seen: a timed run after the timer change.

## Update convention
For each future entry include date, concise change summary, files affected, validation performed and any known limitation. Link to the pull request or commit when available.
