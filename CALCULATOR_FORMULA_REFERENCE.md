# Calculator formula and implementation reference

Last reviewed: 12 December 2026

## Canonical sources
1. `pipeline/toolbox.py` — primary catalogue of calculator definitions, field definitions, input rules and per-calculator calculation code.
2. `assets/toolbox.js` — shared browser-side helpers and reusable algorithms.
3. `tests/dump.py` — exports the calculation definitions and fields for automated testing. It explicitly skips BMI because that tool is on the home page.
4. `tests/vectors.json` — expected worked answers and refusal cases. Treat these as regression fixtures, not as proof that a formula is universally correct.
5. `calculators/*.html` — rendered pages and explanatory copy. These are generated/output pages and should not be the sole source used to change a formula.

## Shared helpers inspected
- `pmt(amount, r, n)`: equal periodic payment; `r` is the rate per payment period and `n` is the number of periods. For non-zero `r`: amount × r / (1 − (1 + r)^−n). For zero `r`: amount / n.
- `grow(start, pay, r, n)`: starting balance plus an end-of-period payment each period. For non-zero `r`: start × (1+r)^n + pay × ((1+r)^n − 1) / r. For zero `r`: start + pay × n.
- `money(x)`: locale-formatted number with exactly two decimal places; non-finite values render as an en dash.
- `num(x, dp)`: locale-formatted number with a maximum decimal-place count; non-finite values render as an en dash.
- `convert(x, from, to)`: converts using unit factors in `UNITS`; temperature has separate Celsius/Kelvin/Fahrenheit transformations.
- `science(text, degrees)`: parses a limited mathematical expression grammar; it does not evaluate arbitrary JavaScript. It rejects malformed/non-finite expressions.
- `wt(a, b)`: formats weights in metric or imperial display units, using `LB = 0.45359237` kg per pound.
- `ymd(a, b)`: calculates whole years, months and remaining days using UTC dates.

## Verified formula examples from the shared helper and test fixtures
- Loan repayment: `pmt` helper as defined above. The test fixtures include mortgage, loan, auto-loan and amortization worked examples. Verify each calculator's rate conversion and period count in `pipeline/toolbox.py` before reusing the helper formula.
- Compound growth: `grow` helper uses end-of-period regular contributions. Confirm contribution timing, compounding frequency and any initial/final period assumptions for each calculator before describing its output.
- Unit conversion: base-unit ratio conversion; temperature is handled separately rather than by multiplying a fixed unit ratio.
- Scientific calculator: parser supports arithmetic, powers, factorials, parentheses, sin/cos/tan, square root, log, ln, pi and e. Trigonometric input may use degrees; check the caller's flag.

## Formula documentation standard
For each calculator, add a row or section only after tracing its exact implementation in `pipeline/toolbox.py`. Record:
- Page slug and user-facing calculator name.
- Formula in mathematical notation or precise pseudocode.
- Meaning and unit of every input and output.
- Rate/period convention (e.g. annual nominal rate converted to monthly periodic rate).
- Timing assumptions (beginning/end of period, inclusive/exclusive dates).
- Rounding and formatting behaviour.
- Validation limits, zero cases, negative values and other edge cases.
- Worked test vector and independently calculated expected result.
- Reference source, jurisdiction and access/review date where applicable.

## High-impact review cautions
- Tax calculators are jurisdiction- and tax-year-dependent. Do not present a generic bracket table as current tax advice.
- Health and body metrics are estimates, not diagnoses or personal medical advice. State limitations and avoid prescriptive claims.
- Pregnancy, ovulation and period estimates are approximate and should explain uncertainty.
- Financial outputs depend on assumptions and are not personalised financial advice. State whether fees, tax, compounding, payment timing and rate changes are excluded.
- Unit conversions must state the chosen unit definitions and avoid mixing US and imperial measures.
- Date/time calculations need explicit timezone, leap-year and daylight-saving handling.

## Current coverage status
The test harness provides worked-answer vectors and refusal cases, and asserts that every calculator exported by `tests/dump.py` has a worked-answer test. This is regression coverage, not a completed independent formula audit. BMI is excluded by the extractor and needs its own test path if it is to be covered equivalently.
