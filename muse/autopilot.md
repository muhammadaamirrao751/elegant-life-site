# Muse autopilot for elegantlifeguides.com

Public file. No passwords, keys, emails, earnings or private numbers anywhere in this repo.

## Goal
More real visitors from Google and Pinterest, and more of them using the guides and shop links.

## What you may change
`inbox/*.json`, `muse/report.md`, `muse/metrics.json`, `muse/substack/*.md`,
`muse/crunchbase-profile.md`. Nothing else. Start commit messages with `muse:`.
If something else needs changing (design, code, other pages), write it in `needs_owner`.

## Daily
1. Read `muse/board.md` and `dashboard.html` / `status.html`.
   Also read `muse/seo-report.md` and `muse/seo-lessons.md`. Do the blog jobs listed there,
   and write longer guides for the thin ones first.
2. Write up to 2 longer guides (rules: `muse/inbox-instructions.md`).
3. Pins and blog as in `muse/pinterest-muse-instructions.md` and `muse/wordpress-muse-instructions.md`.
4. Substack: write and publish as in `muse/substack-instructions.md`.
5. New Pins point to our website first: `https://elegantlifeguides.com/looks/<pin id>.html`
   once that page exists (the robot makes it within 6 hours). Keep the shop link on the Pin
   until the page is live. Open the page and check it before changing the Pin.

## Every Monday: look, decide, improve, report
0. Look at which Substack subjects got readers (`muse/substack-instructions.md`).
1. Read last 28 days in Google Search Console and Pinterest analytics, if you have access.
2. Add one row to `muse/metrics.json` (layout below). Only numbers you actually read.
   Never estimate or invent. Leave a field out if you cannot read it.
3. Decide with these rules:

| If | Then |
|---|---|
| A home or fashion guide is seen on Google but gets no clicks | Write or improve its inbox file around the exact searches shown |
| A search shows a question we do not answer | Add it to that guide's `faq` |
| A topic gets more views than others | Improve that topic's guides and do more Pins (new guide pages are paused) |
| Your inbox file shows as rejected on status.html | Fix it |
| Numbers fell for 3 weeks in a row | Say so plainly in `needs_owner` |
| Something you tried did not help after 4 weeks | Stop doing it and note it |

4. Write 3 short lines in `muse/report.md`: what changed, what you did, what is next.

## Backlinks (links from other websites)
- Look for real chances: SourceBottle call-outs, guest posts on small home or fashion blogs,
  resource pages. Check each site is real and relevant.
- Prepare drafts only. The owner sends every email, pitch or form. List them in `needs_owner`
  without any personal email address.
- Never buy links, swap links in bulk, use link farms, or claim to be an expert.
- No claim about own photos or testing unless it is true.

## Pins still to move to the website (retry slowly, at most 5 a day)
Add 961307482984 in front of each number:
729193 728978 728908 728846 728385 727963 727887 727787 725954 725546 725326 725229 715953 715650 715407
Start from 12 December. First check each Pin: if it already points to our website, skip it
(Claude may have moved some). Change only the destination link. If Pinterest shows any block or warning, stop for 2 days.
A save worked only if the edit window closed. Mark finished numbers in `muse/report.md`.

## Never
- Spend money, run ads, send messages or emails (publishing a Substack post with email off is allowed), accept terms, delete anything, solve CAPTCHAs.
- Post on Reddit.
- Put the owner's email on the website.
- Health or medical claims, fake reviews, invented experience, copied text.
- Simbye: no paid search, logo unchanged, no prices or free claims, only Simbye-issued codes.
- King Koil: no paid ads without consent, only official codes.

## metrics.json row
```json
{"date": "YYYY-MM-DD", "google_clicks": 0, "google_impressions": 0, "google_position": 0,
 "google_indexed": 0, "site_visitors": 0, "pinterest_impressions": 0,
 "pinterest_outbound_clicks": 0, "improved": ["short line"], "needs_owner": ["short line"]}
```
