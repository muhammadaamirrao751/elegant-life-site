# Muse: longer guides for elegantlifeguides.com

Public file. No passwords or keys here.

## Your job, once a day
0. Read `muse/board.md` first. When you finish, add a short note to `muse/report.md`.
1. Pick up to 2 home or fashion guides that are not longer yet. A guide is already done if
   `inbox/<slug>.json` exists or its slug is listed in `pipeline/extras.py`.
   Guide names (slugs) are in `data/guides.json`. Beauty and health guides are not accepted.
2. Write one file per guide: `inbox/<slug>.json`.
3. Commit to the `main` branch. Add or edit files in `inbox/` and `muse/report.md` ONLY. Never change any other file.
   Start each commit message with `muse:`.

## File layout
```json
{
  "sections": [
    ["A question people search for?", ["First paragraph.", "Second paragraph."]],
    ["Another useful question?", ["A paragraph."]]
  ],
  "faq": [
    ["Short question?", "Short direct answer."],
    ["Another question?", "Answer."],
    ["A third question?", "Answer."]
  ],
  "related": ["another-guide-slug", "a-second-guide-slug"]
}
```

## Rules (the robot rejects files that break them)
- 2 or 3 sections, 2 to 4 questions, 2 or 3 related guides, 200 to 700 words in total.
- Plain text. No links, HTML, emails, prices, percentages, offers or discount codes.
- No health or medical advice. No "free", "guarantee" or "cheapest".
- Never claim you or the owner tested or tried something.
- Simple English, true and general advice, written fresh. Do not copy other websites.

## Check your work
The robot runs every 6 hours. https://elegantlifeguides.com/status.html shows how many
files were accepted and names any rejected file with the reason. Fix rejected files.
