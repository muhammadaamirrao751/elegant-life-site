# Calculator QA report

Review date: 12 December 2026  
Review type: repository and test-design inspection; no test execution performed during this review.  
Branch baseline inspected: `main` at commit `0a5e37c6e34680b6ead9e82fe0bec78295e321d9`.

## Inventory and architecture
- 157 individual calculator HTML pages were found under `calculators/`, excluding `calculators/index.html`.
- Calculator definitions and field rules are catalogued in `pipeline/toolbox.py`.
- Browser-side shared helpers are in `assets/toolbox.js`.
- `tests/dump.py` exports calculator code/fields for Node tests and skips BMI because its form is on the home page.
- `tests/vectors.json` supplies expected outputs and refused-input examples.

## Existing automated checks
- `tests/calculators.test.js` runs the exported calculation code in a Node VM with a 2-second timeout per evaluation.
- It checks each worked-answer vector, refusal cases, that every extracted calculator has a worked-answer vector, that calculators accept their example values where applicable, and selected scientific-calculator parsing edge cases.
- `tests/units.test.js` checks that empty unit selects are populated, non-unit inputs named `from`/`to` are untouched, and pre-populated selects are preserved.
- `.github/workflows/calc-tests.yml` runs Node tests and Python unittest discovery on pushes affecting `pipeline`, `toolbox.js`, `tests` or the workflow, on pull requests, and on manual dispatch.
- Workflow uses Python 3.11 and Node 22 and read-only repository permissions.

## What this review did not verify
- No CI workflow was run as part of this documentation review. Do not report the current suite as passing based only on this inspection.
- No browser-based end-to-end tests, accessibility audit, mobile layout test, performance test or cross-browser check was executed.
- No independent review was completed for all formulas, tax-year assumptions, jurisdictional requirements, medical wording or external reference freshness.
- A green calculation unit test does not prove the page copy, units, assumptions, accessibility or legal/medical disclaimers are correct.
- The live production deployment and hosting-provider configuration were not confirmed.

## Recommended QA sequence for a calculator change
1. Change the source definition in `pipeline/toolbox.py` or the shared helper in `assets/toolbox.js`; avoid hand-editing generated calculator HTML.
2. Add at least one independently calculated worked-answer vector and relevant edge/refusal cases in `tests/vectors.json`.
3. Run `node --test tests/*.test.js` and `python -m unittest discover tests`.
4. Inspect the generated page and relevant links, input labels, units, rounding and error messages.
5. Test keyboard use, screen-reader labels, mobile layout and reduced-motion behaviour where relevant.
6. Check health, tax, financial and date/time claims against current authoritative sources.
7. Review the diff and CI results before proposing merge.

## Initial status
The repository already has a meaningful regression-test foundation. Formula correctness and user-facing quality still require separate review. This report is a baseline, not a certification.
