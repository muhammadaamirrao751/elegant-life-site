---
name: keyword-radar
description: Set up, fix or extend "Keyword Radar", a free Chrome/Edge extension (bundled) that collects ChatGPT's searches and answer topics, combines them with Google, Bing, Yahoo, DuckDuckGo, Brave, YouTube and Amazon suggestions, groups and scores the keywords, rates difficulty, lists Reddit and Quora discussions, compares competitors and checks them against a website or WordPress blog. Use it whenever the user mentions Keyword Radar, keyword research from ChatGPT, search_model_queries, keyword clusters, wants the extension installed, changed or debugged, or says ChatGPT results are missing from the report, even if they do not say "skill".
---

# Keyword Radar

A working extension lives in `assets/extension/` (version 1.11.0). Change that code; do not start over.

Confirmed working in the user's Chrome: the report, competitor comparison, automatic difficulty ratings and the Reddit and Quora discussions (version 1.11.0).

## How the user wants it
- One step per search: the user types only the keyword itself (in ChatGPT, or in the report's box) and the report appears. Never ask them to type an extra word or letter, and do not add steps. The address-bar `k` shortcut in the code is optional, not the way to present the tool.
- Never add a-z letters to searches, and never let the `k` shortcut become part of the keyword. Letters pull in junk like "cars that start with k".
- The report is one combined result: ChatGPT plus the other sources. A source that returns nothing is shown as 0, never silently dropped.
- Professional-looking dashboard, plain language, free (no paid API).
- Things happen by themselves: no extra button or page to open. Show words, not dashes, when something is empty.
- Wants it as useful as possible against Semrush and Ahrefs. Be straight: no backlink or traffic data.

## Files
| File | Job |
|---|---|
| `core.js` | sources, filtering, grouping, reading a ChatGPT chat, site scan, comparison |
| `content.js` | runs on chatgpt.com, notices a finished answer, sends the data |
| `background.js` | opens the report, handles the address-bar shortcut |
| `report.html/.js/.css` | dashboard, opportunities table, websites and competitors, search-number upload, rating runner |
| `serp.js` | reads a Google results page and rates difficulty |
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
- No search volumes unless the user uploads a Keyword Planner or Search Console CSV (tested with a sample file only). No backlinks or competitor traffic.
- Difficulty is our estimate from Google page one, run in background tabs after each search. Google may ask for a robot check; the tool stops for a day. Never bypass it.
- `serp.js` also saves Reddit and Quora results from page one (`levels[keyword].seen`). Reddit/Quora, Pinterest, Instagram, Threads and X all refused or errored when fetched signed out (tested Dec 2026); do not get around their blocks.
- Google shows comment counts instead of an address on Reddit results; `KW.resultDomain` reads the site name from the result text.
- Each search also opens "<keyword> reddit" and "<keyword> quora" on Google (`#keywordradar-talk`), saved in storage `talk`. Google writes non-breaking spaces in "Reddit · r/x" and a bare "Quora"; test label reading on a real page, not only typed strings.
- Keep search global (google.com, US-English sources). The user rejected a country setting.
- Never replace a saved site scan with a much smaller one (`KW.better`); sites often refuse part of a scan.
- Ratings must start by themselves whenever a report shows unrated keywords (`autoRate`), not only after a new search.
- Pinterest and social sources were left out: unproven without login. Add Pinterest only if it returns results in the user's Chrome.
- Do not rate from fetched Bing pages: for long phrases Bing returned unrelated results. DuckDuckGo, Yahoo and Brave blocked fetches.
- Google hides result links behind `/goto`, so `serp.js` reads the site from the `cite` line, and turns `#keywordradar` into `#keywordradar=`. Check a real page before changing it.
- ChatGPT and Facebook restrict automated collection; use lightly.
- Website scan stops at 300 pages; matching is by words.
