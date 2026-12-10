# SEO mistakes we made, and the permanent fix

Public file. No passwords, keys, emails or private numbers.

| Date | Mistake | Why it happened | Permanent fix |
|---|---|---|---|
| 11 Dec 2026 | Sitemap could not be read | One missing `+` in `generate.py` | Fixed; `seofix.py` rewrites the sitemap each build; `monitor.py` blocks a broken one |
| 11 Dec 2026 | Email link looked broken to crawlers | Cloudflare hides email addresses | `seofix.py` marks those pages |
| 11 Dec 2026 | Short page descriptions | No minimum length | `seofix.py` lengthens them |
| 11 Dec 2026 | Articles without Article schema or date | Not in the templates | `seofix.py` adds them |
| 11 Dec 2026 | Page without share tags | Hand-made page | `seofix.py` adds them |
| 11 Dec 2026 | Links to moved source pages | Other websites moved their pages | `seoguard.py` updates them daily (`data/link_fixes.json`) |
| 11 Dec 2026 | No links inside guide text, same link words | Only "related" cards | `readnext.py` adds links with varied words |
| 11 Dec 2026 | Blog: links to posts that do not exist | Link written before the post existed | Open every link before publishing; guard reports broken ones |
| 11 Dec 2026 | Blog: short excerpts | No minimum length | Excerpt 120 to 155 characters; guard reports short ones |

## How the loop runs
1. Every rebuild (about every 6 hours): `seofix.py` repairs the website.
2. Every day: GitHub runs `seoguard.py`, repairs what it safely can and writes `muse/seo-report.md`.
3. Muse reads that report and does the jobs listed for it, inside its allowed folders and blog.
4. A new kind of error: add a row here and a rule in the code.
