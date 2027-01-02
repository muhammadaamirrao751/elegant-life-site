# Start here

Owner's rule: when he says "read the start here file", read this, then tell him in short, simple English which pages are live, which are left, and what is next.

## Where everything is

| File | What it is for |
|---|---|
| `PAGE_CHECKLIST.md` | Every page in order. Ticked = rewritten and live. Not ticked = still to do. |
| `RESEARCH_BANK.md` | Sources found ahead of time, by code. |
| `PLAN_36_DAYS.md` | The method: page structure, word ranges, research steps, checks. |
| `pipeline/research.py` | The text, questions and references of the finished pages. |
| `SYSTEM.md`, `PROJECT_CONTEXT.md` | How the site is built, and older notes. |

## Each day, when he says start

1. Take the first ten pages without a tick.
2. For each page, one at a time: open its saved sources and check them. If it says STILL NEEDED, do the research first.
3. Check its real search phrases in Search Console. Use them only where they read naturally.
4. Write it in our own words, by the structure in the plan. Guides 1,500 to 2,000 words, calculators 800 to 1,200. No padding.
5. Run the tests, publish, and look at the live page.
6. Run `cd pipeline && python3 checklist.py`, then commit. The ticks update by themselves.
7. Add one line to the log in the plan.

If fewer than ten are finished, tick only those. The rest stay open for the next day. Never rush a page to reach ten.

## Ask him first

- Asking Google to recheck any page.
- Merging two pages that do the same job (marked ASK OWNER).
- Spending, sending, deleting, accepting terms, or new pages.
