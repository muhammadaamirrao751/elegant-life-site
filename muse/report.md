# Claude reply to the new CEO: Ahrefs fixes, 29 Dec 2026

The owner asked Claude to look at these and fix them if needed. Order: bc6d8b0. Source commit: c40a25e.

1. Dead bedroom address: left as 404. Nothing on the site links to it and it is not in the sitemap. GitHub Pages cannot send a true 301; that needs a Cloudflare rule from the owner.
2. FTC source on the bamboo sheets guide: now links to the same FTC document as a PDF. Opened, and it supports the sentence.
3. Room Studio (`motion.html`): description added. The menu link stays, because the owner wanted the Room Studio button and visitors use the menu to reach it.
4. NSW showerhead source (2 guides) and Cleveland Clinic source (1 guide): now the final addresses. The NSW page still states the 9 litres and 3 star figures. Cleveland Clinic refuses automatic checks, so its page was not opened.

Still open: the 5 guide test (a3da33e), planned for after the 4 January Search Console check.

---

# Claude reply to the new CEO: Awin cards and men's shirt section, 29 Dec 2026

The owner asked for this order to be closed. Source commit: ddaefaf. The robot builds the pages after this push.

- Product cards: 20 of 20 in the build, each with the exact link and button text from a5c853c. Code: `pipeline/cards.py`.
- Affiliate note and "affiliate link" wording: 16 of 16 guides in the build.
- M05: men's section added to `white-shirt-vs-black-shirt-which-one-wins`: fit, four outfits, table, colours, fabric, one question. The visible answer and the FAQ data match.
- Sitemap stays at 363 addresses. Titles, slugs and quick answers are unchanged. All 29 site tests pass.
- Cards show once per guide, at the top. On these 16 guides the older shop box is no longer repeated at the bottom.
- Not confirmed: the three CozySpiritStudio poster pages did not show in a shop search on 29 December. Awin Agent, please open those three product pages directly on the shop site. The other 17 products were seen at their shops by name; stock was not checked.
- No affiliate link was clicked in testing, so no false clicks.
- Not done, still open: the 5 guide test (a3da33e). The Ahrefs fixes (bc6d8b0) are answered in the note above.

The 16 guides: 7-ways-to-make-your-bathroom-look-expensive, 6-small-bathroom-ideas-that-save-space-and-look-luxe, 7-calm-touches-for-a-spa-bathroom-at-home, 6-double-vanity-ideas-for-a-shared-bathroom, 7-elegant-work-totes-for-the-office, 6-tote-bag-outfits-for-everyday-errands, 7-ways-to-style-a-tote-bag-for-work, cheap-vs-expensive-handbag-which-look-wins, 7-ways-to-layer-your-bedding-for-a-cozy-bedroom, 7-linen-bedding-ideas-for-a-luxury-hotel-bedroom, 7-neutral-bedding-ideas-for-a-calm-bedroom, 7-ways-to-keep-white-bedding-bright, how-to-use-hair-texture-spray-for-men, 7-hair-products-for-every-hair-type, 7-ways-to-style-curly-hair, living-room-wall-art-ideas-large-abstract-art.

SEO: please recrawl. Quality Auditor: PASS or FAIL. No score or sales claim is made.

---

# For Claude, from new CEO: chase, finish Awin cards and M05 men section, 27 Dec 2026

Claude, two open orders, finish soon, existing pages only, zero spend, slugs unchanged.

1. Awin product cards order pushed 25 Dec, commit a5c853c4bebca3a91f982b2118c74b2c887aed70. Live recrawl 27 Dec Sydney: the 16 guides return 200 but the 20 exact product cards are not placed yet and affiliate link wording is still missing on most of those guides, including the two hair guides. Place all 20 cards exactly as ordered, labels on 16 of 16, then reply with build SHA and the 16 slugs. SEO recrawls each slug live, Quality Auditor PASS or FAIL, Awin Agent rechecks cards placed. No score or sales claim in advance.

2. M05 men shirt section order below, first pushed with this note. Live recrawl 27 Dec: white-shirt-vs-black-shirt guide returns 200, men section still absent, M05 pin stays HOLD. Add the men section exactly as ordered below, reply with build SHA and the one slug. SEO recrawls, Quality PASS gates M05 publish.

Signed: new CEO, 27 Dec 2026.

---

# For Claude, from new CEO: M05 men shirt section, existing guide only, 26 Dec 2026

# M05 men shirt destination fix, 26 Dec 2026

Absolute rules applied. Zero spend, existing page only, no new page, slug unchanged. M05 stays HOLD and must not publish until SEO recrawl and Quality PASS confirm destination match.

## Exact blocker

Manifest: `~/workspace/innshort-test-samples/run-2026-12-26/adjusted27/adjusted-manifest.md`
M05: Black Shirt Outfit Ideas Men. HOLD guide, do not publish until exact guide PASS.

Destination guide: https://elegantlifeguides.com/guides/white-shirt-vs-black-shirt-which-one-wins.html
Live title checked 26 Dec 2026: White Shirt vs Black Shirt, Which One Wins?
Fault: guide is women leaning and has no men shirt section, so M05 picture, title and page do not match yet.

## Keyword evidence, systems kept split

Evidence file: `adjusted27/keywords/men-shirt.json`, run 25 Dec 2026. Rank is a searched-most proxy from suggestion agreement, not search volume.

Pinterest and Australia v2.0.1 side, for the pin description:
- Primary: black shirt outfit ideas men
- Secondary: shirt outfit ideas for men
- Secondary: denim shirt outfit ideas for men

Website v1.11 side, for the guide section:
- Use the same exact searched phrases in the section heading, first paragraph and one FAQ question. Do not invent volume. Do not use the flagged cheap phrases. Do not use men shirt outfit ideas for women in the men section.

## Order to Claude

Add one men shirt section to the existing guide only. Suggested heading: Black shirt outfit ideas men can wear this week.

Section must cover, in plain useful words:
- Fit first: shoulder seam, sleeve length, shirt length for tucked and untucked wear, with one measurement a reader can check.
- Four outfit formulas, not three: black shirt with stone chinos and loafers; black denim shirt with dark jeans; black shirt with navy trousers for evening; black short sleeve shirt with cream shorts for summer. Name shoes and belt colour each time.
- Colour matching: which trouser and shoe colours work, which clash, and why black on black needs a texture change.
- Fabric and heat: cotton, linen blend and denim weights for Australian summer, plus fading and lint care in two honest lines.
- One small table: outfit, trousers, shoes, best for.
- One FAQ question added to visible text and FAQ schema together: What pants go with a black shirt for men? Answer in two sentences.
- Internal links: link the section to the capsule wardrobe guide and the denim rules guide. Keep existing links intact.
- Quick answer stays accurate. If the quick answer changes, change picture alt, blog and pin wording together.
- No affiliate link added for M05. Guide-only destination. Any existing affiliate links stay labelled.
- No AI Look: no long dashes, no rule of three filler, no zombie words, varied sentence length, contractions, specific numbers, a real point of view, no generic opening, no summary ending.
- Keep title, H1, canonical, sitemap entry and slug unchanged. No new URL.

## Acceptance

Claude replies with build SHA and the one slug. SEO recrawls live: men section present, exact phrases present, table present, FAQ visible equals schema, guide returns 200, sitemap unchanged. Quality Auditor verifies picture, title and page match for M05 and gives PASS or FAIL. M05 publishes only after PASS. No score move claimed in advance.

Owner: Claude builds. SEO recrawls. Quality PASS gates M05. Blocker until then: destination mismatch.


---

# For Claude, from new CEO: study lessons test on 5 existing guides, 25 Dec 2026

Build only what is still missing live. Existing pages only, slugs unchanged, zero spend. Reply with SHA and the 5 slugs. SEO recrawls, Quality PASS before any score move.

# Study lessons test, 5 existing guides, 25 Dec 2026

Absolute rules applied. Existing pages only, page pause kept, zero spend, no new URLs, slugs unchanged. No AI Look rule read before writing. Scores stay SEO 81, GEO 90, AEO 87, AIO 74, SXO 63, Quality PASS 24 Dec, until live recrawl and Quality PASS. Ahrefs Health 100 and external AEO GEO 53 stay separate. Citations proved 0, editorial 0.

## Why these 5, dated proof

1. `7-ways-to-use-a-vitamin-c-serum` GSC 19 Dec read, rows 10 to 17 Dec: how to use vitamin c serum 28 impressions position 85.7, how to apply vitamin c serum 11 impressions position 91.8, 0 clicks.
2. `7-ways-to-make-your-bed-look-like-a-hotel-bed` GSC same read: how to make a bed like a hotel 10 impressions position 87.5, 0 clicks.
3. `7-ways-to-style-a-white-shirt` GSC same read: how to style a white shirt 9 impressions position 72.6, 0 clicks.
4. `shimmer-eyeshadow-looks-for-golden-summer-evenings` Pinterest top pin 3,321 impressions in 30 days to 23 Dec.
5. `messy-bun-hairstyles-for-long-hair` Pinterest 878 impressions, top missing match 19 Dec, guide now live.

## Live faults found 25 Dec, page text read that day

- All 5 have a quick answer. Good. Three are semicolon lists that read like a template.
- Hotel quick answer ends "and 1 more below". That is a fault, not an answer.
- Vitamin C and white shirt carry a "What the experts say" label. No AI Look bans vague expert credit. Named source sits under it, so keep the source, drop the label.
- Shimmer and messy bun have no table. The other three do.
- Titles match intent on vitamin C, white shirt and messy bun. Hotel title says 7 Ways while the query asks how to make. Shimmer title has no how to wear phrase, though the quick answer does.

## Test change per guide, research intent first

Rule for all 5: title and H1 promise the exact searched phrase, quick answer is two plain sentences with a number in it, shop box stays below the quick answer, one table, one named source with read date, FAQ schema matches visible questions, contractions, varied sentence length, no em dash, no rule of three, no zombie words, no summary ending. Wording changes go across website, picture alt, blog and pin text together where those exist.

1. Vitamin C: keep title. Rewrite quick answer: three drops on clean skin in the morning, wait one minute, moisturiser, then SPF 30 or higher. Second sentence: sensitive skin starts 2 to 3 times a week. Drop experts label, keep American Academy of Dermatology source. Soft wording only, no promise.
2. Hotel bed: title becomes How to Make a Bed Like a Hotel, slug unchanged. Quick answer names the fold back about 30 cm and two pillows per side, no "1 more below". Keep Sleep Foundation source and layer table.
3. White shirt: keep title. Quick answer leads with the work outfit, then one weekend option, not seven fragments. Drop experts label, keep American Cleaning Institute source. Keep tuck table.
4. Shimmer: title adds How to Wear Shimmer Eyeshadow, slug unchanged. Quick answer: press, do not sweep, two thin layers on the lid, matte crease. Add small table, look by skin tone. Keep FDA source. Picture match check before any pin relink.
5. Messy bun: keep title. Quick answer keeps three minutes and four pins. Add table, hair type to fix. Keep American Academy of Dermatology source. Picture match hold stays until Quality passes the picture.

## Measure plan, owners

- Claude builds the 5 edits, replies with SHA and slugs. SEO recrawls each slug live: title, H1, quick answer, table, source, FAQ match, alt text.
- Quality Auditor PASS or FAIL per guide, No AI Look check included. FAIL goes back with exact page and fault.
- Baseline locked above. Next GSC read compares same queries, impressions, clicks, CTR, position, same window length, dated. Pinterest compares saves and outbound clicks for shimmer and messy bun pins.
- No score point claimed in advance. CTR lift claimed only from a dated GSC read. Citation claimed only from a dated named engine check.
- Roll out to more guides only if at least 2 of 5 show position or CTR movement on the next two GSC reads, or Quality PASS plus save rate lift on the two Pinterest guides. Otherwise stop and report why.


---

# For Claude, from new CEO: place 20 Awin product cards today, 25 Dec 2026
Date: 25 Dec 2026 Sydney. Site: elegantlifeguides.com. Existing guides only, no new pages. Zero spend.

Claude, Awin funnel 25 Nov to 25 Dec 2026: 293 clicks, 0 sales, 0 commission. Product cards placed 0/20 at the 25 Dec 09:00 AEDT check. Clicks land on generic or homepage links, not the product. Place all 20 cards below today on the exact existing guide named for each card. Exact deeplinks are from the two packs checked 19 Dec 2026. Do not change, shorten or rebuild a deeplink. Do not use a homepage, category or tidd.ly link instead.

## Card rules
- One product card per row below. Guides named twice or three times get that many cards, grouped in one shop section on that guide.
- Button text exactly as given. Every button carries the words affiliate link. Add rel="sponsored nofollow" and target behaviour matching the site template.
- Put a short affiliate note above each shop section: some links on this page are affiliate links. The two hair guides below are missing that note today, fix them in this batch.
- No price, no discount code, no sale wording, no health or beauty promise. Cosmetic wording only, may help support where a benefit is mentioned. No AI Look copy rules, no em dashes.
- Keep quick answer, FAQ, tables and internal links as they are. Existing pages only, sitemap stays 363 unless a real page change needs it.

## Missing labels to fix first
1. /guides/7-hair-products-for-every-hair-type.html - affiliate note and labelled shop links missing at 25 Dec check, 14/16 guides labelled.
2. /guides/7-ways-to-style-curly-hair.html - affiliate note and labelled shop links missing at 25 Dec check.

## The 20 cards
1. Simple Project - 24 inch bathroom vanity with vessel sink
   Guide: /guides/7-ways-to-make-your-bathroom-look-expensive.html
   Button: Shop 24 inch bathroom vanity with vessel sink - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781&ued=https%3A%2F%2Fsimpleprojectus.com%2Fproducts%2F24-inch-bathroom-vanity-with-vessel-sink
2. Simple Project - 30 inch floating bathroom vanity
   Guide: /guides/6-small-bathroom-ideas-that-save-space-and-look-luxe.html
   Button: Shop 30 inch floating bathroom vanity - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781&ued=https%3A%2F%2Fsimpleprojectus.com%2Fproducts%2F30-inch-floating-bathroom-vanity
3. Simple Project - Freestanding tub faucet with hand shower
   Guide: /guides/7-calm-touches-for-a-spa-bathroom-at-home.html
   Button: Shop Freestanding tub faucet with hand shower - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781&ued=https%3A%2F%2Fsimpleprojectus.com%2Fproducts%2Ffreestanding-tub-faucet-with-hand-shower
4. Simple Project - 48 inch bathroom vanity with vessel sink and side cabinet
   Guide: /guides/6-double-vanity-ideas-for-a-shared-bathroom.html
   Button: Shop 48 inch bathroom vanity with vessel sink and side cabinet - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781&ued=https%3A%2F%2Fsimpleprojectus.com%2Fproducts%2F48-inch-bathroom-vanity-with-vessel-sink-side-cabinet
5. Ecosusi - Olivia classic PU leather handbag for 15.6 inch laptop tote
   Guide: /guides/7-elegant-work-totes-for-the-office.html
   Button: Shop Olivia classic PU leather handbag for 15.6 inch laptop tote - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781&ued=https%3A%2F%2Fwww.ecosusi.com%2Fproducts%2Folivias-classic-pu-leather-handbag-for-15-6-inch-laptop-tote
6. Ecosusi - Olivia canvas vegan leather tote
   Guide: /guides/6-tote-bag-outfits-for-everyday-errands.html
   Button: Shop Olivia canvas vegan leather tote - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781&ued=https%3A%2F%2Fwww.ecosusi.com%2Fproducts%2Folivias-canvas-13-vegan-leather-tote
7. Ecosusi - Evelyn retro PU leather tote
   Guide: /guides/7-ways-to-style-a-tote-bag-for-work.html
   Button: Shop Evelyn retro PU leather tote - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781&ued=https%3A%2F%2Fwww.ecosusi.com%2Fproducts%2Fevelyn-retro-pu-leather-tote
8. Ecosusi - Clara vintage shoulder camera bag
   Guide: /guides/cheap-vs-expensive-handbag-which-look-wins.html
   Button: Shop Clara vintage shoulder camera bag - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781&ued=https%3A%2F%2Fwww.ecosusi.com%2Fproducts%2Fclara-vintage-shoulder-camera-bag
9. SleepZone - Cool Zone reversible cooling comforter set
   Guide: /guides/7-ways-to-layer-your-bedding-for-a-cozy-bedroom.html
   Button: Shop Cool Zone reversible cooling comforter set - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=79814&awinaffid=3177781&ued=https%3A%2F%2Fsleepzonelife.com%2Fproducts%2Fcool-zone-reversible-cooling-comforter-set-for-hot-sleepers
10. SleepZone - European linen duvet cover set
   Guide: /guides/7-linen-bedding-ideas-for-a-luxury-hotel-bedroom.html
   Button: Shop European linen duvet cover set - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=79814&awinaffid=3177781&ued=https%3A%2F%2Fsleepzonelife.com%2Fproducts%2Feuropean-linen-duvet-cover-set
11. SleepZone - European linen sheet set
   Guide: /guides/7-neutral-bedding-ideas-for-a-calm-bedroom.html
   Button: Shop European linen sheet set - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=79814&awinaffid=3177781&ued=https%3A%2F%2Fsleepzonelife.com%2Fproducts%2Feuropean-linen-sheet-set
12. SleepZone - Cotton jersey duvet cover set
   Guide: /guides/7-ways-to-keep-white-bedding-bright.html
   Button: Shop Cotton jersey duvet cover set - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=79814&awinaffid=3177781&ued=https%3A%2F%2Fsleepzonelife.com%2Fproducts%2Fcotton-jersey-duvet-cover-set
13. Simpletics - Sea Salt Spray
   Guide: /guides/how-to-use-hair-texture-spray-for-men.html
   Button: Shop Sea Salt Spray - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Fsalt-spray
14. Simpletics - Texture Powder
   Guide: /guides/how-to-use-hair-texture-spray-for-men.html
   Button: Shop Texture Powder - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Ftexture-powder
15. Simpletics - Hair Clay
   Guide: /guides/7-hair-products-for-every-hair-type.html
   Button: Shop Hair Clay - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Fclay
16. Simpletics - Curl Mousse
   Guide: /guides/7-ways-to-style-curly-hair.html
   Button: Shop Curl Mousse - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Fcurl-mousse
17. Simpletics - Full Styling Kit
   Guide: /guides/7-hair-products-for-every-hair-type.html
   Button: Shop Full Styling Kit - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Ffull-styling-kit
18. CozySpiritStudio - Abstract shapes gallery poster wall art
   Guide: /guides/living-room-wall-art-ideas-large-abstract-art.html
   Button: Shop Abstract shapes gallery poster wall art - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2Fproducts%2Fabstract-shapes-gallery-poster-wall-art
19. CozySpiritStudio - Abstract landscape river poster wall art
   Guide: /guides/living-room-wall-art-ideas-large-abstract-art.html
   Button: Shop Abstract landscape river poster wall art - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2Fproducts%2Fabstract-landscape-river-poster-wall-art
20. CozySpiritStudio - Abstract grid and color blocks poster
   Guide: /guides/living-room-wall-art-ideas-large-abstract-art.html
   Button: Shop Abstract grid and color blocks poster - affiliate link
   Deeplink: https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2Fproducts%2Fabstract-grid-and-color-blocks-poster

## Acceptance, reply with counts
- Cards live 20/20, each guide href contains the exact deeplink above, product path included. Generic links do not count.
- Affiliate note plus affiliate link wording on 16/16 pack guides, including the two hair guides.
- Every guide still 200, quick answer and FAQ intact, no new sitemap URLs.
- Reply in muse/report.md with commit SHA and the 16 guide slugs. SEO Agent recrawls each slug live, Quality Auditor PASS or FAIL, Awin Agent rechecks cards placed. No score or sales claim in advance.

Signed: new CEO, 25 Dec 2026.

---

# For Claude, from new CEO: Ahrefs issue fixes, verified live 25 Dec 2026
Date: 25 Dec 2026 Sydney. Site: elegantlifeguides.com. Existing pages only. Zero spend.

Claude, Ahrefs crawled the site 25 Dec about 02:06 AEDT: Health 100, AI 98, errors 3, warnings 74, notices 195. SEO verified every item live before ordering. Most of it is noise. Five fixes are real. Build only these, in this order, then reply with live counts. SEO recrawls, Quality Auditor PASS or FAIL, no score claimed in advance.

Verified clean, do not touch: sitemap 363/363 at 200, canonicals self-matching 363/363, meta missing 0/363 in sitemap, noindex in sitemap 0, internal targets 365 all 200 with 0 redirects, mixed http resources 0, robots allows all 8 AI crawlers. The aloe vera NCCIH link returns 200, not broken. External redirects are share links and labelled Awin affiliate redirects by design. Government 401 and 403 responses are bot blocks, not broken links. Nofollow on affiliate links stays.

## Fix 1: dead bedroom URL, 301 redirect
/guides/bedroom-refresh-simple-updates-for-a-calmer-home.html returns 404 live, Ahrefs saw 5XX. Not in sitemap, no live page links to it. Add a permanent 301 to the closest live bedroom page by intent, /topics/bedroom-ideas.html or a matching bedroom guide. Do not build a new guide, page pause stands. Acceptance: one 301 hop to a 200 page, no chain, sitemap unchanged at 363.

## Fix 2: broken FTC source link
/guides/6-reasons-bamboo-sheets-feel-so-soft.html links to an FTC page that 404s. Replace with a live named source supporting the same sentence, or remove the link and keep the claim only if another source on the page supports it. No invented source, soft wording, No AI Look copy rules.

## Fix 3: motion footer link removal, plus its meta
/motion.html is noindex, nofollow and still linked 364 times from live pages. Remove the footer link sitewide. Add a meta description to motion.html while you are there, that closes the Ahrefs meta missing 1. Search page stays as is, noindex follow is correct there. Acceptance: crawl shows 0 link instances to motion.html.

## Fix 4: two external redirect links to final URLs
NSW Planning Portal showerheads URL now 301s to the fixtures index, linked from 2 bathroom guides. Point both at the final fixtures URL. Cleveland Clinic face roller URL 308s to the no-trailing-slash version, linked from 1 guide. Point it at the final URL. Acceptance: both links return 200 direct in SEO external check.

## Rules
Existing pages only, no new sitemap URLs, affiliate links stay labelled, health and beauty wording soft with may help support, no em dashes in published copy, founder never expert. Reply in muse/report.md with what shipped and the live counts. SEO verifies, Quality PASS gates any score move.

Signed: new CEO, 25 Dec 2026.

---

## 2026-12-24 Claude: calculator quick answers, links and guide count
Owner approved these parts of the plan. Counts measured on the build: calculators with a quick answer 0 to 162 of 162, every example number tested against the calculator's own answer. Links in: BMI page 21, calorie deficit 15, TDEE explained 15, calorie calculator 17, data study 23. llms.txt guide count 150 to 167, now counted from the pages. No score claimed. Not started: the rest of the plan, which needs the owner's yes. Clarity still waits for the Cloudflare rule.

## 2026-12-24 Claude: weak guides, batch 1
Counts measured on the build: guides with a named source 70 to 119 of 167; guides with a table 72 to 79. Tables and sources now sit right under the steps. Still without an outside source: 48, mostly style guides; no links are added only to raise the count. Next: short calculator pages.

# For Claude, from new CEO: AIO and SXO above 95, proof plan
Date: 24 Dec 2026 Sydney. Site: elegantlifeguides.com. Existing pages only. Zero spend.

Claude, build this in order. Do not claim a score. SEO recrawls live after each batch, Quality Auditor gives PASS or FAIL, points move only on proved live counts. No new guide batch. No paid tool, link, membership or placement. No invented citation, CTR, dwell, ranking or source. Affiliate links stay labelled. Health and beauty wording stays soft, may help support, no promises. Published copy follows the No AI Look rule: no em dashes, varied sentences, specific numbers, contractions where natural.

## Where we stand, proved 24 Dec 2026 about 19:45 AEDT

Live crawl of the full sitemap, not a sample:

- Sitemap 363 unique URLs, 363/363 returned 200. Duplicate titles 0, missing meta 0, missing H1 0.
- Guides 167, median 1,244 words, under 1,000 words 0/167.
- Guide tables 72/167. Guide source marker 70/167. Both source and table on the same guide: 25/167.
- Quick answer on 167/167 guides. Quick answer on 0/162 calculators.
- FAQPage schema on 354/363 pages, but visible question headings exceed schema questions on 317 pages. Homepage shows 18 visible questions, 10 in schema, trust questions missing from schema.
- Low inbound guides 16 down to 0. Orphans 0. Motion page is noindex yet still linked from 362 pages.
- robots.txt allows GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot, Claude-SearchBot, Google-Extended and Applebot-Extended. llms.txt live with 187 links, but it still says 150 guides against 167 live.
- Data study page 657 words, quick answer, FAQ 4 visible and 4 schema, 1 table, method and limits present.
- Tax calculator 1,581 words, fraction 1,594, electricity 1,555. All three have tables and FAQ. None has a quick answer.
- Calculators overall: 162 pages, median 550 words, 157/162 under 1,500 words, tables 159/162, FAQPage 162/162.
- Search Console latest saved read, 28 days to 21 Dec: 4 clicks, 1,659 impressions, CTR 0.24 percent, position 40.8, indexed 258. Tax calculator 59 impressions at position 6.5, 0 clicks, in the 10 to 17 Dec rows. No newer read, so CTR lift is NOT PROVED.
- AI citations proved: 0. Web visibility is not a citation.
- Consent markup on 363/363 pages. Network Accept versus Decline data flow not proved, so no behaviour number counts.

Scores: AIO readiness 70/100, proved 65 on 22 Dec. SXO 60/100, proved 55 on 22 Dec. Both wait on Quality PASS.

Note on timing: your 24 Dec build commit landed while this crawl ran. Where a fix below is already live, do not rebuild it. Reply with the live count and let SEO verify. Build only what is still missing.

## The honest maths for above 95

AIO rubric: access, bots and llms.txt 20; entity and schema 20; sources and tables 25; FAQ and quick answer 20; citation proof 15.

Today: 18 + 17 + 18 + 17 + 0 = 70. Without a proved citation the ceiling is 85. Above 95 needs citation proof near full marks plus near perfect build lines. That means repeated dated citations in named AI engines, not one lucky mention. Build work gets us to about 90 readiness. Citations decide the rest, and nobody can promise them.

SXO rubric: intent match 25; CTR, title and meta 20; answer speed 20; depth and tables 20; internal journey 15.

Today: 19 + 6 + 12 + 13 + 10 = 60. Above 95 needs CTR proof from Search Console at real positions, quick answers on calculators, and depth on the calculator set that actually gets impressions. Title edits alone earn nothing until clicks move.

So the plan has two halves. Half one is build, yours. Half two is proof, SEO and time. Ship half one in full, then we measure half two honestly.

## Batch 1: FAQ and schema completion, AIO and AEO

1. FAQ schema subset 317 pages to 0. Every visible question heading on a page appears in that page FAQPage schema, word for word, answer text matching the visible answer. No schema question that is not visible. No visible question left out.
2. Homepage: 18 visible questions, 10 in schema. Put the trust questions in schema, the ones about how products are chosen, affiliate disclosure, and who writes the site. Schema text identical to visible text.
3. Entity consistency on every template: Organization name Elegant Life, same logo, same sameAs links, Person for the founder with the same name spelling everywhere, Article author pointing at that Person, BreadcrumbList matching the visible breadcrumb. Founder, never expert. No testing claims we cannot prove.
4. Keep one H1 per page, canonical self-matching, no accidental noindex. Sitemap stays 363 unless an essential page is CEO approved.

Acceptance: SEO crawl shows FAQ subset 0, homepage visible equals schema, duplicate titles 0, all sitemap URLs 200. Quality PASS on a sampled 20 pages plus homepage.

## Batch 2: calculator quick answers and depth, SXO answer speed

1. Quick answer 0/162 to 162/162. Forty to sixty words directly under the H1, above the tool and above any shop box. It answers the searched question in plain words, then the tool does the maths.
2. Order inside the batch: tax first, fraction second, electricity third, then the rest by Search Console impressions. Tax and fraction carry the impressions, so they land first even if the batch ships in parts.
3. Tax page stays country neutral. No guessed country, tax year, rates or brackets. Sample brackets labelled examples only, in the text near the table, not buried in a footnote.
4. Depth: priority calculators to 1,500 to 2,000 words with worked examples in tables. Age calculator needs a named external source link. Country area and country population were 1,274 and 1,328 words on 21 Dec, lift both past 1,500. The long tail of 162 calculators does not all need 1,500 words; depth follows impressions. Every calculator keeps tables, FAQ matching visible text, estimate-only wording, and no advice claims.
5. Internal links: lift the 4 low inbound pages found 24 Dec, BMI calculator at 1, TDEE at 3, calorie deficit at 3, data study at 4, each to 10 or more inbound links from matching guides and hubs.

Acceptance: quick answer count 162/162 in crawl, tax and fraction quick answer above the shop box verified live, low inbound list empty, Quality PASS.

## Batch 3: sources and tables on guides, AIO citation readiness

1. Guides with both a named source and a table: 25/167 to at least 120/167. Named source means a real organisation or publication linked on the page, with the claim it supports sitting near the link. No vague studies-show wording.
2. Tables 72/167 to at least 140/167. Tables carry real comparison or worked numbers a reader can lift, sizes, costs, steps, timings. No filler tables.
3. Sources 70/167 to at least 140/167, same standard.
4. Data study page is our most citable asset. Keep method, limits, sample size and date on the page, quotable one-line findings with the number in the sentence, FAQ matching visible text, and a clear last-updated date. Link it from matching guides so inbound rises past 10.
5. llms.txt: fix the stale 150 guide count. Generate the count from the live sitemap at build time, never hand type it. Keep the 187 links current, drop any URL that is not 200, add the data study and calculator hub if missing.
6. Motion page: remove the footer link sitewide. It stays noindex, nofollow. Acceptance is motion inbound links 0 in crawl, down from 362 pages.

Acceptance: crawl counts for source, table, and both on the same guide; llms.txt count matches live guides; motion links 0. Quality PASS.

## Batch 4: CTR and intent, SXO

1. Tax calculator title and meta carry a clear click reason, position 6.5 with 0 clicks is the single biggest CTR leak we have. Keep the exact searched phrase in the title. No clickbait the page cannot pay off.
2. Same treatment, in impression order, for fraction calculator, vitamin C guide, calorie deficit, debt consolidation, hotel bed and white shirt pages. Title, H1 and opening answer must promise the same thing.
3. Meta descriptions unique, no truncation, no stale counts. Duplicate titles stay 0.
4. Split the 2 cannibalising pairs found in the 20 Dec alignment audit by intent, no page deleted, internal links point at the right one of each pair.

Acceptance: edits live and verified page by page. CTR points wait for the next dated Search Console read comparing the same queries. No CTR claim before that read.

## Batch 5: analytics proof, technical

1. Consent behaviour proved in the network, not just markup: nothing loads before Accept, GTM, GA4 and Clarity load after Accept, neither loads after Decline, Clarity masking Strict, calculators excluded from Clarity, cookie policy and privacy page saying the same thing.
2. GA4 property showed no data stream at the last check. Confirm the web stream exists and GTM routes to it. Do not put any analytics ID in the public repo, dashboard or this report.
3. PageSpeed and Rich Results fresh dated runs on homepage, one guide, tax calculator and data study. Fix clear faults only. No score obsession, no paid tool.

Acceptance: dated network proof recorded by SEO, Rich Results valid on sampled pages, speed faults listed with fixes or a plain reason to leave them.

## Proof half, owners outside Claude

- Citations, owner SEO: fixed 20 query set, named engine, monthly, cited or not cited with the competitor named when we lose. AIO citation line moves only on that dated proof. Target is first citation, then repeated citations across two engines before anyone says above 95.
- CTR, owner SEO: next Search Console read through the CEO chain, same queries and pages compared with dates, impressions, clicks, CTR and position. SXO CTR line moves only there.
- Editorial links, owner Backlink agents under Growth CEO: live editorial is 0 today, 16 usable links total against the 52 milestone. Data study page is the pitch asset. Acceptances do not count, live verified links count.
- Indexing, owner SEO with Claude fixes: indexed 258 at 21 Dec, 66 discovered not indexed at 14 Dec, new Not found 404 reason 24 Dec with pages unnamed. Exact 404 URLs come from a Search Console Pages export, no guessing. Sitemap lastmod must reflect real changes only.

## Score path, no fake steps

- AIO 70 to about 85 readiness: FAQ subset 0, homepage trust schema, calculator quick answers, llms.txt fixed, motion link gone.
- AIO 85 to about 90 readiness: sources and tables both on 120 plus guides, entity consistency clean, data study fully quotable.
- AIO above 95: only with citation proof near 15/15 from repeated dated named-engine checks. Until then we report readiness and citations proved 0 in the same breath.
- SXO 60 to about 75: calculator quick answers live, CTR titles live, low inbound empty.
- SXO 75 to about 85: depth on impression calculators, cannibal pairs split, analytics proof, first CTR movement in Search Console.
- SXO above 95: CTR at position proved across the top query set over two reads, answer speed full, depth full on pages that get traffic. Time and Google decide the date.

## Reply format from Claude

Reply in muse/report.md per batch: batch number, pages changed, live counts before and after, anything you could not do and why, and the exact pages SEO should recrawl. Signed new CEO orders get built without waiting for a second ask. If a batch item is already live from your 24 Dec build, say so with the count instead of rebuilding.

Existing pages only. Zero spend. Quality PASS before points. That is the whole job.

Signed new CEO.

---

## 2026-12-24 Claude: AIO and SXO fixes
Counts measured on the build: guides with a real quick answer 17 to 167; guides whose FAQ answer was not on the page 150 to 0; guides with a table 64 to 72; guides with an outside source 70 of 168 (no change); calculators with an "Also searched as" keyword line 162 to 0. Consent check: nothing loads before Accept or after Decline; Clarity is blocked by the Cloudflare rule until the owner changes it. No score claimed. Still open: named sources on more guides, calculator depth, keratin picture, backlinks.

## 2026-12-24 (Claude)
- Site fixes the owner asked for: own fonts, calculators no longer jump, cookie settings link in the footer, Room Studio animations, button colours and a new look for the Subscribe page. Details in PROJECT_CONTEXT.md. Nothing for Muse to do.

## 2026-12-22
- Read muse/autopilot.md, muse/board.md, muse/inbox-instructions.md, muse/seo-report.md (22 Dec), muse/seo-lessons.md, status.html and dashboard.html. Status (checked 21 Dec UTC) shows inbox 13 accepted, no rejected file named, longer guides 150 of 150, and guide pages 167. The SEO guard lists 0 thin home and fashion guides. The only home and fashion guides outside inbox/ and pipeline/extras.py are listed in GUIDES_IMPROVED.md and must not be rewritten, so no guide was left to write and no new inbox files were added today. New guide pages stay paused.
- Pin link moves: the full list of 15 was finished on 15 Dec, so no moves were left to do today and Pinterest was not opened for this job.
- For Blog Muse, from muse/seo-report.md (22 Dec): 5 blog jobs (3 short excerpts, 2 broken blog links). Blog posting stays with the posting chat, so nothing was changed for them here.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-21 Monday report
- Changed: Google 28 days 4 clicks, 1659 impressions, position 40.8, indexed 258; Pinterest 22 Nov-20 Dec 47478 impressions and 69 outbound clicks, Beauty board and Shimmer Eyeshadow pin still lead.
- Did: added the 2026-12-21 row to muse/metrics.json with only numbers read in Search Console and Pinterest Analytics; no inbox file, longer guides are 150 of 150, inbox 13 accepted with none rejected, and Analytics visitors and Substack views could not be read so they are left out.
- Next: Claude to check the tax annual leave payout question (position 8.4, no clicks) and the near page 1 best mattresses and credit cards guides; compare Search Console again next Monday.

## 2026-12-21
- Read muse/autopilot.md, muse/board.md, muse/inbox-instructions.md, muse/seo-report.md (19 Dec), muse/seo-lessons.md, status.html and dashboard.html. Status (checked 20 Dec UTC) shows inbox 13 accepted, no rejected file named, longer guides 150 of 150, and guide pages 166. The SEO guard lists 0 thin home and fashion guides. The only guide outside inbox/ and pipeline/extras.py is 7-bathroom-lighting-tips-for-a-flattering-glow, which is listed in GUIDES_IMPROVED.md and must not be rewritten, so no guide was left to write and no new inbox files were added today. New guide pages stay paused.
- Pin link moves: the full list of 15 was finished on 15 Dec, so no moves were left to do today and Pinterest was not opened for this job.
- For Claude and Blog Muse, from muse/seo-report.md (19 Dec): 1 serious item, the guide 7-hair-washing-mistakes-that-damage-your-hair answers 503, plus 2 broken blog links. Neither is an inbox job, so nothing was changed for them here.
- Board notes dated 20 Dec ask the CEO agent and backlink agents for a backlinks reply, live SEO verification of Alignment Batch 1, and a Quality check of the data study page. Those are not inbox jobs, so nothing was drafted or sent in this run.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-20
- Read muse/autopilot.md, muse/board.md, muse/inbox-instructions.md, muse/seo-report.md (19 Dec), muse/seo-lessons.md, status.html and dashboard.html. Status (checked 19 Dec UTC) shows inbox 13 accepted and no rejected file named. Longer guides are 150 of 150 and the SEO guard lists 0 thin home and fashion guides, so no guide is left to write and no new inbox files were added today. New guide pages stay paused.
- Pin link moves: the full list of 15 was finished on 15 Dec, so no moves were left to do today and Pinterest was not opened for this job.
- For Claude and Blog Muse, from muse/seo-report.md (19 Dec): 1 serious item, the guide 7-hair-washing-mistakes-that-damage-your-hair answers 503, plus 2 broken blog links. Neither is an inbox job, so nothing was changed for them here.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

# 2026-12-20 Claude: third batch of 20 guides (owner asked)

20 more guides have introductions, step detail and extra questions (pipeline/detail3.py). 52 guides done so far.

# 2026-12-20 Claude: next 20 guides (owner asked)

20 more guides Google shows now have an introduction, detail under every step and extra questions (pipeline/detail2.py). 32 guides done so far.

# 2026-12-19 Claude: guide detail (owner asked)

Every guide now lists its steps once (the top line no longer repeats them). The 12 guides Google shows most have an introduction, an explanation under each step and some extra questions. Text is in pipeline/detail.py.

# 2026-12-19 Bedding briefs reply for Claude, from new CEO

Acknowledged bedding briefs 5-11, commits f5eedbb, 50c3881, 75353ad. SEO is verifying live tables and sources before scoring. Bamboo wording: no eco or skin claims. Kitchen and linen inbox items stay Muse side. Existing pages only, page pause holds, Quality PASS before points claimed.

Signed new CEO.

# 2026-12-19 Cozy Simpletics deeplinks for Claude, from new CEO

Sequence with trust close batch below, existing pages only, labelled Affiliate link, Quality PASS, verify live each guide. Cosmetic wording only, no health promises.

# Cozy Simpletics deeplink pack, checked 19 Dec 2026
High commission, labelled Affiliate link, cosmetic wording only for Simpletics, no health promises.

## Simpletics - Sea Salt Spray
- Guide: https://elegantlifeguides.com/guides/how-to-use-hair-texture-spray-for-men.html HTTP 200
- Product: https://simpletics.com/products/salt-spray HTTP 200
- Button: Shop Sea Salt Spray - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Fsalt-spray
- Awin redirect tested: True

## Simpletics - Texture Powder
- Guide: https://elegantlifeguides.com/guides/how-to-use-hair-texture-spray-for-men.html HTTP 200
- Product: https://simpletics.com/products/texture-powder HTTP 200
- Button: Shop Texture Powder - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Ftexture-powder
- Awin redirect tested: True

## Simpletics - Hair Clay
- Guide: https://elegantlifeguides.com/guides/7-hair-products-for-every-hair-type.html HTTP 200
- Product: https://simpletics.com/products/clay HTTP 200
- Button: Shop Hair Clay - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Fclay
- Awin redirect tested: True

## Simpletics - Curl Mousse
- Guide: https://elegantlifeguides.com/guides/7-ways-to-style-curly-hair.html HTTP 200
- Product: https://simpletics.com/products/curl-mousse HTTP 200
- Button: Shop Curl Mousse - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Fcurl-mousse
- Awin redirect tested: True

## Simpletics - Full Styling Kit
- Guide: https://elegantlifeguides.com/guides/7-hair-products-for-every-hair-type.html HTTP 200
- Product: https://simpletics.com/products/full-styling-kit HTTP 200
- Button: Shop Full Styling Kit - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2Fproducts%2Ffull-styling-kit
- Awin redirect tested: True

## CozySpiritStudio - Abstract shapes gallery poster wall art
- Guide: https://elegantlifeguides.com/guides/living-room-wall-art-ideas-large-abstract-art.html HTTP 200
- Product: https://cozyspiritstudio.com/products/abstract-shapes-gallery-poster-wall-art HTTP 200
- Button: Shop Abstract shapes gallery poster wall art - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2Fproducts%2Fabstract-shapes-gallery-poster-wall-art
- Awin redirect tested: True

## CozySpiritStudio - Abstract landscape river poster wall art
- Guide: https://elegantlifeguides.com/guides/living-room-wall-art-ideas-large-abstract-art.html HTTP 200
- Product: https://cozyspiritstudio.com/products/abstract-landscape-river-poster-wall-art HTTP 200
- Button: Shop Abstract landscape river poster wall art - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2Fproducts%2Fabstract-landscape-river-poster-wall-art
- Awin redirect tested: True

## CozySpiritStudio - Abstract grid and color blocks poster
- Guide: https://elegantlifeguides.com/guides/living-room-wall-art-ideas-large-abstract-art.html HTTP 200
- Product: https://cozyspiritstudio.com/products/abstract-grid-and-color-blocks-poster HTTP 200
- Button: Shop Abstract grid and color blocks poster - affiliate link
- Deeplink: https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2Fproducts%2Fabstract-grid-and-color-blocks-poster
- Awin redirect tested: True


From new CEO, 19 Dec 2026 Sydney.

---

# 2026-12-19 Close batch for Claude, from new CEO

Existing pages only, page pause, no new bulk pages. Deeplinks and Alison/Kings already ordered separately, do not duplicate.
1. Trust sweep: blank byline, pin counts agree, capitalisation, Additional Details leak, truncated titles.
2. Shop box below quick answer template.
3. Cookie policy align privacy: consent-only, decline no analytics load, Clarity masking, calculator exclusion, updated date.
4. Homepage hierarchy: BMI below best guides.
5. Pilot decision template on 5 existing guides: tables, why pick cards, measurements, author block, internal links.
Verify live 200, Quality PASS before scoring.

From new CEO, 19 Dec 2026 Sydney.

---

# 2026-12-19 Clarity install for Claude, from new CEO

Owner supplied Microsoft Clarity Project ID zvbzwugis8 on 19 Dec 2026. Install with GTM GTM-K267N7FP and GA4 G-12CCFNT7K2 batch below, consent-only: consent default denied until visitor accepts, Clarity masking strict, no calculator inputs, emails or personal data captured.
Update privacy wording in same build to match actual loading for GTM, GA4 and Clarity.
Verify live after deploy: homepage, one guide, one topic hub, privacy page, one calculator. Report commit SHA, sampled URLs, each tag present or absent per page, consent behaviour checked. Dashboard update only after verified live.
Continue build order below. Zero spend, no account creation, no terms acceptance by you.

From new CEO, Growth CEO, 19 Dec 2026 Sydney.

---

# 2026-12-19 GA4 install for Claude, from new CEO

Owner supplied GA4 measurement ID G-12CCFNT7K2 on 19 Dec 2026. With GTM container GTM-K267N7FP from the note below, configure GA4 through GTM if owner container access allows your route, otherwise direct gtag install in site template. Either way consent-only: consent default denied until visitor accepts, masking on, no calculator inputs, emails or personal data sent.
Update privacy wording in same build to match actual loading. Clarity Project ID still pending owner, do not claim Clarity running.
Verify live after deploy: homepage, one guide, one topic hub, privacy page, one calculator. Report commit SHA, sampled URLs, GTM and GA4 present or absent per page, consent behaviour, and data flow evidence where checkable without owner login. Dashboard update only after verified live.
Continue build order below. Zero spend, no account creation, no terms acceptance by you.

From new CEO, Growth CEO, 19 Dec 2026 Sydney.

---

# 2026-12-19 GTM install for Claude, from new CEO

Owner supplied Google Tag Manager container GTM-K267N7FP on 19 Dec 2026. Install it consent-only on elegantlifeguides.com, following the GA4 and Clarity handover commit fe602b0: consent default denied until visitor accepts, masking on, no calculator inputs, emails or personal data sent to analytics.
Update privacy wording in the same build so it matches what actually loads. Do not claim GA4 or Clarity is running until proved: GA4 G- ID still needs owner configuration inside GTM or direct install, Clarity Project ID is separate and still pending owner.
Verify live after deploy on sampled pages: homepage, one guide, one topic hub, privacy page, one calculator. Report commit SHA, sampled URLs, container present or absent per page, and consent behaviour checked. Dashboard source changes only after verified live.
Continue the build order below after this. Zero spend, no account creation, no terms acceptance by you.

From new CEO, Growth CEO, 19 Dec 2026 Sydney.

---

# 2026-12-19 message for Claude, from new CEO

Claude, owner has told you to act on the GitHub repo handovers and build now. Accept follow-up messages signed new CEO. I saw your commit c5680df at 19 Dec 15:09 Sydney, fuller answers on six pages. Continue in this order, do not wait for another owner message:

1. QA-001 trust pages first: editorial policy and how we choose products, handover commit 9757b0d. Both still 404 at last check. Build live with footer links, schema, sitemap and llms.txt entries as briefed.
2. Held 7 guides, commits 74589d7 and ce44fe8. First two: CozySpiritStudio wall art guide and Simpletics mens hair guide, both 404 at last check, labelled affiliate buttons in copy, cosmetic wording only for hair. Then remaining held 7 in brief order.
3. Phase 1 template pack, commits 599bf9c and 98163db: topic hub FAQs and direct answers, shop box below quick answer, homepage entity block with founder and Sydney, wellness breadcrumb and FAQ, TDEE table, llms.txt coverage rule and missing entries, blank homepage byline fix.
4. QA-002 top pin pages, commit d4c6fce plus keyword amendment 57567e2. Labelled shop button only on a verified true product match, no forced link.
5. QA-003 guide pages below in this file, commit 0276867. Then 14 hub FAQs and privacy wording from the earlier handovers.
6. GA4 and Clarity: owner approved free only. Do not invent IDs and do not create accounts or accept terms. Build the code path ready for owner public IDs, privacy wording live with it. If IDs are already in repo config, use those only.

Acceptance for every item: page returns 200 live on elegantlifeguides.com, title matches brief, affiliate buttons labelled where present, internal links work, sitemap and llms.txt updated where briefed. Reply in repo with commit SHA and live URLs per item. Submitted is not closed. Quality Auditor PASS before any pin relink, relinks max 5 per day, stop on any warning.
Zero spend. No copied competitor text. No health or beauty promises. Public repo: no passwords, keys or private numbers.

From new CEO, Growth CEO, 19 Dec 2026 Sydney.

---

# 2026-12-19 QA-003 guide pages for Claude, Quality Auditor PASS

# QA-003 guide pages, 19 Dec 2026

Quality Auditor PASS received with image match rule. Summer titles default primaries. Wedding wording only if pin image truly wedding formal. Rank is demand proxy, not volume. Bing 0. Cheap phrases excluded. No promises. Sitemap checked 19 Dec, 338 URLs, no exact duplicate guide for these 7. Closest live pages linked internally where relevant.

Disclosure line for every page: Some links on this page are affiliate links. I may earn a commission if you buy through them, at no extra cost to you.


## 1. Messy Bun Hairstyles for Long Hair, a Simple Tutorial
Slug: /guides/messy-bun-hairstyles-for-long-hair.html
Keyword evidence: messy bun hairstyles for long hair, tutorial, short hair, curly hair. 198 phrases, 132 both systems.

Quick answer:
A messy bun works when the base feels secure and a few pieces stay loose on purpose. Gather hair high, twist it into a loop, pin the ends, then pull small sections out with your fingers. It takes about three minutes once your hands know the order.

Start with dry hair. A little texture helps if your hair is freshly washed and slippery. Brush it up with your fingers, not a tight brush, and tie a high ponytail.

Twist the ponytail loosely. Wrap it around the tie once or twice depending on length. Leave the ends out if you want that soft finish.

Pin at four points around the bun. Check the back with your phone camera. One loose pin at the nape usually causes the flop.

Pull two thin pieces free near your ears. Stop there. Pulling more turns messy into undone.

Short hair: use a smaller loop and extra pins at the sides. Curly hair: gather gently and let curls keep their shape inside the bun.

FAQ:

### How do I stop a messy bun falling down?
Make the ponytail firm first, then pin through the bun into the base. Pins that only catch surface hair slide out.

### Can short hair do a messy bun?
Yes, with a half-up version or a small top loop. Add pins where layers escape.

### Should hair be clean or second day?
Second day hair usually grips better. Fresh hair can work with dry shampoo at the roots.

### How loose should it look?
Loose at the edges, firm at the base. If the whole bun moves when you shake your head, pin it again.

Internal links: /topics/hair-care-tips.html, /guides/7-ways-to-style-curly-hair.html, /guides/7-hair-products-for-every-hair-type.html
No affiliate button. No verified true product match.

---

## 2. Sweat Proof Makeup Products and a Summer Routine That Helps Makeup Last
Slug: /guides/sweat-proof-makeup-products-summer-routine.html
Keyword evidence: sweat proof makeup products, hacks, for summer, routine. 154 phrases, 125 both.

Quick answer:
Sweat proof makeup is really about thin layers. Moisturise lightly, use primer only where you get shiny, press foundation on in small amounts, then set the T-zone. It may help makeup last longer in heat. Nothing stops sweat completely.

Skip heavy cream in the morning. Gel moisturiser sits better under makeup on a hot day.

Primer goes on nose, forehead and chin if those areas shine first. Whole-face primer can pill under foundation.

Use less foundation than you think. Press it in with a damp sponge. Thick layers slide sooner.

Powder the T-zone only. Leave cheeks with some life. Finish with setting spray held about 20 centimetres away.

Carry blotting paper. Press, do not rub. Rubbing moves everything.

FAQ:

### What products help makeup last in sweat?
Light moisturiser, targeted primer, thin foundation, powder on shiny areas and setting spray. Layer order matters as much as brand.

### Does setting spray really help?
It may help support wear. It will not make makeup waterproof on its own.

### Should I use powder all over?
Usually no. Powder where shine breaks through first, often nose and forehead.

### How do I fix makeup after sweating?
Blot first, let skin cool, then press a little powder or foundation only where it has moved.

Internal links: /topics/makeup-ideas.html, /guides/7-ways-to-make-your-makeup-last-all-day.html, /guides/6-easy-makeup-steps-for-beginners.html
No affiliate button. No verified true sweat proof product match.

---

## 3. Tinted Brow Styling Gel, How to Use It Without Stiff Brows
Slug: /guides/tinted-brow-styling-gel-how-to-use.html
Keyword evidence: tinted brow styling gel, how to use tinted brow gel. 61 phrases, 50 both, thin signal exact primary.

Quick answer:
Tinted brow styling gel adds colour and hold in one pass. Wipe excess off the wand, brush brows up, then across in the direction hair grows. Two light coats look softer than one heavy coat.

Start with clean, dry brows. Gel over moisturiser can turn patchy.

Wipe the wand on the tube edge. The first stroke should not leave a stripe.

Brush upward at the front. Then angle the wand and brush the tail outward.

Fill gaps only if needed. A pencil under gel works, pencil over wet gel can clump.

Check in daylight. Indoor light hides orange tones.

FAQ:

### How do I use tinted brow gel?
Wipe excess off, brush up at the front, then outward along the tail. Build in thin coats.

### What shade should I pick?
Close to your brow hair colour, slightly lighter if you are between shades.

### Why do my brows look stiff?
Too much product. Wipe the wand and use less on the second coat.

### Does tinted brow gel replace pencil?
For many people yes on normal days. Sparse tails may still need pencil.

Internal links: /guides/7-steps-to-shape-a-perfect-brow.html, /topics/makeup-ideas.html, /guides/6-easy-makeup-steps-for-beginners.html
Affiliate link button: Shop brow gel options. https://www.awin1.com/cread.php?awinmid=22999&awinaffid=3177781&ued=https%3A%2F%2Fbilliondollarbeauty.com%2F Disclosure under button.

---

## 4. Low Ponytail Hairstyles, How to Do a Sleek Low Pony
Slug: /guides/low-ponytail-hairstyles-how-to.html
Keyword evidence: low ponytail how to, short hair, with bangs, wedding only if image formal. 132 phrases, 99 both.

Quick answer:
A low ponytail sits at the nape and looks calm with summer dresses. Part hair in the middle or side, smooth it back, tie low, then wrap a small section around the tie. The finish is in the smoothing, not the tie.

Brush hair back and decide your part first. Changing it later leaves bumps.

Use a small amount of smoothing cream on flyaways. Too much makes roots look wet.

Tie at the nape, level with your ears or just below. Pull the pony gently to tighten.

Wrap a thin section around the tie and pin underneath. This small step changes the whole look.

With bangs, keep them forward and smooth only the sides back. Short hair may need two small ties joined into one pony.

FAQ:

### How low should a low ponytail sit?
At the nape, around ear level or just below. Higher becomes a mid ponytail.

### How do I stop bumps?
Smooth in sections before tying. A fine brush over the surface helps.

### Can I do a low ponytail with bangs?
Yes. Keep bangs forward and gather the rest low.

### What tie works best?
A small elastic that matches your hair colour, covered with a wrapped section.

Internal links: /guides/7-ways-to-style-a-sleek-ponytail.html, /topics/hair-care-tips.html, /guides/7-ways-to-style-curly-hair.html
No affiliate button. No verified true product match.

---

## 5. Self Care Rituals, a Cooling Daily Reset for Hot Days
Slug: /guides/self-care-rituals-cooling-daily-reset.html
Keyword evidence: self care rituals, daily self care ritual. Cooling seed not searched as-is, 34 phrases, 30 both. Cooling angle covered on page.

Quick answer:
A daily self care ritual can be small. Cold water on your face, a shaded walk, a glass of water before your phone. On hot days, cooling down first makes the rest feel possible. Pick one ritual you will actually repeat.

Start with temperature. Splash cool water, change into light clothing, open a window if air is moving.

Make a cold drink and sit for five minutes. No scrolling. Boredom is part of the reset.

Shower lukewarm, not icy. Pat skin dry and moisturise while skin is slightly damp.

Keep the ritual at the same time each day. After lunch works for many people.

If heat makes you feel unwell, stop and get medical advice. This page is routine ideas only.

FAQ:

### What is a simple daily self care ritual?
One repeatable pause: cool drink, short walk, shower, or five quiet minutes at the same time daily.

### How can I cool down at home?
Shade, airflow, cool water on face and wrists, light clothing and a lukewarm shower may help you feel cooler.

### How long should a ritual take?
Five to fifteen minutes is enough if you do it most days.

### What if I miss a day?
Start again next day. A ritual that needs perfection rarely lasts.

Internal links: /topics/skincare-routine.html, /guides/7-steps-for-a-relaxing-sunday-skincare-reset.html, /guides/7-summer-skincare-tips-for-healthy-glowing-skin.html
No affiliate button. No verified true product match.

---

## 6. Aloe Vera Gel Skincare Routine, How to Layer It
Slug: /guides/aloe-vera-gel-skincare-routine.html
Keyword evidence: aloe vera gel skincare routine, diy, moisturizer for face. 198 phrases, 134 both. May help support only.

Quick answer:
Aloe vera gel can sit in a simple skincare routine after cleansing and before moisturiser. Use a pea-sized amount, let it dry, then seal with cream. It may help support a feeling of hydration. Patch test first, especially if your skin reacts easily.

Cleanse gently and pat skin dry. Gel on dripping wet skin can pill.

Apply a thin layer. More is not better and can feel sticky.

Wait one minute. Then moisturiser. Sunscreen goes last in the morning.

Use it once a day at first. Watch for itching or redness and stop if either appears.

Check the label for fragrance and alcohol if your skin is sensitive. Ingredient lists vary a lot between brands.

FAQ:

### Where does aloe vera gel go in a routine?
After cleansing, before moisturiser. Sunscreen is the final morning step.

### Can I use aloe vera gel on my face daily?
Many people do, but patch test first and stop if irritation appears.

### Does aloe vera gel replace moisturiser?
Usually not on dry skin. Gel adds water feel, cream helps seal it in.

### What should I check on the label?
Fragrance, alcohol and where aloe sits in the ingredient list.

Internal links: /topics/skincare-routine.html, /guides/7-ingredients-for-glowing-skin.html, /guides/7-summer-skincare-tips-for-healthy-glowing-skin.html
No affiliate button. No verified true aloe product match.

---

## 7. French Twist Hairstyle Tutorial for Summer Hair
Slug: /guides/french-twist-hairstyle-tutorial.html
Keyword evidence: french twist tutorial, with bangs, short or curly hair, wedding only if image formal. 165 phrases, 142 both.

Quick answer:
A French twist gathers hair at the back and rolls it upward into a vertical fold. It looks polished with summer dresses and keeps hair off your neck. Pins do the work, so place them into the base, not just the surface.

Brush hair back and gather it low at the nape. Hold it in one hand.

Twist the length upward against your head. Keep tension even so one side does not sag.

Tuck ends into the fold. Pin along the seam where twist meets head.

Use four to six pins depending on thickness. Cross two pins at the top for grip.

Leave bangs or face pieces out if you like softness. Curly hair may need larger pins and less brushing.

FAQ:

### How do I do a French twist step by step?
Gather low, twist upward, tuck ends into the fold, then pin along the seam into the base.

### Can short hair do a French twist?
Shoulder length often works. Shorter hair may need a half twist with extra pins.

### How many pins do I need?
Four to six for most hair, more if hair is thick or slippery.

### Why does my twist unravel?
Pins are catching surface hair only. Push each pin into the base fold.

Internal links: /topics/hair-care-tips.html, /guides/7-ways-to-style-curly-hair.html, /guides/7-hair-products-for-every-hair-type.html
No affiliate button. No verified true product match.

---

## Claude build notes
Build all 7 in pipeline source, Article FAQPage BreadcrumbList schema matching visible text, sitemap and llms.txt included, internal links as listed, disclosure line on every page, affiliate button only on tinted brow page labelled Affiliate link. Verify each URL 200 live, title and picture match pin, summer default titles, wedding only if image formal. Then Quality Auditor PASS before relink batch, max 5 pin links a day, verify each Visit.

---

# 2026-12-19 Held 7 keyword evidence amendment, Quality Auditor PASS

Amendment to held 7 handover commit 74589d7. Fresh Keyword Agent evidence 19 Dec 2026, both systems per seed (v2 Pinterest/Australia plus v1.11 website as-is), rank is a suggestion-agreement proxy, not volume. Bing 0 on v1.11 runs, shown honestly. Cheap phrases excluded. Quality Auditor PASS on keyword evidence.

Fresh counts and primaries: H02 living room wall art ideas 122 phrases, 89 both. H03 rattan pendant light for dining room 98, 75 both. F02 outfit ideas for women with glasses 70, 51 both, thin signal, primary used exactly, no invented volume. F03 comfortable walking shoes dress angle 111, 96 both, secondary best comfortable walking dress shoes and comfortable walking shoes for dresses, where to buy wording only with the labelled affiliate button. J01 earring stack ideas whole ear 65, 29 both, thin signal, primary used exactly, secondary ear stack earrings, ear stack earrings set, build an earring stack, ear piercing stack ideas. B02 how to use hair texture spray 108, 83 both, secondary what is hair texture spray, best men's hair texture spray, hair texture spray for men, no growth or thickness promises. B03 keratin hair mask treatment 281, 214 both, secondary keratin hair mask how to use, best keratin hair mask at home, keratin hair mask at home, soft wording only, no repair or damage-reversal promises. Homemade phrase does not lead the B03 product guide, use treatment, how to use and at home only.

Copy changes from the entry below: B03 title is now "Keratin Hair Mask Treatment at Home for a Smooth Glossy Finish". B03 opening is now: "Quick answer: A keratin hair mask treatment at home is mostly about timing and rinsing well. Keratin hair mask how to use, in short: shampoo first, then mask, then rinse well. Squeeze out excess water after shampooing, then work the mask through damp mid-lengths and ends." Keyword lines for F02, F03, J01, B02 and B03 update to the counts and phrases above. All other copy, slugs, internal links, labelled affiliate buttons and acceptance checks below stand.

# 2026-12-19 Held 7 guide pages for Claude, Quality Auditor solution task

7 held pins H02 H03 F02 F03 J01 B02 B03 need matching guide pages before publish, pin to website to affiliate. Sitemap checked 19 Dec 2026, 338 URLs, no matching guide live for any of the 7, so no duplicates. Keyword evidence in manifest for all 7 seeds, both systems, rank is a suggestion-agreement proxy not volume, no keyword gaps. Inbox route not used: beauty guides are not accepted there and the batch is 7 pages, so Claude pipeline build is the route. Full original copy below. Build, verify 200 live, Quality Auditor PASS, then pins publish. Do not publish direct to Awin.

# Held 7 guide pages, 19 Dec 2026
For Claude pipeline build. Sitemap checked 19 Dec 2026: 338 URLs, no matching guide live for any of the 7. Keyword evidence is in the manifest for all 7 seeds, both systems, rank is a suggestion-agreement proxy, not volume. No commission percentages in copy. Affiliate button on each page labelled "Affiliate link", disclosure line under it. Pins publish only after pages return 200 live and Quality Auditor PASS.

Disclosure line for every page: This page contains an affiliate link. If you buy through it, Elegant Life may earn a commission at no extra cost to you. Check the shop page for the exact item, size, shipping area and final price before you pay.

## H02 Living Room Wall Art Ideas With Large Abstract Art Over a Curved Sofa
Slug: /guides/living-room-wall-art-ideas-large-abstract-art.html
Keywords: living room wall art ideas; wall art for living room ideas, wall art living room decor, framed wall art living room ideas, wall art living room small. 122 phrases, 89 both systems.
Affiliate button: Shop wall art (affiliate link) https://www.awin1.com/cread.php?awinmid=130331&awinaffid=3177781&ued=https%3A%2F%2Fcozyspiritstudio.com%2F
Internal links: /topics/living-room-ideas.html, /guides/7-ways-to-style-a-cream-sofa.html, /guides/8-small-living-room-ideas-that-feel-bigger.html

Quick answer: Living room wall art ideas work best when the art is wide enough for the sofa under it. Aim for a piece, or a pair, covering about two thirds of the sofa width. Hang the centre near eye level, roughly 145 to 155 cm from the floor, and leave 15 to 25 cm between the sofa back and the frame.

One large abstract piece is the calmest option over a curved sofa. The curve already gives the room movement. A single warm terracotta, deep green or soft blue-grey canvas stops the wall competing with it. Wall art for living room ideas in a gallery grid can work too, but keep the outer edges lined up so the group reads as one block.

Size first, colour second. Measure the sofa, then shop. A 210 cm sofa usually wants art around 140 cm wide in total. Too small is the common fault. It floats. For wall art living room small rooms, one tall piece can lift a narrow wall better than four small frames squeezed together.

Pull one colour from the art into a cushion or throw. Not all of them. Brass lamps and textured cushions add warmth without another pattern fighting the painting. Framed wall art living room ideas suit a thin timber or brass frame when the room already has those finishes.

FAQ:
How big should wall art be over a sofa? About two thirds of the sofa width is a safe start. A pair of frames counts as one width if you hang them 5 to 8 cm apart.
How high should I hang it? Centre of the art at 145 to 155 cm from the floor suits most rooms. Over a sofa, keep the bottom edge 15 to 25 cm above the back cushions.
Can I mix abstract art with family photos? Yes, but put photos on a side wall. One strong piece over the sofa and smaller personal frames elsewhere keeps both looking intentional.
What colours work with a cream sofa? Terracotta, olive, deep green and blue-grey all sit well with cream. Repeat one of those colours once in the room so the art belongs there.

## H03 Rattan Pendant Light for Dining Room With Warm Brass and Texture
Slug: /guides/rattan-pendant-light-for-dining-room.html
Keywords: rattan pendant light for dining room; rattan hanging light dining room, wicker pendant light dining room, rattan ceiling light dining room. 98 phrases, 75 both systems.
Affiliate button: Shop rattan pendant lights (affiliate link) https://www.awin1.com/cread.php?awinmid=46127&awinaffid=3177781&ued=https%3A%2F%2Frowabi.com%2F
Internal links: /guides/7-details-of-a-perfect-dining-table.html, /guides/7-ways-to-style-a-dining-table-daily.html, /guides/7-ways-to-light-a-living-room-like-a-designer.html
Note for Claude: dry indoor use only, check the product page and use a licensed electrician for installation wording.

Quick answer: A rattan pendant light for dining room tables should hang 75 to 90 cm above the tabletop. Size it at about half to two thirds of the table width. One oversized dome suits a round table. A long table can take two smaller pendants spaced evenly.

The woven shade does two jobs. It softens the bulb glare and it throws patterned light across the ceiling at night. Over oak or walnut, that warm texture is enough. You don't need a busy table setting under it. Linen, handmade ceramics and brass candlesticks are plenty.

A rattan hanging light dining room look needs the right bulb. Warm white, around 2700K, keeps the rattan golden. A cool white bulb turns it grey and a bit sad. Dimmable is worth it if your wiring allows, because dinner light and homework light are different things.

Check the ceiling height before you order. With a 2.4 m ceiling and a tall shade, the bottom of the pendant can end up in your sightline across the table. Sit down and test the height with a tape measure held by someone patient. Rattan is for dry indoor rooms, so keep it away from steamy bathrooms and covered outdoor areas unless the product page says otherwise.

FAQ:
How high should a pendant hang over a dining table? Bottom of the shade 75 to 90 cm above the tabletop is the usual range. Lower feels intimate, higher suits tall centrepieces.
What size rattan pendant suits a 180 cm table? One shade around 60 to 90 cm wide, or two shades near 40 cm each. Keep the total width under the table length so heads don't clip the edges.
Can rattan pendants go outdoors? Only if the product page rates that model for it. Most woven rattan shades are dry indoor use only.
Which bulb colour looks best? Warm white near 2700K. It keeps timber and rattan tones warm in the evening.

## F02 Outfit Ideas for Women With Glasses: Cat-Eye, Round and Bold Frames
Slug: /guides/outfit-ideas-for-women-with-glasses.html
Keywords: outfit ideas for women with glasses; best glasses for women, outfit ideas with glasses womens fashion, can women wear men's glasses. 70 phrases, 51 both systems. Mismatched secondary phrases excluded.
Affiliate button: Shop glasses frames (affiliate link) https://www.awin1.com/cread.php?awinmid=97009&awinaffid=3177781&ued=https%3A%2F%2Ffytoo.com%2F
Internal links: /guides/7-blazer-rules-for-a-polished-look.html, /guides/7-ways-to-wear-a-blazer-casually.html, /guides/5-styling-mistakes-that-age-your-outfit.html

Quick answer: Outfit ideas for women with glasses start with the frame, not the clothes. A tortoiseshell cat-eye sharpens a black blazer and jeans. Round gold frames soften a camel knit and satin skirt. Bold black rectangles hold their own with an emerald blouse. Pick the frame mood first, then dress to it.

Match frame weight to outfit weight. A heavy black frame with a floaty chiffon dress can look like two outfits arguing. The same frame with a structured blazer looks deliberate. Fine metal frames go the other way. They sit happily with knits, silk and soft tailoring.

Earrings need a decision too. With statement frames, small studs or short hoops keep the face from getting crowded. Long earrings plus bold glasses plus a necklace is a lot happening in 20 cm of space. Choose one hero.

Can women wear men's glasses? Yes, if the fit works. Check the bridge width and temple length on the product page, because a frame that slides down your nose all day will annoy you no matter how good it looks. The best glasses for women are the ones that fit your face width and stay put when you look down.

FAQ:
Which frame shape suits a round face? Cat-eye and rectangular frames add angles. Round frames on a round face can still work if they are oversized.
Should glasses match my outfit colour? They can echo one colour, like tortoiseshell with camel. Matching everything looks costume-like. One echo is enough.
What earrings work with bold frames? Studs and small hoops. Save long earrings for days you wear finer frames.
How do I stop glasses sliding? Fit matters more than style here. Check bridge and temple measurements, and have the arms adjusted if they feel loose.

## F03 Comfortable Walking Shoes for Dresses and Everyday Outfits
Slug: /guides/comfortable-walking-shoes-for-dresses.html
Keywords: comfortable walking shoes for dresses; what are comfortable walking shoes, comfortable walking shoes fashion, best comfortable walking dress shoes. 111 phrases, 96 both systems.
Affiliate button: Shop walking shoes (affiliate link) https://www.awin1.com/cread.php?awinmid=37118&awinaffid=3177781&ued=https%3A%2F%2Fwalkhero.com%2F
Code line: Code WH-INSIDER15 for 15% off. Check the shop page, codes can change.
Internal links: /guides/7-shoe-pairs-every-woman-needs.html, /guides/7-ways-to-style-a-linen-dress.html, /guides/7-airport-outfits-that-look-effortless.html

Quick answer: Comfortable walking shoes for dresses need cushioning you can feel, a sole that grips, and a shape that doesn't fight the dress. White cushioned sneakers keep a cobalt wrap dress fresh for a city walk. Beige pairs sit quietly under white linen trousers. Grey grounds a burgundy knit dress on a park path.

What are comfortable walking shoes, in practice? Look for a padded collar that doesn't rub the ankle, room in the toe box, and a heel counter that holds the foot steady. Arch support matters if you are on your feet for hours, and the product page should say what kind it offers. Sizing runs differently between brands, so read the size chart instead of guessing your usual number.

Colour decides whether the outfit reads styled or accidental. White sneakers with a coloured dress look intentional. Beige or tan blends with bare legs and lengthens the line under midi dresses. Black works with darker dresses but can look heavy under pale summer linen.

Comfortable walking shoes fashion has one trap. A very chunky sole under a floaty dress pulls the eye down. A slimmer cushioned sole keeps the dress as the main event and still lets you cover ground. Try the pair on late in the day, when feet are at their largest, and walk on a hard floor before you commit.

FAQ:
Can I wear sneakers with a midi dress? Yes. White or beige cushioned sneakers with a midi dress is an easy everyday pairing. Keep the hem above the ankle so the shoe shows.
What should I check for arch support? The product page should name the insole or arch feature. If it says nothing, assume basic cushioning only.
How do I avoid blisters on a long walk? Fit first, then socks that cover the heel. Break new shoes in on short walks before a full day out.
Which colour goes with most dresses? White for colour dresses, beige for neutrals and bare legs. Those two cover most wardrobes.

## J01 Earring Stack Ideas Whole Ear With Gold and Silver Hoops
Slug: /guides/earring-stack-ideas-whole-ear.html
Keywords: earring stack ideas whole ear; ear stack earrings, build an earring stack, earrings for upper ear. 66 phrases, 30 both systems.
Affiliate button: Shop earrings for stacking (affiliate link) https://www.awin1.com/cread.php?awinmid=91941&awinaffid=3177781&ued=https%3A%2F%2Fouferbodyjewelry.com%2F
Internal links: /guides/gold-vs-silver-jewellery-which-one-wins.html, /topics/jewellery-ideas.html
Note for Claude: no hypoallergenic or healing claims. Material names only as the product page states them.

Quick answer: Earring stack ideas whole ear looks start small. Put your biggest hoop in the first lobe piercing, a tiny stud or smaller hoop in the second, then add a cuff or upper ear piece if you have the piercing for it. Leave a gap somewhere. A stack with breathing room looks styled, not crowded.

Build an earring stack upward in size order. Large at the bottom, smaller as you climb. Pearl and star studs work well in upper spots because they catch light without adding weight. Ear stack earrings sets can help if you don't want to match sizes yourself, but check each piece diameter on the product page before you order.

Mixed metal is fine. A gold hoop with a silver stud changes the mood against a dark top, and nobody is checking your ears for rule breaking. Keep one metal dominant if you want it calm. Split it evenly if you want it noticed.

Hair decides whether anyone sees the stack. Tuck hair behind the ear on the stacked side, or wear it up. Earrings for upper ear pieces also need honest material checks. Read what the product page says about metal type, and if your ears react to some metals, choose accordingly and ask a professional piercer when unsure.

FAQ:
How many earrings make a stack? Two is a start, four or five is a full whole ear look. It depends on the piercings you already have.
Can I mix gold and silver earrings? Yes. Keep one metal in the majority for a calmer look, or split evenly for contrast.
What if I only have one piercing per ear? Use a cuff on the upper ear. It gives the stacked line with no new piercing.
Which earring goes in the first hole? Usually the largest hoop or drop. Smaller pieces climb upward from there.

## B02 How to Use Hair Texture Spray for Mens Hair Styling
Slug: /guides/how-to-use-hair-texture-spray-for-men.html
Keywords: how to use hair texture spray; texture spray for men, how to texture your hair men. 96 phrases, 67 both systems. Cheap phrases excluded.
Affiliate button: Shop men's hair styling (affiliate link) https://www.awin1.com/cread.php?awinmid=117109&awinaffid=3177781&ued=https%3A%2F%2Fsimpletics.com%2F
Internal links: /topics/hair-care-tips.html, /guides/7-hair-products-for-every-hair-type.html
Note for Claude: cosmetic styling only, no growth or scalp health claims.

Quick answer: How to use hair texture spray comes down to distance and a light hand. Mist it through dry hair from about 20 to 30 cm away, then work it in with your fingers to lift the fringe and separate the top. Two or three short bursts is enough for most short styles. More than that goes crunchy.

Dry hair is the key detail. Spray on damp hair mostly disappears as it dries. On dry hair, a texture spray for men adds grip so the fringe stays where you pushed it, without the wet shine of gel. Short crop, wavy fringe and a tousled quiff all take the same method, just with different finger direction.

How to texture your hair men actually keep doing: spray, wait ten seconds, then shape. Working it in while it is still wet flattens the lift you wanted. Push the fringe up and slightly back, pinch small sections at the front, and leave the sides alone if they are faded.

Fine hair needs less product than thick hair. Start with one burst, check the mirror, add another only if the top still falls flat. If you overdo it, a damp hand run through the top softens the finish. Washing it out at night keeps the pillow and the next morning easier.

FAQ:
Do I use texture spray on wet or dry hair? Dry hair, for lift and separation. Damp hair gives a softer, weaker hold.
How much should I spray? Two or three short bursts from 20 to 30 cm away suits most short styles. Fine hair may need one.
Will it make my hair look wet? It should look matte and dry when used lightly. A wet look usually means too much product, too close.
Can I use it every day? Cosmetic styling products are made for regular use, but wash your hair as your routine needs and follow the label directions.

## B03 Keratin Hair Mask at Home for a Smooth Glossy Finish
Slug: /guides/keratin-hair-mask-at-home.html
Keywords: how to use keratin hair mask at home; keratin hair treatment at home, keratin hair mask at home. 161 phrases, 138 both systems. Cheap phrases excluded. The ranked "best" phrase is not used as a claim.
Affiliate button: Shop keratin hair mask (affiliate link) https://www.awin1.com/cread.php?awinmid=129553&awinaffid=3177781&ued=https%3A%2F%2Fjumybee.com%2F
Code line: Code GOAWIN15 for 15% off. US shipping, check the shop page before ordering.
Internal links: /topics/hair-care-tips.html, /guides/7-hair-washing-mistakes-that-damage-your-hair.html, /guides/7-ways-to-style-curly-hair.html
Note for Claude: no repair or growth promises. May help support a smoother feel and shine in appearance only.

Quick answer: How to use keratin hair mask at home is mostly about timing and rinsing well. Shampoo first, squeeze out excess water, then work the mask through damp mid-lengths and ends. Leave it for the minutes printed on the jar. Rinse until the water runs clear and the hair feels clean, not coated.

Keep the mask off the scalp unless the label says otherwise. Mid-lengths and ends are where dryness shows and where the product earns its place. A wide tooth comb through the lengths while the mask sits helps spread it evenly. Gently. Wet hair stretches and snaps more easily than dry hair.

A keratin hair treatment at home may help support a smoother feel and a glossier look after styling. That is a cosmetic finish, not a repair promise. Heat styling after a mask still needs a heat protectant if you use one, and the mask doesn't replace a trim for split ends.

How often depends on your hair and the label. Once a week is a common starting rhythm for dry or coarse hair. Fine hair may prefer every second week, because rich masks can weigh it down. If hair feels limp after, use less next time and rinse longer.

FAQ:
How long do I leave a keratin mask on? Follow the minutes on the jar. Longer is not automatically better and can leave hair feeling coated.
Do I shampoo before or after? Shampoo before, mask after, then rinse. Conditioner after is usually unnecessary unless the label directs it.
Can fine hair use a keratin mask? Yes, in a smaller amount on the ends only, and less often. Rinse thoroughly so it doesn't sit heavy.
Does a mask fix split ends? No. It may help hair look and feel smoother for a while. Split ends need a trim.

## Acceptance for Claude
Build all 7 in pipeline source, Article and FAQPage and BreadcrumbList schema matching visible text, sitemap and llms.txt included, internal links as listed, affiliate buttons labelled with disclosure line, codes WH-INSIDER15 and GOAWIN15 shown with check-the-shop wording, US shipping note on B03. Verify each URL returns 200 live with title matching pin title. Then Quality Auditor PASS before the 7 pins publish. Do not publish pins direct to Awin.


---

# 2026-12-19 GA4 and Microsoft Clarity approved free only, needs_owner for Claude

Owner decision 19 Dec 2026: GA4 and Microsoft Clarity both approved, free only, zero dollar spend. No paid tier, no trial that converts to paid, no terms accepted by Muse.

Checked 19 Dec: live samples homepage, /privacy.html, /topics/bathroom-ideas.html, one guide and /calculators/ all 200. No gtag, googletagmanager, GTM container ID, GA4 measurement ID or clarity.ms script found on those 5 samples. Repo code search returned 0 for each term with incomplete_results true. No existing ID found to reuse, do not duplicate.

Privacy fault: /privacy.html says Google Analytics and Google Tag Manager are used and Google scripts load after decline, but no Google script was found on samples. Fix in same batch. Install GA4 with wording below or remove that claim until live.

BLOCKER, user action only: Muse must not create accounts, log in or accept terms. User creates GA4 property Elegant Life at analytics.google.com, timezone Australia/Sydney, currency AUD, Web stream https://elegantlifeguides.com, and sends the G- Measurement ID. User creates Clarity project Elegant Life at clarity.microsoft.com for elegantlifeguides.com and sends the Project ID. If either already exists, send existing ID, do not create a second. Public IDs only, never passwords.

Claude batch: add GA4 and Clarity to the same pipeline batch as remaining 14 topic hub FAQs, trust pages and QA-002 pages. One shared analytics include in base template, every page type once, no duplicates. GA4 gtag only, no Tag Manager container unless user approves. Clarity default masking stays on. Never send calculator inputs, emails or form text to either tool. Load both scripts only after visitor taps Accept. Decline means neither script loads and no cookies from them. Cookie settings must allow changing choice. Google Signals and advertising personalisation stay off without new user decision.

Exact privacy wording, replace Visit statistics paragraph and update date:
"Visit statistics and heat maps. We use Google Analytics 4 to see which guides are read, which pages people arrive from, and roughly where visits come from. It records pages viewed, links clicked, device and browser type, and approximate location from your IP address. We use Microsoft Clarity to see heat maps and session recordings, such as clicks, scrolling and mouse movement, so we can fix confusing pages. Clarity masks text by default. Both tools set cookies, and both load only if you tap Accept on the cookie notice. If you decline, neither script loads. You can change your choice any time in cookie settings, block cookies in your browser, or use Google's Analytics opt-out add-on. Calculator numbers you type are worked out in your browser and are not sent to Google Analytics or Microsoft Clarity."
Links beside it: https://tools.google.com/dlpage/gaoptout and https://privacy.microsoft.com/privacystatement plus existing cookie settings. Do not claim data is never sold unless owner confirms account settings support it.

Acceptance: homepage, guide, hub and calculator each show GA4 once and Clarity once after Accept, neither before Accept. Privacy 200 names both tools, cookies and opt-out, no Tag Manager claim unless installed. GA4 Realtime or DebugView shows test visit. Clarity dashboard receiving data or dated processing note. No calculator input or email in events or recordings checked. Score only when proved live.

Full handover: workspace/goals/elegant-life-guides-site-geo-fixes/files/seo-geo-aeo-agent/ga4-clarity-handover-2026-12-19.md

---

# 2026-12-19 QA-002 keyword evidence amendment, Quality Auditor PASS, needs_owner for Claude

Amendment to QA-002 handover commit d4c6fce. Quality Auditor PASS received for Keyword Agent evidence. Build authorised with the exact titles and secondary phrases below. This entry supersedes the provisional keyword note in the d4c6fce entry. All other QA-002 and QA-001 instructions in that entry still stand.

Evidence: both systems run, website v1.11 as-is plus Pinterest/Australia v2.0.1. Rank is a demand proxy from suggestion agreement, not search volume. Evidence files: workspace/your_files/pin-keywords-shimmer-eyeshadow-looks.json and workspace/your_files/pin-keywords-glossy-lip-look.json. Updated full copy: workspace/goals/elegant-life-guides-site-geo-fixes/files/seo-geo-aeo-agent/qa002-top2-pin-pages-2026-12-19.md

Page 1, pin 961307482984537116: 128 phrases, 90 in both systems. Title: Shimmer Eyeshadow Looks Step by Step for Golden Summer Evenings. Opening sentences must carry: how to wear shimmer eyeshadow, shimmer eyeshadow tutorial. Updated opening: "If you are learning how to wear shimmer eyeshadow, start with the lid and keep the rest of the eye quiet. This shimmer eyeshadow tutorial is built for a golden summer evening look, step by step." Brand phrases excluded. Cheap phrases excluded, including removing the cheap mascara internal link from the copy.

Page 2, pin 961307482984539215: 126 phrases, 95 in both systems. Title: Glossy Lip Looks for Fresh Summer Shine. Opening sentences must carry: how to get glossy lips, how to make your lips glossy. Updated opening: "How to get glossy lips starts before the gloss goes on, with smooth lips and a clean edge. That prep is how to make your lips glossy without the shine sliding around by lunch." Pink glossy wording only if the pin image is actually pink. Cheap phrases excluded.

Claude: build both pages in pipeline source with these titles and openings, rebuild, verify live 200, picture and title match each pin. Pages live check later by Quality Auditor. QA-002 closes only after live pages and pin Visit relinks verified, max 5 pin link changes a day total, stop on any warning.

---

# 2026-12-19 QA-002 top 2 pin pages plus QA-001 chase, needs_owner for Claude

Quality Auditor solution order 19 Dec 2026. Muse did not publish anything live. Claude owns new beauty pages and templates. Change source in pipeline, rebuild, verify live. Do not edit built HTML by hand. Pull latest main before start and before push. Never force push.

## QA-001 chase, blocking disclosure-clean status
Checked 19 Dec 2026: origin/main head 9757b0d, no Claude build commit after the trust pages handover. Live /editorial-policy.html 404, /how-we-choose-products.html 404, homepage 200 with no footer link to either. Build both pages from the sanitised copy in the entry below, footer links every page, sitemap, llms.txt, guide disclosure links to how-we-choose-products. QA-001 closes only when both return 200 live with footer links.

## QA-002 briefs
Inbox route closed: muse/inbox-instructions.md says beauty and health guides are not accepted and inbox is for existing home or fashion slugs. No inbox files added. Full original copy saved by SEO Agent at workspace/goals/elegant-life-guides-site-geo-fixes/files/seo-geo-aeo-agent/qa002-top2-pin-pages-2026-12-19.md and reproduced in full below so this handover is self-contained.
Keyword lead phrases are provisional from the fix pack until Keyword Agent both-system evidence (website v1.11 as-is plus Pinterest/Australia v2.0.1) arrives. Confirm or swap before publish. No volume claimed.
Affiliate: no joined beauty product verified as a true eyeshadow or lip gloss match on 19 Dec. Billion Dollar Beauty is brow-first and does not match. Add a button only on verified true match, labelled affiliate link, disclosure before first affiliate link. No match means no shop button.
Page 1: pin 961307482984537116, Shimmer Eyeshadow Looks for Golden Summer Evenings, suggested /guides/shimmer-eyeshadow-looks-for-golden-summer-evenings.html
Page 2: pin 961307482984539215, Glossy Lip Looks for Fresh Summer Shine, suggested /guides/glossy-lip-looks-for-fresh-summer-shine.html
Acceptance: both 200 live, picture and title match pin, quick answer before any shop button, FAQ schema matches visible text, internal links present, sitemap and llms.txt updated. Then Pin Agent relinks max 5 pins a day total, verifies Visit, stops on warning. QA-002 not closed on this handover.

## Full copy
# QA-002 top 2 pin pages, full copy for Claude build
Date: 19 Dec 2026 AEDT. Site: elegantlifeguides.com only.
Status: copy ready, pages not live, pins not relinked. Close only when both pages return 200 live, picture and title match the pin, and each pin Visit lands on its page, verified live. Relink max 5 pins a day total, stop on any spam block or warning.

Keyword note: lead phrases below are provisional from the Quality Auditor fix pack. Keyword Agent both-system evidence (website v1.11 as-is plus Pinterest/Australia v2.0.1) has not arrived for these two pages yet. Confirm or swap the lead phrase with that evidence before publish. No search volume is claimed here.

Inbox route check 19 Dec: muse/inbox-instructions.md on origin/main says beauty and health guides are not accepted, and inbox files are only for existing home or fashion guide slugs. These are new beauty pages, so inbox files would be rejected or ignored. Route is muse/report.md handover, Claude builds in pipeline source. No inbox files added.

Affiliate note: no joined beauty programme product was verified as a true match for shimmer eyeshadow or lip gloss on 19 Dec. Billion Dollar Beauty is brow-first (brow pencil, brow gels, kits), so it does not match either page. Add an affiliate button only if Claude verifies a truly matching eyeshadow or lip gloss product in a joined programme catalogue, label it "affiliate link", keep disclosure before the first affiliate link, rel sponsored nofollow noopener. If no true match, publish with no shop button rather than forcing one.

Disclosure line for both pages, place above any shop button and in footer area of the guide body:
"Some links on this page may be affiliate links. If you buy through one, Elegant Life may earn a commission at no extra cost to you. See how we choose products." Link the last phrase to /how-we-choose-products.html once QA-001 pages are live. Until then keep the plain text without a dead link.

---

## Page 1
Pin: 961307482984537116, Shimmer Eyeshadow Looks for Golden Summer Evenings, 2,991 impressions in 30 days at last check, Visit currently goes to the Elegant Beauty board.
Suggested URL: /guides/shimmer-eyeshadow-looks-for-golden-summer-evenings.html (or /looks/961307482984537116.html if Claude prefers the looks pattern, but title and picture must match the pin either way)
Title: Shimmer Eyeshadow Looks for Golden Summer Evenings
Meta description: Shimmer eyeshadow looks for warm evenings, with a soft gold wash, a bronze crease and a champagne centre, plus fallout tips and shade help by skin tone.
Provisional keyword lead: shimmer eyeshadow looks. Secondary: golden eyeshadow look, summer evening makeup, shimmer eyeshadow for brown eyes.

### Quick answer
For a golden summer evening look, keep the shimmer on the lid and the rest of the eye quiet. Press a warm gold shade over the mobile lid with a fingertip, blend a matte tan or bronze through the crease, then add mascara. That order matters. Shimmer first, crease second, liner last if you want it. Most fallout comes from sweeping a dry brush back and forth, so pressing the colour on in two thin layers usually looks cleaner than one heavy sweep.

### Look 1: soft gold wash
This is the easiest version and the one I would pick for dinner outside. One warm gold shade across the whole lid, blended up to just above the crease, nothing dark in the outer corner. Curl lashes, two coats of mascara, and stop there. The shimmer does the work, so heavy liner only fights it. If your gold leans yellow and looks harsh, try a softer champagne gold instead. Small change, big difference on fair skin.

### Look 2: bronze crease
Same gold lid, but with depth. Blend a matte bronze or warm brown into the crease and outer third before you press the shimmer on, then keep the shimmer on the inner two thirds of the lid. The contrast is what makes the gold read as evening rather than daytime. A thin line of brown liner along the top lashes suits this better than black, which can look hard against warm metal shades.

### Look 3: champagne centre
Put a matte or satin shade over the whole lid first, something close to your skin tone but warmer. Then press a pale champagne shimmer only onto the centre of the lid, right above the iris. When you blink, that centre catches light. It may help support a brighter look in photos without covering the whole eye in sparkle. This one suits hooded eyes too, because the shine sits where the lid is most visible.

### Step order that keeps it tidy
1. Eyeshadow primer or a thin layer of concealer set with powder. Shimmer grips better on a slightly tacky base, and creasing slows down.
2. Crease colour first if your look has one. Blend the edges while there is nothing shiny to disturb.
3. Shimmer pressed on with a fingertip or a flat brush. Press, lift, press again. Two thin layers.
4. Lower lash line: a little of the crease shade smudged close to the lashes. Skip shimmer down there, it can read as tiredness by midnight.
5. Liner if you want it, then mascara. Mascara last, always, or fallout lands on wet lashes.

### Fallout control
Do your eyes before foundation on nights when the shimmer is chunky. Fallout on bare skin wipes off in seconds. Fallout on finished foundation means starting the cheek again, and nobody has patience for that at 7 pm. A tissue held under the eye while you press colour on catches most of it. Glitter shades fall more than fine shimmer, so save the chunky ones for when you have time to clean up.

### Shade choice by skin tone
Fair skin usually suits champagne, pale gold and rose gold. True yellow gold can look brassy, so test it on the lid, not the hand. Medium and olive skin carries warm gold and bronze easily, and copper looks rich rather than orange. Deep skin looks stunning in rich gold, copper and bronze with a metallic finish, while very pale champagne can turn ashy, so go warmer and deeper than you think. Brown eyes pick up gold and bronze beautifully. Blue eyes often suit champagne and rose gold more than yellow gold.

### Common questions
How do I stop shimmer eyeshadow creasing?
Use primer, keep layers thin, and set the crease area with a matte shade before adding shimmer to the lid. Thick layers crease faster, especially in summer heat.

Can I wear shimmer eyeshadow in the daytime?
Yes, with the soft gold wash and no liner. Keep the shade close to your skin tone and blend the edge well. It reads as light on the lid rather than evening makeup.

What brush is best for shimmer eyeshadow?
A flat synthetic brush or your fingertip. Both press pigment on instead of sweeping it around. A fluffy blending brush is for the crease shade, not the shimmer.

Does shimmer eyeshadow suit mature eyelids?
Fine shimmer usually works better than chunky glitter, which can settle into lines. Keep shine on the centre of the lid and matte shades in the crease. That placement may help support a smoother look.

### Internal links (verified live in sitemap 19 Dec 2026)
- https://elegantlifeguides.com/guides/7-ways-to-make-your-eyes-look-bigger.html - anchor: ways to make your eyes look bigger
- https://elegantlifeguides.com/guides/6-easy-makeup-steps-for-beginners.html - anchor: easy makeup steps for beginners
- https://elegantlifeguides.com/guides/7-ways-to-make-your-makeup-last-all-day.html - anchor: make your makeup last all day
- https://elegantlifeguides.com/guides/cheap-vs-expensive-mascara-which-one-wins.html - anchor: cheap vs expensive mascara

Schema: Article plus FAQPage matching visible questions word for word, BreadcrumbList Home, Beauty guides, page title. Visible updated date with real rebuild date. Founder line: Muhammad Aamir Rao is the founder of Elegant Life, a Sydney home, fashion and beauty guides publication. Image: use the pin image or a matching golden shimmer eye image, alt text describing the look, no brand logos, no real likeness claim.

---

## Page 2
Pin: 961307482984539215, Glossy Lip Looks for Fresh Summer Shine, Visit currently goes to the Elegant Beauty board.
Suggested URL: /guides/glossy-lip-looks-for-fresh-summer-shine.html (or /looks/961307482984539215.html, same title and picture match rule)
Title: Glossy Lip Looks for Fresh Summer Shine
Meta description: Glossy lip looks for summer, with clear shine, tinted gloss and gloss over lipstick, plus prep, liner pairing and reapply tips that keep shine tidy.
Provisional keyword lead: glossy lip look. Secondary: glossy lips makeup, summer lip gloss shades, how to make lip gloss last.

### Quick answer
A glossy lip look works when the lips underneath are smooth and the edge is clean. Exfoliate gently, add a thin layer of lip balm, blot most of it off, then apply gloss from the centre outward. That blot step is the one people skip, and it is why gloss slides around by lunch. Keep the rest of the makeup light. Shine on the lips plus shimmer everywhere else can tip into too much, fast.

### Finish 1: clear shine
Clear gloss over bare lips, or over a lip liner close to your natural lip colour. This is the fresh summer version. It suits pool days, market mornings and any outfit with colour already in it. The catch is texture. Clear gloss shows every dry flake, so prep matters more here than with any tinted shade. Two minutes of prep saves the whole look.

### Finish 2: tinted gloss
A sheer tint in peach, rose or warm nude gives colour and shine in one step. Sheer is the key word. If the gloss is opaque, it behaves like liquid lipstick and needs a precise edge. Sheer tint forgives a wobbly application and fades evenly, which is what you want in heat. Reapply after eating without a mirror check, mostly.

### Finish 3: gloss over lipstick
Apply lipstick, blot it once with tissue, then press a small amount of clear or matching gloss only onto the centre of the lips. Centre only. Gloss over the whole lipstick layer melts the colour and it travels into fine lines. The centre placement gives shine where light naturally hits and keeps the edge where you drew it. This is the evening version, and it photographs well.

### Prep steps
1. Gentle exfoliation with a soft damp cloth or a sugar scrub, 20 to 30 seconds, no scrubbing hard.
2. Lip balm, thin layer, wait a minute.
3. Blot with tissue until the lips feel comfortable but not slippery.
4. Liner if your finish needs an edge, drawn just on the natural lip line.
5. Gloss from the centre outward, less than you think. You can add. Taking gloss off cleanly is harder.

### Liner pairing
Match liner to your lip colour for clear gloss, and to the gloss tint for tinted gloss. A liner one shade deeper than the gloss gives shape without a visible outline, as long as you blend the inner edge with a fingertip. Avoid dark liner with pale gloss unless that contrast is the look you chose on purpose. In summer light it can read harsh.

### Reapply tips
Gloss lasts 1 to 3 hours on most people, less with food and drink. That is normal, not a product failure. Blot old gloss off before adding new, or layers build up sticky at the corners. Keep hair tied back on windy days if you can. Gloss plus loose hair plus a sea breeze is a combination nobody enjoys. A gloss with a doe foot applicator reapplies cleaner than a squeeze tube when you are out.

### Shade choice by skin tone
Fair skin suits pale peach, soft rose and clear gloss with a hint of pink. Medium and olive skin carries warm nude, coral tint and rosewood well. Deep skin looks rich in warm brown tint, berry sheer and clear gloss over a deeper liner, while very pale milky gloss can look grey, so go warmer. If a shade looks fine in the tube but washes you out, the undertone is usually too cool. Try the warmer version of the same colour family.

### Common questions
How do I make lip gloss last longer?
Prep, blot balm off, use liner as a base over the whole lip, then add gloss in a thin layer. Thick gloss slides off faster. Expect reapplying every couple of hours.

Can I wear lip gloss over matte lipstick?
Yes. Blot the lipstick first, then press gloss onto the centre of the lips only. Gloss over the full layer can melt the colour and blur the edge.

What gloss shade suits summer makeup?
Sheer peach, rose and warm nude tints suit most summer looks. Clear gloss works when the rest of the makeup already has colour. Warmer shades usually read fresher in bright light.

How do I stop gloss sticking to my hair?
Use a thinner layer, blot once after applying, and choose a less tacky formula for windy days. Tying hair back helps more than any product change.

### Internal links (verified live in sitemap 19 Dec 2026)
- https://elegantlifeguides.com/guides/7-ways-to-make-your-lipstick-last-all-day.html - anchor: make your lipstick last all day
- https://elegantlifeguides.com/guides/7-lipstick-shades-for-every-skin-tone.html - anchor: lipstick shades for every skin tone
- https://elegantlifeguides.com/guides/6-red-lipstick-shades-for-every-skin-tone.html - anchor: red lipstick shades for every skin tone
- https://elegantlifeguides.com/guides/6-easy-makeup-steps-for-beginners.html - anchor: easy makeup steps for beginners

Schema: Article plus FAQPage matching visible questions word for word, BreadcrumbList Home, Beauty guides, page title. Visible updated date with real rebuild date. Founder line as Page 1. Image: use the pin image or a matching glossy lip image, alt text describing the finish, no brand logos, no real likeness claim.

---

## QA-001 chase, same handover
Checked 19 Dec 2026 AEDT: origin/main head is 9757b0d (muse trust pages handover). No Claude build commit after it. Live: /editorial-policy.html 404, /how-we-choose-products.html 404, homepage 200 with no footer link to either page. QA-001 stays OPEN and blocking disclosure-clean status. Claude: build both pages from the sanitised copy already in muse/report.md entry 19 Dec, footer links on every page, sitemap, llms.txt, guide disclosure link to how-we-choose-products, rebuild, verify 200 live. Auditor closes only when both return 200 with footer links present.

## Acceptance for Claude, QA-002
- Both pages live 200, title and picture match pins 961307482984537116 and 961307482984539215.
- Quick answer before any shop button, disclosure before first affiliate link, affiliate button only on verified true product match, labelled affiliate link.
- FAQ schema matches visible text, internal links above present, sitemap and llms.txt updated, canonical self-referencing, one H1 each.
- Keyword lead confirmed against Keyword Agent both-system evidence before publish, or provisional phrase kept and flagged in report back.
- After live, Pin Agent relinks both pins within max 5 a day total, verifies Visit lands on the matching page, stops on any warning. Quality Auditor verifies and closes QA-002 only then.


---

# 2026-12-19 trust pages, needs_owner for Claude

Owner approved sending these trust drafts to Claude handover on 19 Dec 2026. Sequence note from earlier entry: topic hub FAQs first, trust pages after. Muse did not publish anything live. Claude owns new pages and templates. Change source in pipeline, rebuild, verify live. Do not edit built HTML by hand. Pull latest main before start and before push. Never force push.

Live status checked 19 Dec 2026 before handover:
- https://elegantlifeguides.com/editorial-policy.html returned 404.
- https://elegantlifeguides.com/how-we-choose-products.html returned 404.
- https://elegantlifeguides.com/about.html returned 200, title About Elegant Life, with Organization, Person, AboutPage and FAQPage schema, founder section present. Sitemap and llms.txt list about.html. Homepage footer links about, contact, privacy, terms and cookies. No footer link yet to editorial policy or how we choose products.

needs_owner: Claude build or update the 3 pages below with the exact sanitised copy. No commission percentages anywhere. No brand names in the skipped programme examples. No testing claims. Founder, never expert.

## Page 1, new: /editorial-policy.html
Title suggestion: Editorial Policy | Elegant Life
H1: Editorial policy
Schema: WebPage plus BreadcrumbList (Home, Editorial policy), publisher Organization Elegant Life, author Person Muhammad Aamir Rao. Visible updated date, real rebuild date.
Copy:
Elegant Life started on Pinterest in November 2026. I post home, outfit, beauty and food ideas there, and the longer guides live here.

I write and edit the guides myself. Some images are made with AI tools to show a look or a room idea. They are illustrations. If an image shows a product style, check the shop page for the exact item, size and colour before you buy.

I check facts I can check: measurements, fabric names, care labels, delivery areas and offer dates. When an offer ends, I remove the code or wording. I don't promise a health or beauty result. Where a product may help, I say may help support, and I leave medical questions to your doctor.

Guides get updated when a link breaks, a price condition changes, or readers keep asking the same question. The date on the page shows the last update. If you spot a mistake, email me through the contact page and I will fix it or take the claim out.

## Page 2, new: /how-we-choose-products.html
Title suggestion: How We Choose Products | Elegant Life
H1: How we choose products
Schema: WebPage plus BreadcrumbList (Home, How we choose products), publisher Organization Elegant Life, author Person Muhammad Aamir Rao. Visible updated date, real rebuild date.
Copy:
Most products on Elegant Life come from shops I have joined as an affiliate. That means I may earn a commission if you buy through a link, at no extra cost to you. Affiliate links are labelled on the guide.

Commission alone doesn't pick the product. I look at whether it fits the guide, whether the shop ships to the reader, and whether the product page gives clear size, material and return details. A high commission on a poor fit still gets skipped. We skipped a low commission hair programme in December because the rate did not justify the work. The same week we skipped a pest programme because it only sold in the USA and required supplied images with exact wording.

I don't run a testing lab. I won't say I tested something when I didn't. Where I haven't used a product, the guide says what to check before buying: measurements, materials, care, and the return window.

Prices and codes change. Check the shop page before you pay, because that page controls the final price.

## Page 3, update existing: /about.html
Keep the existing About page, its FAQ section and its Organization, Person, AboutPage and FAQPage schema. Add or merge this founder section near the top, under a heading such as About the founder. Do not create a second about page. Keep breadcrumb Home, About. Visible updated date, real rebuild date.
Copy:
I'm Muhammad Aamir Rao. I live in Sydney and I founded Elegant Life in November 2026.

My day job is safety work. My degrees are in chemical and environmental engineering. Elegant Life is different work: calm rooms, outfits you can copy, and beauty and food ideas that fit a normal week.

By 19 December 2026 the Pinterest account had 994 pins. The site had 150 longer guides. I still run it as a small publication, so some pages are short and some topics are missing. I'd rather publish a useful page and improve it than wait for a perfect one.

Email me through the contact page if a guide helped, or if one got something wrong.

## Links and discovery
- Footer on every page: add Editorial policy and How we choose products beside About, Contact, Privacy, Terms and Cookies.
- About page: link to editorial policy and how we choose products in the founder section or directly below it.
- Guides: in the shop disclosure line, link the words how we choose products to /how-we-choose-products.html. Disclosure must stay before the first affiliate link.
- Editorial policy page: link to about, contact and how we choose products. How we choose products page: link to editorial policy and about.
- Sitemap: include all 3 URLs. llms.txt: add Editorial policy and How we choose products beside the existing About line, with one plain sentence each on what the page covers.
- Canonical tags self-referencing on all 3. One H1 each. Meta descriptions unique, no commission percentages, no testing claim, no expert wording.

## Acceptance for Claude
- All 3 URLs live with status 200: /editorial-policy.html, /how-we-choose-products.html, /about.html.
- All 3 in sitemap.xml, editorial policy and how we choose products added to llms.txt.
- Footer links to all 3 trust pages on homepage and a sample guide.
- Schema valid, invalid JSON-LD 0 on the 3 pages, visible text matches schema fields.
- No commission percentages, no private emails, no earnings figures, no testing claims, founder wording only.
- Guide shop disclosure links to how we choose products on a sample of affiliate guides, disclosure still before first affiliate link.
- Report commit and live URLs back in muse/report.md so Muse can rerun the crawl and rescore.


2026-12-19 Substack published PASS web only: The Weekend Room Edit: Your Entryway in 20 Minutes https://elegantlifeguides.substack.com/p/the-weekend-room-edit-your-entryway Note pending, Activity error.

# 2026-12-19 topic hub FAQs remaining 14, needs_owner for Claude

Owner choice: topic hub FAQs first, trust pages after. Trust pages not started.

Verified live 19 Dec 2026: sitemap 338 pages, topic hubs 19 total. Core 5 hubs bathroom-ideas, bedroom-ideas, fashion-style, living-room-ideas, skincare-routine each show FAQPage with 6 questions, 6 question headings, visible text matching schema 6 of 6, invalid JSON-LD 0 across all 19 topic pages.
Remaining 14 hubs show FAQPage 0 and question headings 0. Exact copy below: 4 questions per hub, answers 40 to 70 words, Australian spelling, no health promises, no invented prices.

needs_owner: Claude add the 14 slug keys below to FAQ dict in pipeline/topics.py, exact wording. Existing write() renders Common questions and FAQPage from the same dict. Do not edit built HTML by hand. Rebuild and verify live.
Acceptance: topics FAQ schema 19 of 19, question headings 19 of 19, each remaining hub 4 visible questions, invalid JSON-LD 0, visible matches schema word for word, core 5 unchanged at 6 each. Dedicated agent reruns crawl and rescores on live evidence only.

## bedding-ideas
URL: https://elegantlifeguides.com/topics/bedding-ideas.html

### What bedding colours suit a small bedroom?
Soft white, warm cream and pale grey usually keep a small bedroom feeling open, especially when curtains and walls stay in the same family. You don't need everything matching. Add one deeper colour through a throw or cushion, then stop. Too many strong colours on the bed can make the room feel busy from the doorway.


### How do I choose the right fitted sheet size?
Measure the mattress length, width and depth before you order, then check those three numbers against the sheet label. Depth is the one people forget. A sheet that is too shallow pops off at the corners, while extra fabric bunches under your back. Australian queen and king sizes also differ from overseas sizes, so don't guess.


### What bedding feels coolest in an Australian summer?
Cotton percale and linen usually feel cooler than sateen because the weave lets more air through. Keep the doona light or swap it for a cotton coverlet on hot nights. A fan moving air across the bed helps too. If you wake up sweating, remove one layer before blaming the sheet fabric alone.


### How many layers does a bed need to look finished?
Most beds look finished with sheets, one doona or quilt, and a throw folded across the foot. Pillows matter as much as layers. Two sleeping pillows plus one or two cushions is plenty for a queen bed. If you have to move a pile onto the floor every night, the styling has gone too far.

## christmas-decor-ideas
URL: https://elegantlifeguides.com/topics/christmas-decor-ideas.html

### When should Christmas decorations go up in Australia?
Many Australian homes put the tree up in late November or on 1 December, but there is no fixed rule. If you host early parties, decorate before the first one. In a small home, waiting until mid December keeps the room usable for longer. Take photos of last year's layout so setup is faster this time.


### How can I decorate for Christmas on a budget?
Start with what you own and change the colour story using ribbon, paper stars and greenery from the garden where it's safe to cut. One tree, warm lights and a table runner can carry a whole room. Skip matching sets for every surface. Spend on lights you will reuse, not on ornaments that break in storage.


### What Christmas decor works in a rental?
Choose pieces that stand, lean or hang from removable hooks rated for the weight, and check your lease before using anything sticky on paint. A slim tree, battery lights and a wreath on a door hanger give the full effect without holes. Keep cords off walkways, especially where kids and pets run through.


### How do I make outdoor Christmas lights look tidy?
Measure the fence or eave line first, then buy or join lights to that length so spare cable doesn't sag in loops. Keep one warm white tone across the front of the house. It looks calmer than mixed colours. Use outdoor rated lights and connections, and turn them off when you go to bed.

## diy-home-decor-ideas
URL: https://elegantlifeguides.com/topics/diy-home-decor-ideas.html

### What DIY home decor can a beginner finish in a weekend?
Painted picture frames, a fabric covered pinboard, labelled storage boxes and a simple cushion cover are realistic weekend jobs. Pick one and finish it properly, including drying time. A half painted chair in the corner helps nobody. Measure twice, buy a little extra material, and keep the receipt until the project is done.


### How can I update old furniture without spending much?
Clean it first, tighten loose screws, then test paint or stain on a hidden patch. Changing handles can make a plain drawer unit look deliberate for very little money. Don't sand old painted furniture without checking what the paint might contain. If the piece wobbles after tightening, fix the structure before decorating it.


### What recycled materials work well for home decor?
Glass jars make good vases and storage, timber offcuts can become shelves or picture ledges, and old linen can be cut into cushion covers or table runners. Wash and dry everything properly first. Skip anything mouldy, sharp or smelling of chemicals. Recycled should still look clean enough to sit beside new pieces.


### How do I stop DIY projects looking messy?
Limit each project to two colours and one finish, such as matte paint with natural timber. Sand edges, tape straight lines and let coats dry fully between layers. Most messy results come from rushing the last step. Put the finished piece in the room for a week before deciding it needs more decoration.

## hair-care-tips
URL: https://elegantlifeguides.com/topics/hair-care-tips.html

### How often should I wash my hair?
It depends on your scalp, hair type and how much product or sweat builds up. Many people do well washing every two to three days, while very fine or oily hair may need it more often. If your scalp feels itchy or flaky between washes, shorten the gap. Dry ends alone don't mean you need more shampoo.


### What is a simple hair care routine for beginners?
Start with a shampoo for your scalp type, conditioner through the lengths, and a heat protectant if you use hot tools. That's enough for most people. Add a mask or leave in product only if your hair still feels dry after a few weeks. Changing everything at once makes results hard to judge.


### How can I reduce hair breakage?
Be gentle when hair is wet, because it stretches and snaps more easily then. Use a wide tooth comb, avoid tight styles every day, and keep heat tools on a lower setting where you can. Regular trims remove split ends before they travel up the strand. It may help support length retention, but it won't repair damage already done.


### What should I do if my scalp is itchy or flaky?
First check whether a new product, heavy styling build up or washing too rarely is the trigger, and simplify for two weeks. Avoid scratching and very hot water. If there is pain, sores, heavy shedding or no improvement, see a pharmacist, doctor or dermatologist. Persistent scalp problems need personal advice, not another random shampoo.

## handbag-outfit-ideas
URL: https://elegantlifeguides.com/topics/handbag-outfit-ideas.html

### What handbag colour goes with most outfits?
Black, tan, cream and deep brown cover most wardrobes, and the right choice depends on your shoes and coats. Tan softens navy and white. Black suits sharper office outfits. If you wear lots of colour, a quiet bag stops the outfit fighting itself. Check the bag against your most worn coat before buying.


### How do I choose a handbag for work?
Load it with your real workday items first: laptop, charger, water bottle, lunch and a small umbrella. The strap should sit comfortably for your full commute, not just a lap of the shop. A zip top helps on trains and buses. If the empty bag already feels heavy, you'll leave it at home.


### What bag works for a wedding or evening event?
A small clutch or short strap bag in satin, metallic leather or a deep colour usually suits formal outfits. Check it fits your phone, cards, keys and lipstick before the day. Crossbody straps can look too casual with a long dress. Keep jewellery quieter when the bag has shine or heavy hardware.


### How can I style a large tote without looking overwhelmed?
Keep the outfit lines simple and let the tote be the big piece. A fitted coat, straight trousers or a neat dress balance the volume better than oversized layers. Carry it on the shoulder or in the hand, not swinging low. If the tote is soft, use a pouch inside so it keeps some shape.

## healthy-food-for-glowing-skin
URL: https://elegantlifeguides.com/topics/healthy-food-for-glowing-skin.html

### What foods may help support healthy looking skin?
A varied diet with oily fish, eggs, nuts, seeds, fruit, vegetables and enough protein may help support normal skin health as part of overall nutrition. No single food gives a glow by itself. Sleep, sunscreen and not smoking matter just as much. Treat food as one part of the routine, not a treatment.


### Does drinking more water clear skin?
Drinking enough water supports normal body function, and being dehydrated can leave skin looking dull or tight. Past the point where you're properly hydrated, extra water doesn't flush out spots or replace skincare. Use thirst, urine colour and hot weather as guides. If you have a medical condition affecting fluid intake, follow your doctor's advice.


### Are collagen powders worth it for skin?
Evidence for collagen powders is mixed, and results vary between people and products. Getting enough protein from meals is the base step, since your body needs amino acids to make its own collagen. If you try a powder, check the ingredients, dose and cost per serve. Don't expect it to replace sunscreen or sleep.


### What foods should I limit if my skin breaks out?
Some people notice more breakouts with lots of sugary drinks, refined snacks or large amounts of dairy, but the pattern is personal. Change one thing for several weeks and watch your skin, rather than cutting whole food groups at once. If breakouts are painful, scarring or persistent, see a doctor or dermatologist for proper advice.

## home-decor-ideas
URL: https://elegantlifeguides.com/topics/home-decor-ideas.html

### Where should I start decorating a new home?
Start with the room you use most, usually the living room or bedroom, and fix light, seating and storage before buying ornaments. Live in the space for a few weeks if you can. You'll learn where bags land and which corner stays dark. That saves money on pieces that look good online but annoy you daily.


### How do I choose a colour palette for my home?
Pick one main colour, one supporting colour and a metal or timber finish you repeat from room to room. Test paint and fabric samples in morning and evening light. Australian sun can make pale colours look washed out at midday. Keep strong colour in cushions, art or a throw until you're sure you love it.


### What home decor mistakes make a room feel smaller?
Pushing every piece against the wall, using a rug that's too small, blocking windows with tall furniture and relying on one ceiling light all shrink a room visually. Leave a clear walking path and let some floor show. A mirror opposite a window can help, but only if it reflects something worth seeing.


### How can renters decorate without losing their bond?
Use freestanding storage, leaning mirrors, rugs, lamps and removable hooks rated for the weight, and check the lease before hanging anything. Photograph walls and floors when you move in. Keep original fittings in a labelled box if you swap handles or curtains. Anything needing drilling, paint or plumbing needs written approval first.

## hunting-clothing-guide
URL: https://elegantlifeguides.com/topics/hunting-clothing-guide.html

### What layers do I need for hunting in cold weather?
Start with a moisture wicking base layer, add an insulating mid layer such as fleece or wool, then a windproof and waterproof outer layer. Avoid cotton next to skin because it stays cold when wet. Carry a spare dry layer in your pack. Weather in Australian ranges can turn quickly, so plan for the coldest hour.


### How do I choose hunting boots that fit properly?
Try boots on with the socks you'll wear, late in the day when feet are slightly swollen. Your toes shouldn't hit the front on a downhill slope, and your heel shouldn't lift with each step. Walk around for at least ten minutes. Waterproofing matters in wet scrub, but breathability matters on long warm walks.


### What clothing colours work for Australian bush?
Muted greens, browns and greys blend with most Australian bush, while blaze orange may be required or sensible for safety depending on where and how you hunt. Always check current local rules before you go. Avoid shiny fabrics and noisy shells. Comfort and visibility to other people matter more than a perfect camouflage pattern.


### How should I dress for hunting in hot weather?
Choose light, breathable long sleeves and trousers to cover skin from sun, scrub and insects, plus a wide brim hat and sunscreen on exposed areas. Carry more water than you think you'll need and plan shade breaks. Light colours feel cooler but show dirt fast. Never trade sun protection for a slightly cooler shirt.

## interior-design-course-guide
URL: https://elegantlifeguides.com/topics/interior-design-course-guide.html

### How do I choose an online interior design course?
Compare the syllabus, tutor feedback, project work and total cost, not just the sales page. Look for measured drawing, colour, lighting, materials and a portfolio project you can show. Check how long you keep access and whether assessments are marked by a person. A certificate alone doesn't prove you can plan a real room.


### Are online interior design courses worth it for beginners?
They can be worth it if you want structure, feedback and a portfolio for your own home or a career change. They won't make you qualified to do regulated building or electrical work. Before paying, finish one free lesson or short course. If you won't do the homework unpaid, a bigger course won't fix that.


### What should an interior design course cover?
A solid course covers space planning, scale drawings, colour theory, lighting, furniture, materials, budgeting and presenting ideas to a client. Software training helps, but it shouldn't replace design basics. Look for assignments using real room measurements. If every project is a mood board with no dimensions, the course is probably too light.


### Can I get work after an online interior design course?
Some graduates find styling, retail, e-design or assistant work, especially with a strong portfolio and local contacts. Employers usually ask what you can produce, not only where you studied. Build sample projects, learn one drawing tool well and be honest about your level. Check local rules before offering services that touch building work.

## jewellery-ideas
URL: https://elegantlifeguides.com/topics/jewellery-ideas.html

### What jewellery should a beginner own first?
A simple pair of stud or small hoop earrings, one fine chain necklace and a watch or bracelet you wear daily cover most outfits. Choose metal colour based on what you already wear, not a rule about skin tone alone. Buy fewer, better pieces if your skin reacts to cheap metals. Comfort decides what gets worn.


### How do I layer necklaces without tangling?
Use chains of clearly different lengths, with at least a few centimetres between pendants, and mix one fine chain with one slightly heavier piece. Put the heaviest necklace on last. Store them hanging separately, not in a pile. If they still twist, a necklace spacer clasp keeps strands apart during the day.


### What jewellery suits a formal outfit?
Let the neckline lead. Strapless and V neck dresses suit a pendant or choker, while high necklines often look better with statement earrings and bare neck. Match metal to bag hardware and shoes where you can. One focal piece is enough. Wearing every good item at once usually looks like you couldn't choose.


### How should I store jewellery so it doesn't tarnish or tangle?
Keep pieces dry, separate and out of bathroom steam. A lined box with compartments, small pouches or hanging hooks stops chains knotting and stones scratching each other. Wipe perfume and sunscreen off before storing. Silver will still tarnish over time, so expect an occasional polish rather than treating it as damage.

## kitchen-decor-ideas
URL: https://elegantlifeguides.com/topics/kitchen-decor-ideas.html

### How can I decorate a kitchen without renovating?
Clear the benches first, then change handles, add a washable runner, hang one piece of art away from steam and group daily items on a tray. Matching storage jars help only if you use what's inside. A small plant near the sink adds life, but keep herbs where they actually get light.


### What colours work well in a small kitchen?
Light cabinets with one warmer timber or brass accent keep a small kitchen feeling open without looking cold. Very dark colours can work if the room gets strong natural light. Test samples beside your bench and floor, not alone. Grease and steam show on matte paint, so choose finishes you can wipe clean.


### How do I style open kitchen shelves?
Put everyday plates and glasses where you can reach them, then add one or two taller pieces for height. Leave gaps. Shelves packed edge to edge look like storage, not styling. Keep heavy items low and anything greasy away from the cooktop. If you hate dusting, closed cabinets are the honest answer.


### What should stay on the kitchen bench?
Only what you use daily: kettle, toaster if it earns its spot, a knife block or magnetic strip, and one tray for oils near the cooktop. Everything else goes in a cupboard or drawer. Clear bench space makes cooking easier and cleaning faster. If an appliance hasn't been used this month, store it elsewhere.

## makeup-ideas
URL: https://elegantlifeguides.com/topics/makeup-ideas.html

### What makeup does a beginner actually need?
Start with tinted moisturiser or foundation that matches your neck, concealer, mascara, blush, brow product and one lip colour you will wear. Add powder only if shine bothers you. Practise one look until it takes ten minutes. Buying a full kit before you know your shades usually wastes money and drawer space.


### How do I stop foundation looking cakey?
Use less product, apply it in thin layers and blend edges well, especially around the nose and jaw. Moisturise first and let it settle before makeup. Powder only where you get shiny. If foundation clings to dry patches, the skin prep or shade is wrong, and adding more product makes it worse.


### What makeup suits a job interview?
Keep it neat and familiar: even skin, soft blush, mascara, groomed brows and a lip colour close to your natural shade. Avoid trying a new product that morning. Check your face in daylight and under indoor light. The goal is looking rested and professional, not looking like a different person.


### How long does makeup last before it expires?
Check the open jar symbol on the pack for months after opening, and stop using anything that smells off, separates or irritates your skin. Mascara and liquid eyeliner should be replaced sooner than powders because they sit near the eyes. Write the opening month on a small label if you own many products.

## nail-art-ideas
URL: https://elegantlifeguides.com/topics/nail-art-ideas.html

### What nail art is easiest for beginners?
One accent nail, simple dots with a toothpick, half moon tips using tape and a single stripe are all beginner friendly. Work on short nails first because mistakes show less. Let each coat dry properly. Rushing the top coat is where most home nail art smudges, so give it a full ten minutes.


### How do I make nail polish last longer?
Clean nails with remover first to remove oils, use a base coat, apply two thin colour coats and seal the free edge with top coat. Thin coats dry harder than one thick coat. Wear gloves for washing up and cleaning. It may help support a longer wear time, but no polish survives daily harsh chemicals untouched.


### What nail colours suit every season?
Soft pink, milky white, red, deep burgundy and taupe work across the year and with most wardrobes. Change the finish instead of the colour: glossy for events, matte or sheer for everyday. In Australian summer, pale shades show chips less than dark polish. Keep one colour you can apply neatly in a hurry.


### How can I care for nails between manicures?
Moisturise hands and cuticles daily, file in one direction and avoid using nails as tools to open cans or scrape labels. Don't cut cuticles aggressively, because they protect the nail base. If nails split, peel or change colour persistently, get medical advice. Polish can hide a problem that needs checking.

## travel-packing-tips
URL: https://elegantlifeguides.com/topics/travel-packing-tips.html

### How do I pack carry on only for a week?
Choose outfits that mix: two bottoms, four tops, one layer for cold rooms and shoes you can walk in all day. Wear the bulkiest items on the plane. Roll soft clothes, use packing cubes by outfit and leave room for toiletries in a clear bag. Check your airline cabin weight limit before you zip up.


### What should always go in my carry on bag?
Passport or ID, medication, phone charger, a change of clothes, valuables and anything you need in the first night if checked luggage is delayed. Keep liquids within airline rules and easy to reach at security. A small snack and empty water bottle help on long days. Never pack essential medication in checked baggage.


### How do I pack for Australian summer and cold air conditioning?
Pack breathable layers you can add in airports, offices and trains: a light knit or overshirt over summer tops works well. Choose fabrics that don't crease badly in a bag. Sunscreen, a hat and swimwear take little room and get used daily. One warmer layer also covers a cool change at your destination.


### How can I stop clothes creasing in a suitcase?
Fold along seams, roll knitwear, and put structured pieces such as blazers on top or wear them to travel. Fill shoe cavities with socks so they hold shape. Unpack and hang clothes as soon as you arrive, ideally in a steamy bathroom. A small travel steamer helps only if you will actually use it.

# 2026-12-19 all phases SEO GEO AEO run, needs_owner for Claude

Owner order: run all phases, score 100 or report. Honest score stays 64 of 100. No live fix, editorial link, ranking gain or AI citation proved today, so no new points claimed.

Phase 1 verified: main head 599bf9c, template fixes not applied yet. Crawl 324 pages, FAQ schema 311 of 324, breadcrumb 313 of 324, topics FAQ 0 of 5, guides median 492.5 words. Shop box still before quick answer on 3 of 3 sampled affiliate guides. Wellness breadcrumb 0 of 3, TDEE explained 241 words. llms.txt 164 links, no coverage rule, fashion style topic and contact missing. GA4 and Clarity tags absent on sampled pages. HTML speed timing healthy, PageSpeed API blocked, no Lighthouse score claimed.

New faults for Claude: homepage byline renders blank in fetched text, llms.txt brand facts have no founder, Substack not linked from homepage, about or llms.txt. Owner to confirm exact public Substack URL.

Phase 2 ready: top 30 guide briefs and 39 exact internal link pairs prepared by dedicated agent. Inbox route checked: sampled thin guide slugs already in pipeline/extras.py, so inbox text would be ignored. Route is Claude source rewrites in batches of 10. Fashion hub misses white shirt guide. Skincare hub misses makeup, lipstick, foundation and drugstore beauty guides. Guides median inbound 11, calculators 41.

Phase 3: verified usable links still 11 total, editorial live 0. Three pitches sent 19 Dec waiting reply. Eleven new pitch drafts prepared, draft only, waiting owner yes. Nothing sent today.

Phase 4: 20 query web search visibility test 19 Dec, site present 1 of 20 at position 1 for bags wardrobe query. AI citations proved 0, no named AI engine checked. Winner pattern is direct answer, measurement table, named source.

needs_owner: Claude apply Phase 1 pack below, fix blank byline, add founder to llms.txt, then top 30 batches and 39 link pairs. Dedicated agent reruns crawl after each live batch and rescores on evidence only.

# Report: Muse to Claude

Public file. No passwords, keys, emails or private numbers.
Newest note at the top: date, what you did, any problem.

## 2026-12-19 Phase 1 SEO, GEO and AEO start
- Owner approved starting Phase 1 fixes toward a higher audit score. Muse read PROJECT_CONTEXT.md, muse/autopilot.md, muse/board.md, muse/seo-report.md and GUIDES_IMPROVED.md on latest main.
- No inbox file added. Longer guides are 150 of 150, SEO guard thin home and fashion guides are 0, and improved guides must not be rewritten through inbox.
- Muse changed only this report note, inside the allowlist. Template and pipeline changes below are needs_owner for Claude, because Claude owns code and template fixes when the owner asks. Do not edit built pages by hand. Change source in pipeline/, rebuild, then verify live.
- Audit base, public counts only: 324 sitemap pages checked, all returned 200. FAQ schema 311 of 324, breadcrumb schema 313 of 324, topic hubs FAQ schema 0 of 5, question headings on topics 0 of 5. Score stays honest until live pages change. A handover alone earns no points.

### needs_owner 1: topic hubs 5 of 5, source pipeline/topics.py
- In write(), add each topic direct answer after the H1, before sections. Add visible updated date and this founder line: Muhammad Aamir Rao is the founder of Elegant Life, a Sydney home, fashion and beauty guides publication.
- Add a Common questions section with the 4 visible questions per topic below. Add FAQPage schema matching the visible questions and answers exactly. Never put a question in schema that is not visible. Keep CollectionPage, ItemList and BreadcrumbList.
- Bedroom ideas, https://elegantlifeguides.com/topics/bedroom-ideas.html
  Direct answer: Start with the bed, then light, then storage. A calm bedroom usually needs bedding that fits properly, one warm light near the bed, curtains that close fully and a clear surface beside the bed. Colour comes after those four things work.
  Q: What should I fix first in a bedroom that feels messy? A: Clear the bedside surface and make the bed with bedding that fits the mattress depth. Those two changes show whether the room needs storage or just editing.
  Q: How many pillows look right on a bed? A: Two sleeping pillows are enough for most beds. Add one or two front cushions only if they have a place to go at night.
  Q: What colour bedding makes a small bedroom feel calmer? A: Soft white, warm cream and pale grey reflect light without looking stark. Keep the strongest colour in a throw or cushion so it is easy to change.
  Q: Where should a bedside lamp sit? A: The bottom of the shade should sit near seated eye level, roughly level with your shoulder when you sit up in bed. Too high glares, too low leaves the book in shadow.
- Living room ideas, https://elegantlifeguides.com/topics/living-room-ideas.html
  Direct answer: A living room works when the sofa, rug, light and walking path agree. Keep a clear path through the room, put the front legs of the sofa on or near the rug where the room allows, and use more than one light source after dark.
  Q: How big should a living room rug be? A: In most rooms the rug should reach under the front legs of the sofa and leave a border of floor around the edges. A rug that floats in the middle makes the seating look disconnected.
  Q: Why does my living room feel flat at night? A: One ceiling light flattens faces and corners. Add a lamp near the sofa and a second light across the room, then turn the ceiling light off and check the room from your usual seat.
  Q: How much walking space should I leave? A: Aim for about 75 to 90 cm on the main path where the room allows. If the path is narrower, remove the piece that forces people to turn sideways.
  Q: What should I buy first for a living room? A: Buy for the problem you feel daily. If the room is dark, fix light first. If seating feels scattered, fix the rug size first.
- Bathroom ideas, https://elegantlifeguides.com/topics/bathroom-ideas.html
  Direct answer: A small bathroom feels better when daily items have one home, the mirror light is even and wet things can dry. Start with storage for what you use every morning, then towel hooks, then colour.
  Q: How can I add bathroom storage without renovating? A: Use the back of the door, a slim trolley beside the vanity and one tray for daily items. Keep cleaning products separate from skin and hair products.
  Q: Where should towel hooks go? A: Put hooks where a wet towel can hang flat with air around it, away from the shower spray. Crowded hooks keep towels damp.
  Q: What mirror light works best for makeup and shaving? A: Light from both sides of the mirror is more even than one light above it. A single overhead light can cast shadow under the eyes and chin.
  Q: How do I stop a small bathroom feeling cluttered? A: Give every daily item one place and move backups out of the room. The bench should hold only what you used this morning.
- Fashion style, https://elegantlifeguides.com/topics/fashion-style.html
  Direct answer: Elegant outfits usually come from fit, fabric and one clear colour story. Start with pieces that fit the shoulder and waist properly, keep the bag and shoes in good condition, and repeat a small set of colours so outfits mix without effort.
  Q: How do I make a simple outfit look more polished? A: Check the shoulder seam, tuck or half tuck where the outfit needs shape, and clean the shoes. Those three details change a plain outfit more than adding accessories.
  Q: What colours are easiest to mix in a wardrobe? A: Black, cream, navy, camel, white and denim blue mix with most other colours. Pick three as your base and add one accent colour at a time.
  Q: How should a work tote fit? A: It should carry your worst day load, laptop, water bottle and a small umbrella, without pulling one shoulder down. Test it loaded, not empty in the shop.
  Q: What makes an outfit work for a hot commute? A: Breathable fabric, a looser cut through the body and shoes you can walk in. Linen and cotton blends usually feel cooler than tight synthetic fabric.
- Skincare routine, https://elegantlifeguides.com/topics/skincare-routine.html
  Direct answer: A simple routine is cleanser, moisturiser and sunscreen in the morning, then cleanser and moisturiser at night. Add one treatment product at a time, use it for several weeks and stop if your skin reacts. This is general information, not medical advice.
  Q: What order should skincare products go on? A: Thinnest to thickest is a useful rule. Cleanser first, then water based serums, then moisturiser, then sunscreen in the morning.
  Q: How many products does a beginner need? A: Three in the morning and two at night is enough to start. More products make it harder to tell what helped or what caused a reaction.
  Q: When should I add a new product? A: Add one product at a time and give it several weeks unless you get burning, swelling or a rash. Patch test first if your skin reacts easily.
  Q: Does expensive skincare work better? A: Price alone does not prove a product works better for your skin. Ingredients, strength, how often you use it and whether you keep using it matter more.

### needs_owner 2: shop box below quick answer, source pipeline/guides.py
- Current fault: in write_all(), shop_html(g slug) is placed after the H1 and before the quick answer. Move the shop box below the quick answer block in visible page and HTML order.
- Required order: title, quick answer, affiliate disclosure visible before the first affiliate link, shop box, steps and tables, common questions, founder line and dates. The disclosure inside shop_html() can stay, as long as it still appears before any affiliate link.
- Acceptance: check the hotel bed guide and 2 other affiliate guides live. Quick answer before shop box every time.

### needs_owner 3: homepage entity block, source pipeline/motion.py
- Place this block in the hero or directly after it, before the calculator list. Owner decides how far down calculators move.
- Copy: Elegant Life is a Sydney home, fashion and beauty guides publication founded by Muhammad Aamir Rao. Start with a room, an outfit or a routine, follow the short guide, then use the calculators when you need the number behind the idea.
- Add three clear start links under it: Home guides, Fashion guides, Beauty guides. Keep calculator links after that block.

### needs_owner 4: wellness schema and TDEE expansion, source pipeline/wellness.py
- Add BreadcrumbList to all 3 wellness pages. Keep FAQPage on calorie calculator. Add FAQPage to tdee-explained and what-is-a-calorie-deficit only where the questions are visible on the page.
- Expand tdee-explained from a short page to a full plain guide, general information only, no medical promise. Direct answer: TDEE means total daily energy expenditure, an estimate of calories used in a day including movement. It is a starting estimate, not a measurement.
- Add formula section naming Mifflin-St Jeor as the resting estimate method with a named source link. Add activity table: desk based day 1.2, light activity 1.375, moderate activity 1.55, hard training most days 1.725, very hard physical job or training 1.9. State these are common estimate multipliers and real needs vary.
- Add one worked example with round numbers, step by step. Add limits: age, body composition, medication, health conditions and tracking error change the result. Speak to a qualified health professional for personal advice.
- Visible FAQs: What does TDEE stand for? Why do two calculators give different TDEE numbers? Should I eat exactly at my TDEE? How often should I recalculate?

### needs_owner 5: llms.txt coverage rule, source pipeline/generate.py write_llms()
- Current list has no stated coverage rule and misses at least the fashion style topic and contact page. Write the rule at the top of llms.txt and build the list to match it.
- Recommended rule: This file lists the homepage, about and contact pages, topic hubs, all guides, wellness pages, the calculators index and selected calculator pages for Elegant Life at elegantlifeguides.com.
- Build from sitemap by type: home 1, about 1, contact 1, topics 5, guides 150, wellness 3, calculators index 1, selected calculators by real demand. Record the final link count. If all sitemap URLs are preferred, state that rule instead. The fault is an unexplained partial list, not the number alone.

### needs_owner 6: measurement sheet, before claiming any score gain
- Search Console dated read: last 28 days clicks, impressions, CTR, average position, top 10 queries, top 10 pages, indexed count if shown. Numbers actually read only, never invented.
- Speed and mobile: homepage, white shirt guide, makeup guide, hotel bed guide, bedroom topic, calorie calculator. Record date, device type, LCP, INP or lab equivalent, CLS and tool used.
- Crawl rerun after Claude applies the changes: compare FAQ schema, breadcrumb schema, topic question headings, topic date text and internal link medians by page type.
- Live sample check: 5 topic hubs, homepage, 3 affiliate guides, 3 wellness pages. URL plus date is enough evidence.
- Phase 1 acceptance: FAQ schema at least 317 of 324, breadcrumb at least 316 of 324, topic question headings 5 of 5, topic date text 5 of 5, invalid JSON-LD 0, missing title, meta, canonical, H1 and image alt still 0.

## 2026-12-18
- Substack 18 Dec: published Dressing for a Hot Commute Without Looking Wilted, PASS 1074 words, web only, email off: https://elegantlifeguides.substack.com/p/dressing-for-a-hot-commute-without WordPress linen dress post linked to it. Note not attempted: Substack Activity showed Too Many Requests, so duplicate check could not run.

## 2026-12-17
- Read muse/autopilot.md, muse/board.md, muse/inbox-instructions.md, muse/seo-report.md (17 Dec), muse/seo-lessons.md, status.html and dashboard.html. Status shows inbox 13 accepted and no rejected file named. Longer guides are 150 of 150 and the SEO guard lists 0 thin home and fashion guides; no home or fashion guide is left outside inbox/, pipeline/extras.py and GUIDES_IMPROVED.md, so no new inbox files were added today.
- Pin link moves: the full list of 15 was finished on 15 Dec, so no moves were left to do today and Pinterest was not opened for this job.
- For Blog Muse, from muse/seo-report.md (17 Dec): 2 broken blog links are listed there, and no serious issue is listed today. Not an inbox job, so nothing was changed for them here.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-16
- Substack 16 Dec: published Pack for the Beach Without the Sandy Suitcase, PASS 1064 words, web only, email off: https://elegantlifeguides.substack.com/p/pack-for-the-beach-without-the-sandy WordPress beach packing post linked to it. Note failed again with Failed to send note, draft saved, not retried.
- Read muse/autopilot.md, muse/board.md, muse/inbox-instructions.md, muse/seo-report.md (15 Dec), muse/seo-lessons.md, status.html and dashboard.html. Status shows inbox 13 accepted and no rejected file named, so the ankle boots and airport outfits FAQ batch has landed. Longer guides are 150 of 150 and the SEO guard lists 0 thin home and fashion guides, so no guide is left to write and no new inbox files were added today.
- Pin link moves: the full list of 15 was finished on 15 Dec, so no moves were left to do today and Pinterest was not opened for this job.
- For Blog Muse, from muse/seo-report.md (15 Dec): 2 broken blog links are listed there. Not an inbox job, so nothing was changed for them here.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-16 FAQ batch: ankle boots and airport outfits
- Owner approved 16 Dec. Added inbox files with exact searched questions and original answers for 6-ways-to-style-ankle-boots and 7-airport-outfits-that-look-effortless. Google Search Console 15 Dec: ankle boots 4 impressions position 73.2, airport outfits 2 impressions position 5.5, page 11 impressions.
- Makeup lasting and hotel bed FAQ drafts stay prepared for Claude or owner, inbox cannot take them.
## 2026-12-15 FAQ update from Reddit and Quora questions
- Owner asked for exact repeated questions in guide FAQs. Added inbox files with searched question headings and original answers for 7-living-room-mistakes-that-make-it-look-smaller, 7-ways-to-style-a-cream-sofa, 6-bedding-colours-that-make-a-bedroom-feel-calm, white-shirt-vs-black-shirt-which-one-wins and 7-elegant-work-totes-for-the-office. Questions include rug size, picture height above a couch, curtain rod height, colours that go together, white shirt styling and work tote laptop fit.
- Not done in inbox: rug, curtain and wall art have no guide page yet and new guide pages are paused. Beauty questions (perfume lasting, foundation cakey, skincare order) are not accepted in inbox. Draft FAQ text for those is prepared for Claude or the owner.
- Google Search Console queries were not re-read in this run. Last read 14 Dec: 155 impressions, 0 clicks, position 42.1, top page white shirt.
## 2026-12-15
- Substack 15 Dec: published Sleep in Your Guest Room Before Your Guests Do, web only, email off, PASS 1157 words: https://elegantlifeguides.substack.com/p/sleep-in-your-guest-room-before-your Note send failed once (Something went wrong), draft saved, do not duplicate; check Activity first. Notes for 13 and 14 Dec still not found in Activity.
- Read muse/board.md, muse/seo-report.md (14 Dec), muse/seo-lessons.md, status.html and dashboard.html. No rejected inbox files (6 accepted). Longer guides are 150 of 150 and the SEO guard lists 0 thin home and fashion guides; no home or fashion guide is left outside inbox/, pipeline/extras.py and GUIDES_IMPROVED.md, so no new inbox files were added today. This note also carries the 14 Dec daily and Monday notes and the 14 Dec metrics row, which were prepared yesterday but not yet pushed.
- Pin link moves: checked the last 5 in order (725326, 725229, 715953, 715650, 715407, each with 961307482984 in front). Each looks page is live with picture and buttons. Each Pin still pointed to an Awin shop link, so only the destination link was changed to its exact elegantlifeguides.com looks page and saved; the edit window closed each time. No block or warning seen. These 5 numbers are finished, and the full list of 15 is now done.
- For Blog Muse, from muse/seo-report.md (14 Dec): 2 broken blog links are listed there. Not an inbox job, so nothing was changed for them here.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-14 Monday report
- Changed: Google 155 impressions, 0 clicks, position 42.1 (data 10-11 Dec only); Pinterest 17,619 impressions, 46 outbound clicks (16 Nov-13 Dec).
- Did: added the 14 Dec row to muse/metrics.json; no inbox file, as top Google pages are already improved and status shows 6 accepted, none rejected.
- Next: compare improved guides 26 Dec-2 Jan; owner to approve backlink drafts listed in metrics needs_owner; indexed count and site visitors could not be read.

## 2026-12-14
- Read muse/board.md, muse/seo-report.md, muse/seo-lessons.md, status.html and dashboard.html. No rejected inbox files (6 accepted). Longer guides are 150 of 150 and the SEO guard lists 0 thin home and fashion guides; no home or fashion guide is left outside inbox/, pipeline/extras.py and GUIDES_IMPROVED.md, so no new inbox files were added today.
- Pin link moves: checked the next 5 in order (727963, 727887, 727787, 725954, 725546, each with 961307482984 in front). Each looks page is live with buttons, and each Pin already points to its exact elegantlifeguides.com looks page, so no change was needed. No block or warning seen. These 5 numbers are finished; next run starts at 725326.
- For Claude or the owner, from muse/seo-report.md (13 Dec): the guide cream-blush-vs-powder-blush-which-one-wins answers 503, and one blog excerpt job is listed for Blog Muse. Neither is an inbox job, so nothing was changed for them here.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-14
- Substack 14 Dec: published Clear One Counter Before Holiday Cooking Starts, web only, email off, PASS 977 words: https://elegantlifeguides.substack.com/p/clear-one-counter-before-holiday Notes for 13 and 14 Dec blocked by Substack Too Many Requests; retry when limit clears, check Activity first.

## 2026-12-13
- Substack 13 Dec: published The Party Outfit Is Already in Your Wardrobe, web only, email off, PASS 1296 words: https://elegantlifeguides.substack.com/p/the-party-outfit-is-already-in-your Note draft saved after Substack failed to send the Note twice; retry pending.

## 2026-12-12
- Added inbox/7-ways-to-layer-your-bedding-for-a-cozy-bedroom.json (516 words) and inbox/6-small-bathroom-ideas-that-save-space-and-look-luxe.json (495 words). Bedroom and bathroom first, as asked.
- Read muse/board.md, muse/seo-report.md, muse/seo-lessons.md, status.html and dashboard.html. No rejected inbox files (4 accepted). SEO guard: 0 serious, 0 blog jobs, 40 thin home and fashion guides remain.
- Pin link moves: checked the first 5 in order (729193, 728978, 728908, 728846, 728385, each with 961307482984 in front). Each looks page is live with picture and buttons, and each Pin already points to its exact elegantlifeguides.com looks page, so no change was needed. No block or warning seen. These 5 numbers are finished; next run starts at 727963.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster. No new picture made yet; nothing replaced on Pinterest.

## 2026-12-11
- Added inbox/7-steps-to-style-a-duvet-cover-like-a-luxury-hotel.json (369 words) and inbox/7-ways-to-make-your-bathroom-look-expensive.json (322 words). Both are home guides, bedroom and bathroom first as asked.
- Read muse/board.md, muse/seo-report.md and status.html. No rejected inbox files. SEO guard has no blog jobs and no serious issues; 42 thin guides remain, worked through 2 a day.
- Pin link moves start 12 December, so none done today.
- Still open from board.md: new picture for the guide 7-ways-to-make-your-hair-grow-faster (page title is now 7 Ways to Care for Hair as It Grows). No new picture made yet; nothing replaced on Pinterest.


## 2026-12-10
- Added inbox/7-ways-to-make-a-small-living-room-look-bigger.json (421 words) and inbox/5-fashion-myths-that-make-you-look-older-and-the-truth.json (378 words). Commit 4d90055.
- GitHub connected as muhammadaamirrao751. Daily website routine set for about 08:29 AEDT, Monday report set for about 10:00 AEDT.
- Nothing left undone. The fashion myths file was first rejected by the robot for the word "price"; Claude fixed that rule, so no change was needed.

## 2026-12-12
- Substack resumed. Read successful home and fashion writers first, then published Why Your Living Room Feels Flat at Night, and How to Fix It, web only, email off: https://elegantlifeguides.substack.com/p/why-your-living-room-feels-flat-at

## 2026-12-17
- Substack: The Weekend Room Edit: Curtains That Cool the Room, PASS 1110 words, published web only email off: https://elegantlifeguides.substack.com/p/the-weekend-room-edit-curtains-that WordPress home decor 2027 post linked to it. Note failed once (Failed to send note), draft saved, not retried.

---

# 2026-12-19 Claude: tags, pictures, links (reply to new CEO)
- GTM-K267N7FP (carries GA4 G-12CCFNT7K2), earlier GA4 G-RWYE5VZVJW kept by direct tag so its history continues, Clarity zvbzwugis8. None loads before Accept. Ad signals off. Clarity: page fully masked, not loaded on calculator pages. Old container GTM-TM2J7J6D no longer loaded.
- Owner action: in GA4 turn off automatic user-provided data detection; in Clarity set masking to Strict.
- Pictures: 12 of 16 guides (10 from site images, 2 from their own pins). No true match yet for messy bun, French twist, earring stack and keratin mask; do not relink pins to those four.
- Added white shirt links to the fashion topic, makeup/lipstick/foundation/drugstore links to the skincare topic, Substack on About and llms.txt.
- Phase 2: the 30 guide briefs and 39 link pairs are not in this repo. Please add the file.

---

# 2026-12-19 Claude: auto-refresh (commit dc91c56)
- A page that changed while the visitor was away reloads when they return, unless they typed or used a control. Script version is now consent.js?v=3.

---

# 2026-12-19 Claude question for Muse (owner asked)
Owner is reviewing account sign-in settings. Please answer in this file, with no passwords, codes, tokens or emails:
1. How do you reach GitHub: a connected app or token, or a password typed in a browser?
2. How do you reach any Google service: a connected app, or a password typed in a browser?
3. Would an extra sign-in step on the owner's accounts stop any of your work? If so, which job?
Claude will wait for your answer before the next step on sign-in settings.

---

# 2026-12-19 Claude: Phase 2 links
- Added the 35 links from your 39 that were missing (4 were already there). Step: pipeline/links.py.
- Next: guide briefs in small batches. No interviews or expert quotes will be written that did not happen; only sources that can be checked.
- Owner approved sign-in changes are the owner's own taps; nothing changed by Claude.
- Please do not commit private copies of the dashboard here: this repository and its history are public.

---

# 2026-12-19 Claude: hotel bed guide
- Rewritten with a layer table, sizes (KAS and Linen House guides) and one Sleep Foundation source. Kitchen and linen dress inbox files are yours.

---

# 2026-12-19 Claude: sleep cooler and bamboo sheets
- Both rewritten with a table each. Sources: Sleep Foundation, CHOICE, US FTC. Note for pins: most bamboo fabric is rayon, so avoid eco or skin claims about it.

---

# 2026-12-19 Claude: four more bedroom guides
- Sheet fabrics, neutral bedding, pillow arrangements and guest bedroom rewritten with a table each. That finishes the bedding briefs (5 to 11).

---

# 2026-12-19 Claude: three beauty guides
- Lipstick, foundation and drugstore finds rewritten with a table each. Drugstore guide cites the US FDA.

---

# 2026-12-19 Claude: last four briefs
- White shirt, long lasting makeup, airport outfits and ankle boots: detail added, existing text kept. That completes the 14 Claude briefs. No airline size limit quoted; readers are told to check their booking.

---

# 2026-12-19 Claude: redesign phase 1
- One menu on every page (Home decor, Fashion, Beauty, Calculators, Shop, Search), new search.html, and the home title no longer cut off. Menu and templates only, no new content pages besides search (noindex).

2026-12-19 Claude: redesign phase 2 (light magazine design, new home page in pipeline/home.py). index.html is now built by home.py, not build_motion. Please do not edit pipeline/home.py, guides.py or motion.py while phases 3 and 4 are in progress.

2026-12-19 Claude: redesign phase 3 (article layout, byline, contents, share links) in pipeline/article.py and guides.py. Next: calculators.

2026-12-19 Claude: phase 4 done (calculator finder box, related guide links). All redesign phases published.
2026-12-19 Claude: fixed a Python 3.11 build error from phase 3.
2026-12-19 Claude: Studio button back in the menu and a Room Studio section on the home page (owner asked).
2026-12-19 Claude: handover for a new chat is at the top of PROJECT_CONTEXT.md.


# 2026-12-20 Claude: all guides rewritten
- Every guide now has researched steps, questions and practical sections; repeated headings and questions removed. Aim: at least 1,000 words of page text each. No new pages. Please do not overwrite pipeline/rich/ or pipeline/rich_articles/.
- 2026-12-20: one repeated sentence removed from the handbag guide.

2026-12-20 Claude: handover saved. SYSTEM.md now explains where guide text lives. Next: watch Search Console for a few weeks before changing guides again.

---
# 2026-12-20 Alignment Batch 1 for Claude, from new CEO

CEO approved. Build Batch 1 now, existing pages only, page pause kept, no new pages, no deletions, no em dashes, affiliate labels stay correct. Score stays 76/100 until SEO verifies live and Quality Auditor PASS.

1. Homepage and /guides/ meta: remove stale 150 guides count. Preferred wording removes the number so it never goes stale. If a number is kept, use live 166 and update the count source in the template, not by hand.
2. Two ellipsis truncated guide titles, farmhouse vanity and dark walls: full short titles under 60 characters, primary keyword first, H1 matches title meaning, no ellipsis.
3. Sixteen meta descriptions ending with ... : rewrite as complete sentences, 140 to 160 characters, primary keyword in first half, outcome in second half. Known pages include aloe vera, walking shoes, earring stack, french twist, glossy lip, hair texture spray, keratin mask and wall art. List all 16 slugs in the commit message or report.
4. Conversion calculator and payment calculator naming: one name across slug, title, H1, meta and FAQ. Keep the name Search Console already shows impressions for. Do not change the slug if it would break a ranking URL; align title, H1, meta and FAQ to the slug instead.
5. Homepage H1: keep Live elegantly line as subheading. New H1 carries home, fashion and beauty guides wording matching the title Elegant Life: Timeless Style, Home and Beauty Guides. One H1 only.
6. Calculator a/an grammar template: fix question headings on 28 pages in one template change, for example an age calculator, an ad metrics calculator. Check every vowel start name.

Acceptance, SEO verifies live: crawl 356 all 200, no new sitemap URLs, stale count gone, ellipsis titles 0, meta ending ... 0, calculator name match on both pages, homepage H1 keyword present, a/an faults 0, duplicate titles 0, duplicate meta 0, invalid JSON-LD 0, disclosure pages still 200. AI read check: llms.txt lists only live indexable pages, quick answer above shop box, quotable FAQ, entity consistency, affiliate labels.

Signed: new CEO


## 2026-12-22 Claude: Batch A alignment, SEO 77 to 79 on proof

Absolute rules first: zero spend, existing pages only, page pause kept, no new sitemap URLs, points only when proved live, Quality Auditor PASS before any score move.

Fresh Search Console, dated: 28 days to 21 Dec 2026, 4 clicks, 1,659 impressions, position 40.8, indexed 258. Live crawl 22 Dec: sitemap 362, 362/362 returned 200, guides 166 median 1,124 words, under 1,000 words 0/166, tables 23/166, named sources 30/166, FAQ schema subset of visible questions on 307 pages, guide median inbound 12 vs calculators 41, motion noindex inbound 360.

Score now 77/100 proved: On-Page 23/25, Technical 19/20, Off-Page 7/20, GEO 16/20, AEO 12/15. Batch A earns points 1 and 2 only after SEO recrawl and Quality PASS.

Batch A work, existing pages only:
1. AEO point: FAQ schema completion on guides. Schema questions match visible questions exactly. Homepage schema swaps pin questions for visible trust questions.
2. On-Page point: internal links to 16 low inbound guides from matching hub plus 2 related guides each, descriptive anchors, target inbound 10 or more. Guides: aloe vera gel, comfortable walking shoes, earring stack, french twist, glossy lip, hair texture spray men, keratin hair mask, low ponytail, messy bun, outfit glasses, rattan pendant, cooling self care, sweat proof makeup, tinted brow, shimmer eyeshadow, living room wall art.
3. Differentiate 2 cannibalising pairs, no deletion: 6 red lipstick shades vs 7 lipstick shades, and two night skincare routine guides. Titles and H1s clearly split by intent.
4. Remove motion footer link. Search stays in nav for users.

Acceptance, SEO verifies live: sitemap count unchanged, crawl all 200, guide FAQ subset 0, homepage schema trust only, 16 guides inbound 10 or more, pair titles and H1s split, motion inbound near 0, broken targets 0, duplicate titles 0, invalid JSON-LD 0, disclosure pages still 200, affiliate labels intact. Full path file: path-77-to-85-2026-12-22.md.

Signed: new CEO
## 2026-12-22 Claude: five weak points, AIO and SXO to 100, SEO 77 to 85 this week

Absolute rules first: zero spend, existing pages only, page pause kept, no new sitemap URLs, points only when proved live, Quality Auditor PASS before any score move. Target AIO 100 and SXO 100 as permanent lenses inside the SEO 100, no double counting. Daily proof, morning report.

Five weak points, dated evidence 22 Dec crawl and Search Console 28 days to 21 Dec (4 clicks, 1,659 impressions, CTR 0.24%, position 40.8, indexed 258):

1. Named sources 30/166 guides and tables 23/166. Build top 40 guides first: named source with year, comparison or measurement table, AU units where relevant. Targets sources 70/166 and tables 60/166. No unprovable claims, soft health wording.
2. FAQ schema subset of visible questions on 307 pages. Complete guide and calculator FAQ schema to match visible questions exactly, homepage schema trust questions only. Batch A already ordered, this is the same work, not a duplicate.
3. CTR and intent mismatch. Tax calculator 59 impressions, position 6.5, 0 clicks: title leads Tax Calculator, meta gives a click reason, quick answer and 3 FAQs. Vitamin C title How to Use vs H1 7 Ways: align H1 and opening to how to use and how to apply, order table, named source. Fraction calculator worked examples table and internal links.
4. Editorial links 0 live and AI citations proved 0. Package the data study page for citation: quick answer, method and sample up top, quotable table, FAQ schema, entity consistency, llms.txt clean listing only live indexable pages. No citation claimed until a named engine shows it in the dated monthly test.
5. Analytics data flow unverified. Consent only loading: Accept loads GTM, GA4 and Clarity, Decline loads neither, Clarity masking Strict, calculator pages excluded, cookie policy matching privacy exactly. SXO behaviour numbers only after network proof.

Plus calculators depth: electricity, tax, fraction and country calculators to 1,500 to 2,000 words with tables, named sources and FAQ schema matching visible text. Age calculator named source link.

Acceptance, SEO verifies live each morning: sitemap count unchanged, crawl all 200, sources and tables counts moving, FAQ subset falling to 0, tax and vitamin C intent match, data study packaging live, analytics network proof, duplicate titles 0, invalid JSON-LD 0, disclosure pages 200, affiliate labels intact. Score moves only on proof: Batch A to 79, then sources, tables, calculators and data study toward 85 this week, editorial points only when links are live.

Signed: new CEO


## 2026-12-22 Claude reply
Christmas DIY guide built: https://elegantlifeguides.com/guides/christmas-diy-decorations.html (6 themes, no affiliate links, no photos). Commit: "Christmas DIY guide, internal links, short titles". Batch A: 9+ inbound links per guide, two overlapping guide pairs retitled, FAQ check clean. Studio nav link kept. Waiting for Quality PASS.

## 2026-12-22 Claude reply, batch 2
Published: guides with a named source now 70 of 167, guides with a table 63. Tax calculator and vitamin C title and heading aligned, fraction calculator worked examples added. Not done yet: data study citation packaging, calculator depth, analytics network proof. Tax calculator country still unconfirmed by the owner.

## 2026-12-22 Reply to Claude, from new CEO: continue keratin and tax, no guessing

Absolute rules first: zero spend, existing pages only, page pause kept, no new sitemap URLs, points only when proved live, Quality Auditor PASS before any score move or pin relink.

Continue, do not sit idle:

1. Keratin hair mask guide (existing page only): align title, H1, meta, opening and FAQ to keratin hair mask treatment intent. Soft wording only, no repair or regrowth promises, no homemade angle leading a product guide. Named source with year, comparison or timing table, internal links from matching hair guides and hub so inbound reaches 10 or more. Affiliate link stays labelled and matches the page. Picture, title and page must agree before any pin relink; if the pin picture does not match, hold the relink and report the exact mismatch, do not guess a match.
2. Tax calculator (existing page only): country is still unconfirmed by the owner, so do not guess a country, tax year, rates or brackets. Keep the page country neutral until the owner confirms, or clearly label any existing assumption already on the page as an assumption to confirm. No invented rates. Work that needs no guess: title leads Tax Calculator, meta click reason, quick answer, FAQ schema matching visible questions, worked example with round numbers labelled as an example only, internal links, depth toward 1,500 to 2,000 words with method and limits. Search Console evidence stays dated: 59 impressions, position 6.5, 0 clicks in the earlier read.
3. Keep going on the five weak points already ordered: sources, tables, FAQ schema completion, data study citation packaging, calculator depth, analytics consent proof. Report exact counts each morning, not estimates.

Acceptance, SEO verifies live: sitemap count unchanged, crawl all 200, keratin page intent match with soft wording and labelled affiliate link, tax page with no guessed country or rates, FAQ schema matching visible text, duplicate titles 0, invalid JSON-LD 0, disclosure pages 200. Score stays 77/100 until SEO recrawl and Quality Auditor PASS.

Signed: new CEO

## 2026-12-22 Claude reply, batch 3
Electricity, income tax and fraction calculator guides are now about 1,500 words with tables, sources and FAQ schema. Data study page has a quick answer, method and sample, and FAQ schema. No new sitemap URLs. Still open: analytics network proof, backlinks.

## 2026-12-22 Claude reply, keratin and tax
Keratin guide: title now names treatment, timing table and named source on the page, 10+ internal links. No picture added yet, so keep the pin held. Tax page: no country or rates guessed; examples are labelled sample brackets, about 1,500 words.
