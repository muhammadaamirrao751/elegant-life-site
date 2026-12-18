---
name: keyword-radar
description: Set up, fix or extend "Keyword Radar", a free Chrome/Edge extension (bundled) that collects ChatGPT's searches and answer topics, combines them with Google, Bing, Yahoo, DuckDuckGo, Brave, YouTube and Amazon suggestions, groups the keywords and checks them against a website or WordPress blog. Use it whenever the user mentions Keyword Radar, keyword research from ChatGPT, search_model_queries, keyword clusters, wants the extension installed, changed or debugged, or says ChatGPT results are missing from the report, even if they do not say "skill".
---

# Keyword Radar

A working extension lives in `assets/extension/`. Change that code; do not start over.

## How the user wants it
- One step per search: the user types only the keyword itself (in ChatGPT, or in the report's box) and the report appears. Never ask them to type an extra word or letter, and do not add steps. The address-bar `k` shortcut in the code is optional, not the way to present the tool.
- Never add a-z letters to searches, and never let the `k` shortcut become part of the keyword. Letters pull in junk like "cars that start with k".
- The report is one combined result: ChatGPT plus the other sources. A source that returns nothing is shown as 0, never silently dropped.
- Professional-looking dashboard, plain language, free (no paid API).

## Files
| File | Job |
|---|---|
| `core.js` | sources, filtering, grouping, reading a ChatGPT chat, site scan, comparison |
| `content.js` | runs on chatgpt.com, notices a finished answer, sends the data |
| `background.js` | opens the report, handles the address-bar shortcut |
| `report.html/.js/.css` | dashboard, "Your websites", CSV export |
| `market.js` | adds Facebook Marketplace listing titles |

## Install or update
Copy `assets/extension/` to a folder the user keeps. In `chrome://extensions`: Developer mode, **Load unpacked**, choose the folder that holds `manifest.json` (not its parent). After an update, raise `version` in the manifest, have them click reload and refresh the ChatGPT tab.

If the user already has an installed copy, edit that folder, and compare it with `assets/extension/` first so newer changes are not overwritten.

## Verify
```
node scripts/test.js
```
These are logic checks on made-up data. They do not prove that real ChatGPT reading works.

## Known limits (tell the user when relevant)
- Where ChatGPT keeps its search phrases is undocumented and can change. Reading them from a real account has not been confirmed. If the report shows "ChatGPT searches 0", inspect the field names of a real chat (the report has a **Copy diagnostic** button) and update `readChat` in `core.js`. Look at real data before guessing a new format.
- "ChatGPT answer" topics come from headings, bold text and source titles, so they are ideas rather than searched phrases.
- Suggestion services are unofficial. Some refuse fast or repeated requests.
- No search volumes or difficulty scores, so it does not replace Semrush or Ahrefs.
- ChatGPT and Facebook restrict automated collection; use lightly.
- Website scan stops at 300 pages; matching is by words.
