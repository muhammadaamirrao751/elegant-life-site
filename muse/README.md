# Muse instructions: Elegant Life

This folder holds the master instructions for the two Muse agents that run Elegant Life.
Claude and both Muses should read from here; this is the single source of truth.
Updated: 5 Dec 2026.

| File | Agent | Its job |
|------|-------|---------|
| pinterest-muse-instructions.md | PIN Muse | Designs and posts 54 new Pinterest pins a day (18 per board) on pinterest.com/raotraders429, in the rotating INN SHORT-level infographic style. Writes each pin description in the exact format the website reads. |
| wordpress-muse-instructions.md | BLOG Muse | Turns the strongest new pin topics into 800+ word posts on elegantlifeofficial.wordpress.com (3 a day, 1 per board), embedding the pin and linking to its guide page. |

How it all connects:
1. PIN Muse posts a pin (description line 1 = guide headline + numbered steps).
2. Every 6 hours, this repo's pipeline (.github/workflows/update.yml) reads the board feeds and builds a guide page at https://elegantlifeguides.com/guides/<slug>.html.
3. BLOG Muse writes a deeper post on the topic, linking to the guide page and embedding the pin.
4. All three link to each other: Pinterest → guide page / blog → affiliate links (Sovrn now; Awin brands once approved).

Rules for changing these files:
- Change the instructions here (in GitHub), then paste the updated file to the Muse it belongs to.
- Note: this repo deploys the website, so files here can be read publicly at elegantlifeguides.com/muse/. Never put passwords, tokens or payment details in them.
