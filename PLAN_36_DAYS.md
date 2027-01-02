# 36 day page plan

Owner decision, 2 January 2027: improve 10 existing pages a day, every page based on real research with a linked source. No new pages. Nothing hidden.

- **Pages:** 363 in total. The income tax calculator is done. This plan has 350 pages over 35 days, and day 36 is for the 12 basic pages and a full review.
- **Start:** Sunday 3 January 2027. **Day 36:** Sunday 7 February 2027. If a day is missed, move on from the next day number. Do not double up.
- **Order:** pages that already came close to page one of Google go first, then other pages people saw, then pages with no views, grouped by topic so one piece of research helps several pages.

## The rule that matters most

Changing 10 pages a day is safe only if each page really gets better. Adding words, swapping words or rewriting another article is what probably hurt us in December. So:

1. A page gets changed only when we have something real to add: a study, an official figure, a better tool, a tested answer or an original table.
2. If nothing real is found, make a small correction or leave the page alone, and write "no change" in the log. That counts as done.
3. Ten is the most for one day, not a target to fill. Health, money and safety pages can take longer.
4. Never copy text. Read the source, write the finding in our own words and link it.
5. Never invent a source, a number, a test or an experience.

## Start here each day

1. Open `START_HERE.md` and `PAGE_CHECKLIST.md`. Take the first ten pages without a tick. Saved sources are in `RESEARCH_BANK.md`.
2. Work on **one page at a time**: research, write, build, check, log.
3. Follow "How one page is built" for the layout and "How to do one page" for the research.
4. Use the checklist below before the page goes live.
5. Write what changed in the log at the end.

The code for finished pages is in `pipeline/research.py`: one entry per page for the text, `REFS` for references and `NEXT` for the three closest pages. Adding an entry gives a page the new layout.

## Expert review, 2 January 2027

What an outside reviewer would say after measuring the first ten pages on a phone.

| Problem | Why it matters | Status |
|---|---|---|
| Nearly half of each guide was nine huge cards, many unrelated (bathrooms under a bed guide) | Long pages, wrong topic | Fixed on the 10: three close matches |
| Steps began about three screens down, after a long contents list and a shop box | People came for the steps | Fixed: contents list folds, shop box moved below the guide |
| The same advice appeared twice on one page | Wastes time, looks padded | Fixed on the 10 |
| No reference list | Sources were easy to miss | Fixed on the 4 guides |
| Calculators had no author, and a list of up to 38 links | Less trust, more scrolling | Fixed: author and date added, list folds |
| A maths sum told people to "check with a professional" | Generic text | Fixed: says sums are tested, with a contact link |
| Pictures are AI illustrations, with no first-hand photos or tests | The biggest gap against rivals | Open: needs the owner |
| The hair picture shows five-star ratings that no one gave | Can mislead readers | Open: needs a new picture |
| The site covers home, fashion, beauty and about 160 calculators | Hard to be known for one thing | Open: owner to choose the main topic |
| The About page talks about Pinterest more than about who checks the pages | Weak trust page | Open: rewrite with the owner |
| Other sites rarely link to us | Limits every page | Open: later, no paid links |

## How one page is built

Checked against Google's own guidance and five rival pages.

**Guide page, in this order**

1. **Search title and description:** the main words people type, in a natural sentence.
2. **Heading, author and real update date.**
3. **Quick answer:** two to four sentences that solve the question on their own.
4. **Main picture**, one short introduction, and a contents list that starts closed.
5. **The steps or choices,** within about two phone screens of the top.
6. **Second picture** if it helps, labelled when made with AI.
7. **What the research says:** questions as headings, findings in our own words, size and limits of the study, link beside the sentence.
8. **One table of our own** that helps the reader decide.
9. **Practical details:** sizes, care, common problems.
10. **Common questions:** real questions from Search Console, short answers, no repeats.
11. **References:** who, year, title, journal, link. Say so when only the summary was read.
12. **Shop box,** with the affiliate note.
13. **Read next:** three closely related pages, never random ones.

**Calculator page, in this order**

1. Title, author and date, then the quick answer with one example.
2. **The calculator,** on the first phone screen.
3. The answer, with its working.
4. How it works, in plain words.
5. Table of common answers.
6. Help with real situations (cash rounding, exam hurdles, fan ovens).
7. Worked example, then common mistakes.
8. Common questions.
9. Sources: official body, university or standard.
10. Related calculators. The full list starts closed.

**Checklist before a page goes live**

- Does it answer the search in the first screen?
- Is there one thing here that rival pages do not have?
- Is every important number linked to a source we opened?
- Is anything said twice? Cut it.
- Are the three next pages truly about the same topic?
- Do the tests pass, and does it look right at phone width?
- Is anything claimed that we did not do, test or read? Remove it.

**Limits**

- References support original work. They do not replace it.
- **Length (owner approved, 2 January 2027):** guides about 1,500 to 2,000 words, calculators about 800 to 1,200. No padding. Google sets no word count, so a page may be shorter or longer when its topic needs it.
- Count only the page text, not menus, shop boxes or "Read next". Pages must not all read the same.
- Health, money and safety pages need the strongest sources.
- No rank is promised. Check the results table every 7 days.

## How to do one page

1. **Read our page.** Mark each claim: proven, needs a source, or filler.
2. **Look at the real search words** in the day list below, and decide the one question the page must answer.
3. **Search for research.** Use two or three short searches, for example: topic + "systematic review", topic + "randomised trial", topic + "official guide".
   - PubMed, Cochrane Library, DOAJ and Semantic Scholar for studies.
   - Google Scholar as well, when it opens. It often blocks automated use. Never get around a block.
   - Government, standards and health bodies for rules and numbers.
   - Blogs and shops are not sources, except a maker's own sizes or care instructions.
4. **Open and read the source.** At least the abstract, and the full text when it is free. If only the abstract was read, do not claim more than it says.
5. **Prefer strong evidence:** systematic review, then trial, then large study, then expert body. Say when evidence is small, old or mixed.
6. **Write it plainly.** Example: "In a trial of 40 people, X did Y. It was a small study." Put the link beside the claim.
7. **Add one thing other sites do not have** (see the topic table).
8. **Cut filler** and repeated sentences. Shorter is fine.
9. **Pictures:** Muse or Flow pictures are allowed and must be labelled as AI illustrations. Use the owner's real photos when he has them.
10. **Check:** numbers against the source, links open, calculator tests pass, page looks right on a phone.
11. **Keywords:** use the words people really search inside normal sentences, headings and questions. Use the correct technical term once it is explained. Never repeat a phrase just to fit it in. Work on one page at a time.
12. **Log it** in the table at the end.

## Checks along the way

- **Every 7 days:** read Search Console. Write down pages in Google, impressions and clicks. Starting point: 94 pages on 28 December and 0 impressions from 25 to 31 December.
- **Day 14 decision:** if pages in Google are still falling, stop changing pages for a week and tell the owner. If steady or rising, carry on.
- **Ask Google to recheck** only the best few improved pages each day.
- **Possible double pages:** two pages on the same question compete with each other. Suggest a merge to the owner and do not delete or redirect without his yes. Known pairs: the two night skincare routines, the two debt payoff calculators (`payment-calculator` and `debt-payoff-calculator`), the small living room pages, and the glowing skin pages.

## What to search, by topic

| Topic | Search for | Where to look | What we add |
|---|---|---|---|
| Bedding and sleep | sleep temperature, bedding fibre, thermal comfort, pillow height | PubMed, Sleep Health Foundation, Healthdirect, CHOICE tests, maker size guides | size or layer table, care steps we can check |
| Living room and home | lighting and room brightness, colour and perceived room size, sofa dimensions | studies on lighting and perceived space, Your Home (Australian Government), product safety rules, maker dimensions | measured layout guide, room-size table |
| Kitchen and dining | kitchen work triangle, bench heights, food storage, lighting over tables | Food Standards Australia New Zealand, National Construction Code, lighting guides, maker dimensions | clearance and height table |
| Bathroom | ventilation and mould, slip resistance, vanity heights, water use | National Construction Code, Water Rating scheme, health departments on mould, product safety rules | size table, what a renter can and cannot change |
| Clothing | fibre care, garment fit, colour and contrast, foot health and heels | textile care label rules, PubMed on footwear, museum and fashion history archives, wool and cotton industry bodies | outfit table by occasion and weather, care table |
| Bags | bag weight and shoulder load, leather and vegan leather care | PubMed on load carrying, leather industry care guides, maker care pages | what-fits table, care steps by material |
| Jewellery | metal allergy, gold purity marks, piercing healing | nickel allergy studies on PubMed, Healthdirect, hallmark offices | metal comparison table with purity |
| Skin care | the named ingredient with "randomised trial" or "systematic review", sunscreen, irritation | PubMed, Cochrane, DermNet, American Academy of Dermatology, Cancer Council Australia, TGA | evidence table: what was tested, how many people, result, limits |
| Hair | hair shaft damage, shampoo and heat, minoxidil or oil evidence, traction | PubMed, American Academy of Dermatology, DermNet, Healthdirect | what the evidence says table, steps by hair type |
| Makeup | cosmetic wear time, eye cosmetic safety, skin tone ranges, contact allergy | PubMed, US FDA cosmetics pages, AICIS (Australia), American Academy of Dermatology | shade or finish table, hygiene and replace-by table |
| Nails | gel lamp UV, acrylate allergy, nail damage | PubMed, American Academy of Dermatology, DermNet, US FDA | risk and wear-time comparison table |
| Perfume | fragrance evaporation, fragrance allergy, skin hydration and scent | PubMed, IFRA, US FDA, DermNet | concentration table, test steps |
| Food and calories | the named food or measure with "systematic review" | PubMed, Cochrane, Australian Dietary Guidelines, NHMRC, Healthdirect | evidence table, plain limits and who should see a doctor |
| Travel | cabin baggage limits, liquids rules, jet lag, cabin humidity, travel health | Smartraveller, Home Affairs TravelSECURE, airline pages, CASA, PubMed | dated rules table, printable list |
| Christmas | candle and light safety, tree care, craft materials | Product Safety Australia, fire services, state energy advice | safety and cost table |
| Outdoor clothing | layering, wool and insulation, visibility rules | state government hunting rules, PubMed on thermal clothing | layer table. Also decide if this page belongs on the site |
| Courses | course length, cost, licence and job facts | training.gov.au, MySkills, course provider pages | dated course comparison |
| Money calculators | the formula name, official rate or rule | ATO, Moneysmart (ASIC), Reserve Bank, Bureau of Statistics, Fair Work | real Australian defaults, sourced worked example |
| Health calculators | the original paper for the formula, its accuracy and limits | PubMed, WHO, NHMRC, Healthdirect, pregnancy colleges | name the original study, error range, when to see a doctor |
| Maths calculators | the formal definition, common mistakes | maths textbooks that are free online, NIST, Australian Curriculum | retest every answer, show working step by step |
| Everyday calculators | the standard or definition behind the sum | NIST, BIPM, Time and Date rules, Fair Work, Energy Rating | retest every answer, useful real table |
| Home and DIY calculators | coverage rate, waste allowance, standard sizes | Australian Standards summaries, maker data sheets, building authorities | Australian product sizes, waste table |
| Country and carbon calculators | the newest official figures | World Bank, United Nations, Bureau of Statistics, emission factor reports | data year shown on the page |

## The days

"Seen" is Google impressions from 4 to 30 December with the average position. "People searched" shows real words from Search Console where we have them. Where we have none, it shows the page subject.

### Day 1: Sun 3 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Ways to Make Your Bed Look Like a Hotel Bed](https://elegantlifeguides.com/guides/7-ways-to-make-your-bed-look-like-a-hotel-bed.html) | Bedding and sleep | 68 at 24.3 | "how to make a bed like a hotel"; "dengan gambar" |
| [Rounding Calculator](https://elegantlifeguides.com/calculators/rounding-calculator.html) | Maths calculators | 52 at 11.4 | "two decimal places calculator"; "decimal rounding calculator" |
| [Binary Calculator](https://elegantlifeguides.com/calculators/binary-calculator.html) | Maths calculators | 40 at 24.7 | "binary addition calculator"; "binary calculator" |
| [Grade Calculator](https://elegantlifeguides.com/calculators/grade-calculator.html) | Everyday calculators | 33 at 9.3 | "overall grading calculator"; "grade calculator what do i need to pass" |
| [Oven Temperature Converter](https://elegantlifeguides.com/calculators/oven-temperature-converter.html) | Everyday calculators | 28 at 24.6 | "convection oven calculator"; "400f to celcius fan forced" |
| [Fraction Calculator](https://elegantlifeguides.com/calculators/fraction-calculator.html) | Maths calculators | 27 at 21.7 | "fraction calculator"; "fraction division calculator" |
| [7 Airport Outfits That Look Effortless](https://elegantlifeguides.com/guides/7-airport-outfits-that-look-effortless.html) | Travel | 23 at 20.6 | "comfortable airport outfits"; "outfits for the airport" |
| [Pythagorean Theorem Calculator](https://elegantlifeguides.com/calculators/pythagorean-theorem-calculator.html) | Maths calculators | 21 at 24 | "a2 b2 c2 calculator"; "pythagoras calculator" |
| [White Shirt vs Black Shirt — Which One Wins?](https://elegantlifeguides.com/guides/white-shirt-vs-black-shirt-which-one-wins.html) | Clothing | 20 at 10.5 | subject: white shirt vs black shirt — which one wins? |
| [7 Hair Products for Every Hair Type](https://elegantlifeguides.com/guides/7-hair-products-for-every-hair-type.html) | Hair | 19 at 20.5 | "best hair products by hair type"; "types of hair products" |

### Day 2: Mon 4 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [6 Winter Bag Colours That Go with Everything](https://elegantlifeguides.com/guides/6-winter-bag-colours-that-go-with-everything.html) | Bags | 18 at 10.6 | subject: winter bag colours that go with everything |
| [7 Denim Rules for Great Jeans](https://elegantlifeguides.com/guides/7-denim-rules-for-great-jeans.html) | Clothing | 17 at 8.2 | subject: denim rules for great jeans |
| [Dark Walls, Cream Linen and Warm Brass: One Elegant Home](https://elegantlifeguides.com/guides/dark-walls-cream-linen-warm-brass-light-one-elegant-home-in-three.html) | Living room and home | 16 at 2.5 | subject: dark walls, cream linen and warm brass: one elegant home |
| [Half-Life Calculator](https://elegantlifeguides.com/calculators/half-life-calculator.html) | Maths calculators | 15 at 17.9 | "half life graph"; "calculator half" |
| [7 Blazer Rules for a Polished Look](https://elegantlifeguides.com/guides/7-blazer-rules-for-a-polished-look.html) | Clothing | 15 at 10.3 | "blazer rules" |
| [6 Pillow Arrangements for a Styled Bed](https://elegantlifeguides.com/guides/6-pillow-arrangements-for-a-styled-bed.html) | Bedding and sleep | 14 at 8.4 | "6 pillows on bed" |
| [7 Neutral Bedding Ideas for a Calm Bedroom](https://elegantlifeguides.com/guides/7-neutral-bedding-ideas-for-a-calm-bedroom.html) | Bedding and sleep | 14 at 15.7 | "neutral bedding ideas" |
| [Fuel Cost Calculator](https://elegantlifeguides.com/calculators/fuel-cost-calculator.html) | Everyday calculators | 13 at 14 | "fuel cost calc"; "calculate fuel cost for a trip" |
| [Volume Calculator](https://elegantlifeguides.com/calculators/volume-calculator.html) | Maths calculators | 13 at 15.3 | "volume calculator"; "storage volume calculator" |
| [6 Steps to Get Dressed in 10 Minutes](https://elegantlifeguides.com/guides/6-steps-to-get-dressed-in-10-minutes.html) | Clothing | 13 at 24.3 | subject: steps to get dressed in 10 minutes |

### Day 3: Tue 5 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [6 Throw Blanket Textures That Matter](https://elegantlifeguides.com/guides/6-throw-blanket-textures-that-matter.html) | Bedding and sleep | 13 at 19 | "types of blanket textures" |
| [7 Steps to Style a Duvet Cover Like a Luxury Hotel](https://elegantlifeguides.com/guides/7-steps-to-style-a-duvet-cover-like-a-luxury-hotel.html) | Bedding and sleep | 12 at 5.3 | "how to make a bed hotel style with duvet cover" |
| [7 Ways to Style a Sleek Ponytail](https://elegantlifeguides.com/guides/7-ways-to-style-a-sleek-ponytail.html) | Hair | 12 at 2.2 | subject: ways to style a sleek ponytail |
| [Retirement Calculator](https://elegantlifeguides.com/calculators/retirement-calculator.html) | Money calculators | 11 at 5.1 | subject: retirement calculator |
| [Triangle Calculator](https://elegantlifeguides.com/calculators/triangle-calculator.html) | Maths calculators | 10 at 16 | subject: triangle calculator |
| [7 Lipstick Shades by Skin Tone: Nude to Oxblood](https://elegantlifeguides.com/guides/7-lipstick-shades-for-every-skin-tone.html) | Makeup | 10 at 5.9 | "what lipstick shades flatter every skin tone?" |
| [Rug vs No Rug in a Small Living Room — Which One Wins?](https://elegantlifeguides.com/guides/rug-vs-no-rug-in-a-small-living-room-which-one-wins.html) | Living room and home | 10 at 8.6 | "rug vs no rug" |
| [Day of the Week Calculator](https://elegantlifeguides.com/calculators/day-of-the-week-calculator.html) | Everyday calculators | 9 at 10.7 | "date & day-of-week calculator" |
| [Term Deposit Calculator](https://elegantlifeguides.com/calculators/term-deposit-calculator.html) | Money calculators | 9 at 11.1 | "term deposit calculator" |
| [Hex Calculator](https://elegantlifeguides.com/calculators/hex-calculator.html) | Maths calculators | 8 at 23.1 | "calculate hex"; "hex and calculator" |

### Day 4: Wed 6 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Sleep Calculator](https://elegantlifeguides.com/calculators/sleep-calculator.html) | Everyday calculators | 8 at 9.9 | subject: sleep calculator |
| [Loan Calculator](https://elegantlifeguides.com/calculators/loan-calculator.html) | Money calculators | 7 at 23.1 | "loan calculator"; "15000 loan over 5 years monthly payments" |
| [7 Ways to Style a Camel Coat](https://elegantlifeguides.com/guides/7-ways-to-style-a-camel-coat.html) | Clothing | 7 at 2.4 | "i am shopping for a silky scarf to compliment a camel colored winter coat" |
| [Date Calculator](https://elegantlifeguides.com/calculators/date-calculator.html) | Everyday calculators | 6 at 11.5 | subject: date calculator |
| [Root Calculator](https://elegantlifeguides.com/calculators/root-calculator.html) | Maths calculators | 6 at 15.3 | "calculator roots"; "fourth roots calculator" |
| [Sales Tax Calculator](https://elegantlifeguides.com/calculators/sales-tax-calculator.html) | Money calculators | 6 at 12.7 | "5 sales tax on 36" |
| [6 Affordable Scents That Smell Expensive](https://elegantlifeguides.com/guides/6-affordable-scents-that-smell-expensive.html) | Perfume | 5 at 13 | "seasonal scents list that smell expensive but are still easy to wear" |
| [6 Black Fixture Ideas for a Modern Bathroom](https://elegantlifeguides.com/guides/6-black-fixture-ideas-for-a-modern-bathroom.html) | Bathroom | 5 at 10.8 | subject: black fixture ideas for a modern bathroom |
| [6 Details of a Perfect Trench Coat](https://elegantlifeguides.com/guides/6-details-of-a-perfect-trench-coat.html) | Clothing | 5 at 7.2 | subject: details of a perfect trench coat |
| [7 Outfit Mistakes That Make You Look Shorter](https://elegantlifeguides.com/guides/7-outfit-mistakes-that-make-you-look-shorter.html) | Clothing | 5 at 7.2 | "what clothes make you look shorter" |

### Day 5: Thu 7 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Ways to Style a Cream Sofa](https://elegantlifeguides.com/guides/7-ways-to-style-a-cream-sofa.html) | Living room and home | 5 at 20.8 | subject: ways to style a cream sofa |
| [Cheap vs Expensive Handbag — Which Look Wins?](https://elegantlifeguides.com/guides/cheap-vs-expensive-handbag-which-look-wins.html) | Bags | 5 at 9.8 | subject: cheap vs expensive handbag — which look wins? |
| [Age Calculator](https://elegantlifeguides.com/calculators/age-calculator.html) | Everyday calculators | 4 at 7 | subject: age calculator |
| [7 Details of a Perfect Outfit](https://elegantlifeguides.com/guides/7-details-of-a-perfect-outfit.html) | Clothing | 4 at 9.5 | subject: details of a perfect outfit |
| [7 Shoe Pairs Every Woman Needs](https://elegantlifeguides.com/guides/7-shoe-pairs-every-woman-needs.html) | Clothing | 4 at 7.5 | subject: shoe pairs every woman needs |
| [7 Spots to Perfect a Flawless Base](https://elegantlifeguides.com/guides/7-spots-to-perfect-a-flawless-base.html) | Makeup | 4 at 20 | subject: spots to perfect a flawless base |
| [Gel vs Acrylic Nails — Which One Wins?](https://elegantlifeguides.com/guides/gel-vs-acrylic-nails-which-one-wins.html) | Nails | 4 at 17 | subject: gel vs acrylic nails — which one wins? |
| [Little Black Dress vs Satin Jumpsuit — Which One Wins?](https://elegantlifeguides.com/guides/little-black-dress-vs-satin-jumpsuit-which-one-wins.html) | Clothing | 4 at 6.5 | subject: little black dress vs satin jumpsuit — which one wins? |
| [Calm bedroom ideas: bedding, colour and layout](https://elegantlifeguides.com/topics/bedroom-ideas.html) | Bedding and sleep | 7 at 76.7 | "calming bedroom ideas" |
| [Elegant bathroom ideas: space, light, storage and style](https://elegantlifeguides.com/topics/bathroom-ideas.html) | Bathroom | 3 at 6.7 | subject: elegant bathroom ideas: space, light, storage and style |

### Day 6: Fri 8 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Elegant living room ideas: space, light, sofa and finishing touches](https://elegantlifeguides.com/topics/living-room-ideas.html) | Living room and home | 2 at 7 | subject: elegant living room ideas: space, light, sofa and finishing touches |
| [A simple skincare routine: morning, night and common mistakes](https://elegantlifeguides.com/topics/skincare-routine.html) | Skin care | 2 at 7 | subject: a simple skincare routine: morning, night and common mistakes |
| [Calorie Calculator](https://elegantlifeguides.com/wellness/calorie-calculator.html) | Food and calories | 7 at 56.6 | subject: calorie calculator |
| [Period Calculator](https://elegantlifeguides.com/calculators/period-calculator.html) | Health calculators | 181 at 61.5 | "period calculator"; "pengiraan tarikh period" |
| [How to Use Vitamin C Serum: 7 Ways](https://elegantlifeguides.com/guides/7-ways-to-use-a-vitamin-c-serum.html) | Skin care | 116 at 81.6 | "how to use vitamin c serum"; "how to apply vitamin c serum" |
| [Due Date Calculator](https://elegantlifeguides.com/calculators/due-date-calculator.html) | Health calculators | 93 at 78 | "due date calculator"; "find due date by conception" |
| [BMI Calculator](https://elegantlifeguides.com/calculators/bmi-calculator.html) | Health calculators | 72 at 62.5 | "bmi calculator"; "adult bmi calculator" |
| [7 Ways to Make Your Makeup Last All Day](https://elegantlifeguides.com/guides/7-ways-to-make-your-makeup-last-all-day.html) | Makeup | 71 at 72.2 | "how to make makeup last all day"; "how to get my makeup to stay on all day" |
| [Debt Consolidation Calculator](https://elegantlifeguides.com/calculators/debt-consolidation-calculator.html) | Money calculators | 51 at 51.3 | "debt consolidation calculator"; "debt consolidation loan calculator" |
| [7 Ways to Style a White Shirt](https://elegantlifeguides.com/guides/7-ways-to-style-a-white-shirt.html) | Clothing | 47 at 61.3 | "how to style a white shirt"; "styling white shirt" |

### Day 7: Sat 9 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Distance Between Two Points Calculator](https://elegantlifeguides.com/calculators/distance-calculator.html) | Maths calculators | 34 at 36.6 | "distance between two points"; "halfway point between two places calculator" |
| [What is a calorie deficit? A gentle guide for beginners](https://elegantlifeguides.com/wellness/what-is-a-calorie-deficit.html) | Food and calories | 31 at 80.9 | "what does calorie deficit mean"; "calorie deficiency to lose weight" |
| [Turf Calculator](https://elegantlifeguides.com/calculators/turf-calculator.html) | Home and DIY calculators | 28 at 80.1 | "turf calculator"; "turf cost calculator" |
| [Rent Affordability Calculator](https://elegantlifeguides.com/calculators/rent-affordability-calculator.html) | Money calculators | 27 at 58.6 | "rent calculator based on income"; "rent calculator affordability" |
| [Emergency Fund Calculator](https://elegantlifeguides.com/calculators/emergency-fund-calculator.html) | Money calculators | 26 at 31.7 | "emergency fund calculator"; "emergency fund fund calculator" |
| [Travel Time Calculator](https://elegantlifeguides.com/calculators/travel-time-calculator.html) | Everyday calculators | 23 at 27 | "travel time calculator"; "kalkulator czasu przejazdu" |
| [6 Easy Makeup Steps for Beginners](https://elegantlifeguides.com/guides/6-easy-makeup-steps-for-beginners.html) | Makeup | 22 at 32.1 | "easy makeup step by step"; "easy makeup steps" |
| [7 Summer Skincare Tips for Healthy Glowing Skin](https://elegantlifeguides.com/guides/7-summer-skincare-tips-for-healthy-glowing-skin.html) | Skin care | 22 at 48.5 | "summer skin care tips"; "summer skincare tips" |
| [Random Number Generator](https://elegantlifeguides.com/calculators/random-number-generator.html) | Maths calculators | 20 at 35 | "generate random number between two numbers"; "random number generator between" |
| [6 Ways to Style Ankle Boots](https://elegantlifeguides.com/guides/6-ways-to-style-ankle-boots.html) | Clothing | 18 at 61.1 | "how to style ankle boots"; "how to dress up ankle boots" |

**Check day:** read Search Console and fill in the results table.

### Day 8: Sun 10 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Ideal Weight Calculator](https://elegantlifeguides.com/calculators/ideal-weight-calculator.html) | Health calculators | 16 at 71.5 | "calculation weight"; "estimate weight" |
| [Speed Calculator](https://elegantlifeguides.com/calculators/speed-calculator.html) | Everyday calculators | 14 at 40.3 | "kilometers per hour calculator" |
| [6 Ways to Pack Light for a Winter Trip](https://elegantlifeguides.com/guides/6-ways-to-pack-light-for-a-winter-trip.html) | Travel | 14 at 42.6 | "how to pack light for cold weather"; "how to pack light for winter travel" |
| [Double Cleanse Night Routine: 7 Steps](https://elegantlifeguides.com/guides/7-steps-for-a-night-skincare-routine.html) | Skin care | 13 at 56.1 | "night skin care routine steps"; "night skincare routine steps" |
| [7 Ways to Wear a Blazer Casually](https://elegantlifeguides.com/guides/7-ways-to-wear-a-blazer-casually.html) | Clothing | 13 at 52.1 | "how to style a blazer casually"; "how to casually wear a blazer" |
| [Pregnancy Conception Calculator](https://elegantlifeguides.com/calculators/pregnancy-conception-calculator.html) | Health calculators | 12 at 77.5 | "conceive date to due date calculator"; "conceived calculator due date" |
| [7 Bathroom Mirror Ideas That Make a Statement](https://elegantlifeguides.com/guides/7-bathroom-mirror-ideas-that-make-a-statement.html) | Bathroom | 10 at 55.8 | "bathrooms mirrors ideas"; "mirror ideas bathroom" |
| [Tile Calculator](https://elegantlifeguides.com/calculators/tile-calculator.html) | Home and DIY calculators | 9 at 86.3 | "tile calculator" |
| [6 Tote Bag Outfits for Everyday Errands](https://elegantlifeguides.com/guides/6-tote-bag-outfits-for-everyday-errands.html) | Bags | 9 at 49.7 | "tote outfit"; "tote bag outfits" |
| [Debt Payoff Calculator](https://elegantlifeguides.com/calculators/payment-calculator.html) | Money calculators | 8 at 49 | "monthly debt payment calculator"; "debt interest calculator" |

### Day 9: Mon 11 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Ways to Make Your Eyes Look Bigger](https://elegantlifeguides.com/guides/7-ways-to-make-your-eyes-look-bigger.html) | Makeup | 8 at 52.4 | "how to make eyes bigger" |
| [Vitamin C vs Retinol — Which One Wins?](https://elegantlifeguides.com/guides/vitamin-c-vs-retinol-which-one-wins.html) | Skin care | 8 at 86.4 | "vitamin c vs retinol"; "retinol vs vitamin c" |
| [Mulch Calculator](https://elegantlifeguides.com/calculators/mulch-calculator.html) | Home and DIY calculators | 7 at 34.3 | "mulch calculator"; "cubic metre calculator soil" |
| [7 Ingredients for Glowing Skin](https://elegantlifeguides.com/guides/7-ingredients-for-glowing-skin.html) | Skin care | 7 at 35.3 | "glowing skin, which ingredients to use" |
| [7 Linen Bedding Ideas for a Luxury Hotel Bedroom](https://elegantlifeguides.com/guides/7-linen-bedding-ideas-for-a-luxury-hotel-bedroom.html) | Bedding and sleep | 7 at 40.7 | "hotel bedding ideas" |
| [7 Steps for the Perfect Night Skincare Routine](https://elegantlifeguides.com/guides/7-steps-for-the-perfect-night-skincare-routine.html) | Skin care | 7 at 37.1 | "night skincare routine" |
| [7 Ways to Get Glowing Skin Without Makeup](https://elegantlifeguides.com/guides/7-ways-to-get-glowing-skin-without-makeup.html) | Makeup | 7 at 51.1 | subject: ways to get glowing skin without makeup |
| [7 Ways to Make Your Kitchen Look Expensive](https://elegantlifeguides.com/guides/7-ways-to-make-your-kitchen-look-expensive.html) | Kitchen and dining | 7 at 30.3 | "what makes a kitchen look expensive" |
| [Body Fat Calculator](https://elegantlifeguides.com/calculators/body-fat-calculator.html) | Health calculators | 6 at 39.2 | "neck and waist measurement" |
| [5 Skincare Mistakes That Age Your Skin Faster — and the Fix for Each](https://elegantlifeguides.com/guides/5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each.html) | Skin care | 6 at 42.7 | subject: skincare mistakes that age your skin faster — and the fix for each |

### Day 10: Tue 12 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [6 Red Lipstick Shades for Every Skin Tone](https://elegantlifeguides.com/guides/6-red-lipstick-shades-for-every-skin-tone.html) | Makeup | 6 at 40.5 | subject: red lipstick shades for every skin tone |
| [6 Serum Ingredients That Matter](https://elegantlifeguides.com/guides/6-serum-ingredients-that-matter.html) | Skin care | 6 at 57.3 | "serum ingredients" |
| [Amortization Calculator](https://elegantlifeguides.com/calculators/amortization-calculator.html) | Money calculators | 5 at 71.6 | "amortization calculator" |
| [BMR Calculator](https://elegantlifeguides.com/calculators/bmr-calculator.html) | Health calculators | 5 at 37.8 | "calories burned at rest per hour" |
| [Macro Calculator](https://elegantlifeguides.com/calculators/macro-calculator.html) | Health calculators | 5 at 69.6 | "macro calculator"; "macro calculator online" |
| [7 Ways to Make Your Bathroom Look Expensive](https://elegantlifeguides.com/guides/7-ways-to-make-your-bathroom-look-expensive.html) | Bathroom | 5 at 59.4 | "how to make a bathroom look expensive" |
| [Steps to Distance Calculator](https://elegantlifeguides.com/calculators/steps-to-distance-calculator.html) | Health calculators | 4 at 33 | subject: steps to distance calculator |
| [6 Ways to Style a Crossbody Bag](https://elegantlifeguides.com/guides/6-ways-to-style-a-crossbody-bag.html) | Bags | 4 at 65.3 | "how to style crossbody bags" |
| [7 Steps for a Relaxing Sunday Skincare Reset](https://elegantlifeguides.com/guides/7-steps-for-a-relaxing-sunday-skincare-reset.html) | Skin care | 4 at 41.8 | subject: steps for a relaxing sunday skincare reset |
| [7 Steps to Build a Capsule Wardrobe in a Week](https://elegantlifeguides.com/guides/7-steps-to-build-a-capsule-wardrobe-in-a-week.html) | Clothing | 4 at 40 | "how to build a luxury capsule wardrobe" |

### Day 11: Wed 13 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Auto Loan Calculator](https://elegantlifeguides.com/calculators/auto-loan-calculator.html) | Money calculators | 3 at 5.3 | "loan calculator for auto"; "nerdwallet auto loan calculator" |
| [Conversion Calculator](https://elegantlifeguides.com/calculators/conversion-calculator.html) | Everyday calculators | 3 at 7.7 | subject: conversion calculator |
| [Freelance Rate Calculator](https://elegantlifeguides.com/calculators/freelance-rate-calculator.html) | Money calculators | 3 at 13 | "freelance hourly rate calculator"; "freelance rate calculator" |
| [Road Trip Cost Calculator](https://elegantlifeguides.com/calculators/road-trip-calculator.html) | Everyday calculators | 3 at 41.7 | "road trip budget calculator" |
| [Savings Calculator](https://elegantlifeguides.com/calculators/savings-calculator.html) | Money calculators | 3 at 33 | subject: savings calculator |
| [5 Fashion Myths That Make You Look Older — and the Truth](https://elegantlifeguides.com/guides/5-fashion-myths-that-make-you-look-older-and-the-truth.html) | Clothing | 3 at 43 | subject: fashion myths that make you look older — and the truth |
| [6 Casual Outfits You Will Wear on Repeat](https://elegantlifeguides.com/guides/6-casual-outfits-you-will-wear-on-repeat.html) | Clothing | 3 at 10.3 | subject: casual outfits you will wear on repeat |
| [6 Curbless Walk-in Shower Looks with Frameless Glass](https://elegantlifeguides.com/guides/6-curbless-walk-in-shower-looks-with-frameless-glass.html) | Bathroom | 3 at 30 | subject: curbless walk-in shower looks with frameless glass |
| [6 Dark Academia Outfits Finished with the Right Bag](https://elegantlifeguides.com/guides/6-dark-academia-outfits-finished-with-the-right-bag.html) | Bags | 3 at 8.3 | subject: dark academia outfits finished with the right bag |
| [6 Features of a Perfect Reading Lamp](https://elegantlifeguides.com/guides/6-features-of-a-perfect-reading-lamp.html) | Living room and home | 3 at 36.3 | subject: features of a perfect reading lamp |

### Day 12: Thu 14 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [6 Ways to Stay Connected When You Travel Abroad](https://elegantlifeguides.com/guides/6-ways-to-stay-connected-when-you-travel-abroad.html) | Travel | 3 at 75.7 | subject: ways to stay connected when you travel abroad |
| [7 Bathroom Lighting Tips for a Flattering Glow](https://elegantlifeguides.com/guides/7-bathroom-lighting-tips-for-a-flattering-glow.html) | Bathroom | 3 at 38 | subject: bathroom lighting tips for a flattering glow |
| [7 Bedroom Rules for a Calm Room](https://elegantlifeguides.com/guides/7-bedroom-rules-for-a-calm-room.html) | Bedding and sleep | 3 at 14.3 | subject: bedroom rules for a calm room |
| [7 Foods for Healthy Skin](https://elegantlifeguides.com/guides/7-foods-that-give-you-clear-skin.html) | Food and calories | 3 at 5.7 | subject: foods for healthy skin |
| [7 Tips for Your First Solo Trip Abroad](https://elegantlifeguides.com/guides/7-tips-for-your-first-solo-trip-abroad.html) | Travel | 3 at 70 | subject: tips for your first solo trip abroad |
| [7 Ways to Layer Your Bedding for a Cozy Bedroom](https://elegantlifeguides.com/guides/7-ways-to-layer-your-bedding-for-a-cozy-bedroom.html) | Bedding and sleep | 3 at 8.7 | "how to create a cocooning atmosphere with bed linen?" |
| [7 Ways to Make a Small Bathroom Feel Like a Hotel](https://elegantlifeguides.com/guides/7-ways-to-make-a-small-bathroom-feel-like-a-hotel.html) | Bathroom | 3 at 31.7 | subject: ways to make a small bathroom feel like a hotel |
| [7 Ways to Make a Small Living Room Look Bigger](https://elegantlifeguides.com/guides/7-ways-to-make-a-small-living-room-look-bigger.html) | Living room and home | 3 at 67.7 | subject: ways to make a small living room look bigger |
| [7 Ways to Care for Hair as It Grows](https://elegantlifeguides.com/guides/7-ways-to-make-your-hair-grow-faster.html) | Hair | 3 at 49.3 | subject: ways to care for hair as it grows |
| [7 Ways to Pack for a Chic City Break](https://elegantlifeguides.com/guides/7-ways-to-pack-for-a-chic-city-break.html) | Travel | 3 at 37 | subject: ways to pack for a chic city break |

### Day 13: Fri 15 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Down Payment Calculator](https://elegantlifeguides.com/calculators/down-payment-calculator.html) | Money calculators | 2 at 28.5 | "down payment calculator for home loan" |
| [Investment Calculator](https://elegantlifeguides.com/calculators/investment-calculator.html) | Money calculators | 2 at 47 | "5 year investment calculator"; "investment savings calculator" |
| [Mortgage Payoff Calculator](https://elegantlifeguides.com/calculators/mortgage-payoff-calculator.html) | Money calculators | 2 at 81 | "paying off home loan early calculator"; "save or pay off mortgage calculator" |
| [Salary Calculator](https://elegantlifeguides.com/calculators/salary-calculator.html) | Money calculators | 2 at 15 | subject: salary calculator |
| [7 Affordable Swaps for Glowing Skin](https://elegantlifeguides.com/guides/7-affordable-swaps-for-glowing-skin.html) | Skin care | 2 at 8.5 | subject: affordable swaps for glowing skin |
| [7 Farmhouse and Rattan Vanity Ideas for a Warm Elegant Bathroom](https://elegantlifeguides.com/guides/7-farmhouse-and-rattan-vanity-ideas-for-a-warm-elegant-bathroom.html) | Bathroom | 2 at 6.5 | subject: farmhouse and rattan vanity ideas for a warm elegant bathroom |
| [7 Foundation Shades for Every Skin Tone](https://elegantlifeguides.com/guides/7-foundation-shades-for-every-skin-tone.html) | Makeup | 2 at 21.5 | subject: foundation shades for every skin tone |
| [7 Guest Bedroom Ideas That Feel Like a Hotel](https://elegantlifeguides.com/guides/7-guest-bedroom-ideas-that-feel-like-a-hotel.html) | Bedding and sleep | 2 at 76.5 | subject: guest bedroom ideas that feel like a hotel |
| [7 Hair Washing Mistakes That Damage Your Hair](https://elegantlifeguides.com/guides/7-hair-washing-mistakes-that-damage-your-hair.html) | Hair | 2 at 7 | subject: hair washing mistakes that damage your hair |
| [7 Hotel Room Hacks for a Better Stay](https://elegantlifeguides.com/guides/7-hotel-room-hacks-for-a-better-stay.html) | Travel | 2 at 36.5 | subject: hotel room hacks for a better stay |

### Day 14: Sat 16 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Packing Tips for a Week in Europe](https://elegantlifeguides.com/guides/7-packing-tips-for-a-week-in-europe.html) | Travel | 2 at 55 | subject: packing tips for a week in europe |
| [7 Smart Swaps to Look Expensive on a Budget](https://elegantlifeguides.com/guides/7-smart-swaps-to-look-expensive-on-a-budget.html) | Clothing | 2 at 15.5 | subject: smart swaps to look expensive on a budget |
| [7 Ways to Style a Tote Bag for Work](https://elegantlifeguides.com/guides/7-ways-to-style-a-tote-bag-for-work.html) | Bags | 2 at 8 | subject: ways to style a tote bag for work |
| [7 Ways to Wear a Silk Scarf](https://elegantlifeguides.com/guides/7-ways-to-wear-a-silk-scarf.html) | Clothing | 2 at 54 | "how to wear a silk scarf" |
| [Cheap vs Expensive Mascara — Which One Wins?](https://elegantlifeguides.com/guides/cheap-vs-expensive-mascara-which-one-wins.html) | Makeup | 2 at 7.5 | subject: cheap vs expensive mascara — which one wins? |
| [Heels vs Flats for a Wedding — Which One Wins?](https://elegantlifeguides.com/guides/heels-vs-flats-for-a-wedding-which-one-wins.html) | Clothing | 2 at 23.5 | subject: heels vs flats for a wedding — which one wins? |
| [TDEE explained in plain words](https://elegantlifeguides.com/wellness/tdee-explained.html) | Food and calories | 2 at 50 | subject: tdee explained in plain words |
| [Brick Calculator](https://elegantlifeguides.com/calculators/brick-calculator.html) | Home and DIY calculators | 1 at 77 | "brick calculation for wall" |
| [Credit Card Payoff Calculator](https://elegantlifeguides.com/calculators/credit-card-payoff-calculator.html) | Money calculators | 1 at 9 | "elegant payoff" |
| [Density Calculator](https://elegantlifeguides.com/calculators/density-calculator.html) | Maths calculators | 1 at 9 | "elegant density" |

**Check day:** read Search Console and fill in the results table. Make the day 14 decision.

### Day 15: Sun 17 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Electricity Cost Calculator](https://elegantlifeguides.com/calculators/electricity-cost-calculator.html) | Everyday calculators | 1 at 11 | subject: electricity cost calculator |
| [GPA Calculator](https://elegantlifeguides.com/calculators/gpa-calculator.html) | Everyday calculators | 1 at 12 | subject: gpa calculator |
| [Mortgage Calculator](https://elegantlifeguides.com/calculators/mortgage-calculator.html) | Money calculators | 1 at 10 | "mortgage calculator" |
| [Pace Calculator](https://elegantlifeguides.com/calculators/pace-calculator.html) | Health calculators | 1 at 44 | subject: pace calculator |
| [Percentage Calculator](https://elegantlifeguides.com/calculators/percentage-calculator.html) | Maths calculators | 1 at 10 | subject: percentage calculator |
| [Scientific Notation Calculator](https://elegantlifeguides.com/calculators/scientific-notation-calculator.html) | Maths calculators | 1 at 69 | subject: scientific notation calculator |
| [Speed Converter](https://elegantlifeguides.com/calculators/speed-converter.html) | Everyday calculators | 1 at 10 | subject: speed converter |
| [6 Bow Bag Outfits for Cute Everyday Looks](https://elegantlifeguides.com/guides/6-bow-bag-outfits-for-cute-everyday-looks.html) | Bags | 1 at 10 | subject: bow bag outfits for cute everyday looks |
| [6 Double Vanity Ideas for a Shared Bathroom](https://elegantlifeguides.com/guides/6-double-vanity-ideas-for-a-shared-bathroom.html) | Bathroom | 1 at 7 | subject: double vanity ideas for a shared bathroom |
| [6 Freestanding Tub Ideas for a Spa Feel](https://elegantlifeguides.com/guides/6-freestanding-tub-ideas-for-a-spa-feel.html) | Bathroom | 1 at 11 | subject: freestanding tub ideas for a spa feel |

### Day 16: Mon 18 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [6 Reasons Bamboo Sheets Feel So Soft](https://elegantlifeguides.com/guides/6-reasons-bamboo-sheets-feel-so-soft.html) | Bedding and sleep | 1 at 11 | subject: reasons bamboo sheets feel so soft |
| [6 Sheet Fabrics to Know for Better Sleep](https://elegantlifeguides.com/guides/6-sheet-fabrics-to-know-for-better-sleep.html) | Bedding and sleep | 1 at 23 | subject: sheet fabrics to know for better sleep |
| [6 Small Bag Outfits for a Night Out](https://elegantlifeguides.com/guides/6-small-bag-outfits-for-a-night-out.html) | Bags | 1 at 49 | subject: small bag outfits for a night out |
| [6 Ways to Add Warmth to a White Bathroom](https://elegantlifeguides.com/guides/6-ways-to-add-warmth-to-a-white-bathroom.html) | Bathroom | 1 at 7 | subject: ways to add warmth to a white bathroom |
| [6 Ways to Make a Cozy Winter Bed](https://elegantlifeguides.com/guides/6-ways-to-make-a-cozy-winter-bed.html) | Bedding and sleep | 1 at 5 | subject: ways to make a cozy winter bed |
| [7 Coat Styles for Every Winter](https://elegantlifeguides.com/guides/7-coat-styles-for-every-winter.html) | Clothing | 1 at 12 | subject: coat styles for every winter |
| [7 Details of a Cozy Reading Nook](https://elegantlifeguides.com/guides/7-details-of-a-cozy-reading-nook.html) | Living room and home | 1 at 13 | subject: details of a cozy reading nook |
| [7 Details of a Perfect Dining Table](https://elegantlifeguides.com/guides/7-details-of-a-perfect-dining-table.html) | Kitchen and dining | 1 at 47 | subject: details of a perfect dining table |
| [7 Drugstore Beauty Finds That Look Luxe](https://elegantlifeguides.com/guides/7-drugstore-beauty-finds-that-look-luxe.html) | Skin care | 1 at 12 | subject: drugstore beauty finds that look luxe |
| [7 Elegant Work Totes for the Office](https://elegantlifeguides.com/guides/7-elegant-work-totes-for-the-office.html) | Bags | 1 at 25 | subject: elegant work totes for the office |

### Day 17: Tue 19 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Evening Clutch Ideas for Holiday Parties](https://elegantlifeguides.com/guides/7-evening-clutch-ideas-for-holiday-parties.html) | Bags | 1 at 11 | subject: evening clutch ideas for holiday parties |
| [7 Hair Rules for Healthy Hair](https://elegantlifeguides.com/guides/7-hair-rules-for-healthy-hair.html) | Hair | 1 at 10 | subject: hair rules for healthy hair |
| [7 Lighted Mirror Cabinet Ideas for a Luxe Bathroom](https://elegantlifeguides.com/guides/7-lighted-mirror-cabinet-ideas-for-a-luxe-bathroom.html) | Bathroom | 1 at 92 | subject: lighted mirror cabinet ideas for a luxe bathroom |
| [7 Living Room Mistakes That Make It Look Smaller](https://elegantlifeguides.com/guides/7-living-room-mistakes-that-make-it-look-smaller.html) | Living room and home | 1 at 11 | subject: living room mistakes that make it look smaller |
| [7 Living Room Upgrades From Cheap to Luxe](https://elegantlifeguides.com/guides/7-living-room-upgrades-from-cheap-to-luxe.html) | Living room and home | 1 at 19 | subject: living room upgrades from cheap to luxe |
| [7 Packing Tips for a Beach Holiday](https://elegantlifeguides.com/guides/7-packing-tips-for-a-beach-holiday.html) | Travel | 1 at 95 | subject: packing tips for a beach holiday |
| [7 Skincare Mistakes That Cause Breakouts](https://elegantlifeguides.com/guides/7-skincare-mistakes-that-cause-breakouts.html) | Skin care | 1 at 9 | subject: skincare mistakes that cause breakouts |
| [7 Skincare Mistakes That Dry Out Your Skin](https://elegantlifeguides.com/guides/7-skincare-mistakes-that-dry-out-your-skin.html) | Skin care | 1 at 5 | subject: skincare mistakes that dry out your skin |
| [7 Skincare Rules for Healthy Skin](https://elegantlifeguides.com/guides/7-skincare-rules-for-healthy-skin.html) | Skin care | 1 at 98 | subject: skincare rules for healthy skin |
| [7 Things to Check Before Buying a Sofa](https://elegantlifeguides.com/guides/7-things-to-check-before-buying-a-sofa.html) | Living room and home | 1 at 11 | subject: things to check before buying a sofa |

### Day 18: Wed 20 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Things to Do Before an International Trip](https://elegantlifeguides.com/guides/7-things-to-do-before-an-international-trip.html) | Travel | 1 at 91 | subject: things to do before an international trip |
| [7 Vintage-style Vegan Leather Bags That Look Timeless](https://elegantlifeguides.com/guides/7-vintage-style-vegan-leather-bags-that-look-timeless.html) | Bags | 1 at 4 | subject: vintage-style vegan leather bags that look timeless |
| [7 Ways a Floating Vanity Makes a Small Bathroom Feel Bigger](https://elegantlifeguides.com/guides/7-ways-a-floating-vanity-makes-a-small-bathroom-feel-bigger.html) | Bathroom | 1 at 17 | subject: ways a floating vanity makes a small bathroom feel bigger |
| [7 Ways to Light a Living Room Like a Designer](https://elegantlifeguides.com/guides/7-ways-to-light-a-living-room-like-a-designer.html) | Living room and home | 1 at 55 | subject: ways to light a living room like a designer |
| [7 Ways to Style a Bookshelf That Looks Curated](https://elegantlifeguides.com/guides/7-ways-to-style-a-bookshelf-that-looks-curated.html) | Living room and home | 1 at 16 | subject: ways to style a bookshelf that looks curated |
| [7 Ways to Style Wide Leg Trousers](https://elegantlifeguides.com/guides/7-ways-to-style-wide-leg-trousers.html) | Clothing | 1 at 1 | subject: ways to style wide leg trousers |
| [7 Ways to Use a Jade Roller](https://elegantlifeguides.com/guides/7-ways-to-use-a-jade-roller.html) | Skin care | 1 at 7 | subject: ways to use a jade roller |
| [Cream Blush vs Powder Blush — Which One Wins?](https://elegantlifeguides.com/guides/cream-blush-vs-powder-blush-which-one-wins.html) | Makeup | 1 at 67 | subject: cream blush vs powder blush — which one wins? |
| [Gel vs Regular Nail Polish — Which One Wins?](https://elegantlifeguides.com/guides/gel-vs-regular-nail-polish-which-one-wins.html) | Nails | 1 at 10 | subject: gel vs regular nail polish — which one wins? |
| [Gold vs Silver Jewellery — Which One Wins?](https://elegantlifeguides.com/guides/gold-vs-silver-jewellery-which-one-wins.html) | Jewellery | 1 at 19 | subject: gold vs silver jewellery — which one wins? |

### Day 19: Thu 21 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Which Bedroom Colour Would You Choose: 1, 2, Or 3?](https://elegantlifeguides.com/guides/which-bedroom-colour-would-you-choose-1-2-or-3.html) | Bedding and sleep | 1 at 66 | subject: which bedroom colour would you choose: 1, 2, or 3? |
| [5 Bedroom Mistakes That Ruin Your Sleep Space](https://elegantlifeguides.com/guides/5-bedroom-mistakes-that-ruin-your-sleep-space.html) | Bedding and sleep | none | subject: bedroom mistakes that ruin your sleep space |
| [6 Bedding Colours That Make a Bedroom Feel Calm](https://elegantlifeguides.com/guides/6-bedding-colours-that-make-a-bedroom-feel-calm.html) | Bedding and sleep | none | subject: bedding colours that make a bedroom feel calm |
| [7 Ways to Keep White Bedding Bright](https://elegantlifeguides.com/guides/7-ways-to-keep-white-bedding-bright.html) | Bedding and sleep | none | subject: ways to keep white bedding bright |
| [7 Ways to Sleep Cooler on Hot Nights](https://elegantlifeguides.com/guides/7-ways-to-sleep-cooler-on-hot-nights.html) | Bedding and sleep | none | subject: ways to sleep cooler on hot nights |
| [7 Ways to Style a Bedroom for Better Sleep](https://elegantlifeguides.com/guides/7-ways-to-style-a-bedroom-for-better-sleep.html) | Bedding and sleep | none | subject: ways to style a bedroom for better sleep |
| [7 Ways to Style a Small Bedroom](https://elegantlifeguides.com/guides/7-ways-to-style-a-small-bedroom.html) | Bedding and sleep | none | subject: ways to style a small bedroom |
| [Bedding ideas: colours, sizes and layers](https://elegantlifeguides.com/topics/bedding-ideas.html) | Bedding and sleep | none | subject: bedding ideas: colours, sizes and layers |
| [7 Entryway Decor Ideas for a Great First Impression](https://elegantlifeguides.com/guides/7-entryway-decor-ideas-for-a-great-first-impression.html) | Living room and home | none | subject: entryway decor ideas for a great first impression |
| [7 Steps for a Calm Living Room Day](https://elegantlifeguides.com/guides/7-steps-for-a-calm-living-room-day.html) | Living room and home | none | subject: steps for a calm living room day |

### Day 20: Fri 22 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [7 Steps to Refresh Your Home for the Weekend](https://elegantlifeguides.com/guides/7-steps-to-refresh-your-home-for-the-weekend.html) | Living room and home | none | subject: steps to refresh your home for the weekend |
| [7 Ways to Style a Small Balcony](https://elegantlifeguides.com/guides/7-ways-to-style-a-small-balcony.html) | Living room and home | none | subject: ways to style a small balcony |
| [8 Small Living Room Ideas That Feel Bigger](https://elegantlifeguides.com/guides/8-small-living-room-ideas-that-feel-bigger.html) | Living room and home | none | subject: small living room ideas that feel bigger |
| [Living Room Wall Art Ideas With Large Abstract Art Over a Curved Sofa](https://elegantlifeguides.com/guides/living-room-wall-art-ideas-large-abstract-art.html) | Living room and home | none | subject: living room wall art ideas with large abstract art over a curved sofa |
| [DIY home decor ideas for beginners](https://elegantlifeguides.com/topics/diy-home-decor-ideas.html) | Living room and home | none | subject: diy home decor ideas for beginners |
| [Home decor ideas for every room](https://elegantlifeguides.com/topics/home-decor-ideas.html) | Living room and home | none | subject: home decor ideas for every room |
| [6 Kitchen Ideas That Refresh Your Space](https://elegantlifeguides.com/guides/6-kitchen-ideas-that-refresh-your-space.html) | Kitchen and dining | none | subject: kitchen ideas that refresh your space |
| [7 Kitchen Rules for a Calm Kitchen](https://elegantlifeguides.com/guides/7-kitchen-rules-for-a-calm-kitchen.html) | Kitchen and dining | none | subject: kitchen rules for a calm kitchen |
| [7 Ways to Style a Dining Table Daily](https://elegantlifeguides.com/guides/7-ways-to-style-a-dining-table-daily.html) | Kitchen and dining | none | subject: ways to style a dining table daily |
| [Open Shelves vs Closed Cabinets — Which One Wins?](https://elegantlifeguides.com/guides/open-shelves-vs-closed-cabinets-which-one-wins.html) | Kitchen and dining | none | subject: open shelves vs closed cabinets — which one wins? |

### Day 21: Sat 23 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Rattan Pendant Light for Dining Room With Warm Brass and Texture](https://elegantlifeguides.com/guides/rattan-pendant-light-for-dining-room.html) | Kitchen and dining | none | subject: rattan pendant light for dining room with warm brass and texture |
| [Which Luxury Kitchen Would You Choose?](https://elegantlifeguides.com/guides/which-luxury-kitchen-would-you-choose.html) | Kitchen and dining | none | subject: which luxury kitchen would you choose? |
| [Kitchen decor ideas that stay practical](https://elegantlifeguides.com/topics/kitchen-decor-ideas.html) | Kitchen and dining | none | subject: kitchen decor ideas that stay practical |
| [6 Small Bathroom Ideas That Save Space and Look Luxe](https://elegantlifeguides.com/guides/6-small-bathroom-ideas-that-save-space-and-look-luxe.html) | Bathroom | none | subject: small bathroom ideas that save space and look luxe |
| [7 Bathroom Storage Ideas That Hide Clutter](https://elegantlifeguides.com/guides/7-bathroom-storage-ideas-that-hide-clutter.html) | Bathroom | none | subject: bathroom storage ideas that hide clutter |
| [7 Calm Touches for a Spa Bathroom at Home](https://elegantlifeguides.com/guides/7-calm-touches-for-a-spa-bathroom-at-home.html) | Bathroom | none | subject: calm touches for a spa bathroom at home |
| [7 Smart Ways to Add a Basement Bathroom Anywhere](https://elegantlifeguides.com/guides/7-smart-ways-to-add-a-basement-bathroom-anywhere.html) | Bathroom | none | subject: smart ways to add a basement bathroom anywhere |
| [7 Ways to Update a Rental Bathroom Without Renovating](https://elegantlifeguides.com/guides/7-ways-to-update-a-rental-bathroom-without-renovating.html) | Bathroom | none | subject: ways to update a rental bathroom without renovating |
| [Blind Size Calculator](https://elegantlifeguides.com/calculators/blind-size-calculator.html) | Home and DIY calculators | none | subject: blind size calculator |
| [Concrete Calculator](https://elegantlifeguides.com/calculators/concrete-calculator.html) | Home and DIY calculators | none | subject: concrete calculator |

**Check day:** read Search Console and fill in the results table.

### Day 22: Sun 24 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Decking Calculator](https://elegantlifeguides.com/calculators/decking-calculator.html) | Home and DIY calculators | none | subject: decking calculator |
| [Fence Calculator](https://elegantlifeguides.com/calculators/fence-calculator.html) | Home and DIY calculators | none | subject: fence calculator |
| [Flooring Calculator](https://elegantlifeguides.com/calculators/flooring-calculator.html) | Home and DIY calculators | none | subject: flooring calculator |
| [Gravel Calculator](https://elegantlifeguides.com/calculators/gravel-calculator.html) | Home and DIY calculators | none | subject: gravel calculator |
| [Paver Calculator](https://elegantlifeguides.com/calculators/paver-calculator.html) | Home and DIY calculators | none | subject: paver calculator |
| [Picture Hanging Height Calculator](https://elegantlifeguides.com/calculators/picture-hanging-calculator.html) | Home and DIY calculators | none | subject: picture hanging height calculator |
| [Plasterboard Calculator](https://elegantlifeguides.com/calculators/plasterboard-calculator.html) | Home and DIY calculators | none | subject: plasterboard calculator |
| [Pool Volume Calculator](https://elegantlifeguides.com/calculators/pool-volume-calculator.html) | Home and DIY calculators | none | subject: pool volume calculator |
| [Roofing Calculator](https://elegantlifeguides.com/calculators/roofing-calculator.html) | Home and DIY calculators | none | subject: roofing calculator |
| [Skirting Board Calculator](https://elegantlifeguides.com/calculators/skirting-calculator.html) | Home and DIY calculators | none | subject: skirting board calculator |

### Day 23: Mon 25 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Soil Calculator](https://elegantlifeguides.com/calculators/soil-calculator.html) | Home and DIY calculators | none | subject: soil calculator |
| [Square Footage Calculator](https://elegantlifeguides.com/calculators/square-footage-calculator.html) | Home and DIY calculators | none | subject: square footage calculator |
| [5 Styling Mistakes That Age Your Outfit](https://elegantlifeguides.com/guides/5-styling-mistakes-that-age-your-outfit.html) | Clothing | none | subject: styling mistakes that age your outfit |
| [7 Ways to Style a Linen Dress](https://elegantlifeguides.com/guides/7-ways-to-style-a-linen-dress.html) | Clothing | none | subject: ways to style a linen dress |
| [Comfortable Walking Shoes for Dresses and Everyday Outfits](https://elegantlifeguides.com/guides/comfortable-walking-shoes-for-dresses.html) | Clothing | none | subject: comfortable walking shoes for dresses and everyday outfits |
| [Outfit Ideas for Women With Glasses: Cat-Eye, Round and Bold Frames](https://elegantlifeguides.com/guides/outfit-ideas-for-women-with-glasses.html) | Clothing | none | subject: outfit ideas for women with glasses: cat-eye, round and bold frames |
| [Elegant outfit ideas: basics, layers, bags and travel](https://elegantlifeguides.com/topics/fashion-style.html) | Clothing | none | subject: elegant outfit ideas: basics, layers, bags and travel |
| [7 Bags Every Elegant Wardrobe Needs](https://elegantlifeguides.com/guides/7-bags-every-elegant-wardrobe-needs.html) | Bags | none | subject: bags every elegant wardrobe needs |
| [7 Easy Straw Bag Looks for Spring](https://elegantlifeguides.com/guides/7-easy-straw-bag-looks-for-spring.html) | Bags | none | subject: easy straw bag looks for spring |
| [7 Ways to Keep Your Handbag Looking New](https://elegantlifeguides.com/guides/7-ways-to-keep-your-handbag-looking-new.html) | Bags | none | subject: ways to keep your handbag looking new |

### Day 24: Tue 26 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Handbag outfit ideas](https://elegantlifeguides.com/topics/handbag-outfit-ideas.html) | Bags | none | subject: handbag outfit ideas |
| [Earring Stack Ideas Whole Ear With Gold and Silver Hoops](https://elegantlifeguides.com/guides/earring-stack-ideas-whole-ear.html) | Jewellery | none | subject: earring stack ideas whole ear with gold and silver hoops |
| [Jewellery ideas for outfits, gifts and beginners](https://elegantlifeguides.com/topics/jewellery-ideas.html) | Jewellery | none | subject: jewellery ideas for outfits, gifts and beginners |
| [6 Steps for a 10 Minute Morning Beauty Routine](https://elegantlifeguides.com/guides/6-steps-for-a-10-minute-morning-beauty-routine.html) | Skin care | none | subject: steps for a 10 minute morning beauty routine |
| [Aloe Vera Gel Skincare Routine, How to Layer It](https://elegantlifeguides.com/guides/aloe-vera-gel-skincare-routine.html) | Skin care | none | subject: aloe vera gel skincare routine, how to layer it |
| [Self Care Rituals, a Cooling Daily Reset for Hot Days](https://elegantlifeguides.com/guides/self-care-rituals-cooling-daily-reset.html) | Skin care | none | subject: self care rituals, a cooling daily reset for hot days |
| [6 Hair Color Ideas for Brunettes](https://elegantlifeguides.com/guides/6-hair-color-ideas-for-brunettes.html) | Hair | none | subject: hair color ideas for brunettes |
| [7 Ways to Style Curly Hair](https://elegantlifeguides.com/guides/7-ways-to-style-curly-hair.html) | Hair | none | subject: ways to style curly hair |
| [French Twist Hairstyle Tutorial for Summer Hair](https://elegantlifeguides.com/guides/french-twist-hairstyle-tutorial.html) | Hair | none | subject: french twist hairstyle tutorial for summer hair |
| [How to Use Hair Texture Spray for Mens Hair Styling](https://elegantlifeguides.com/guides/how-to-use-hair-texture-spray-for-men.html) | Hair | none | subject: how to use hair texture spray for mens hair styling |

### Day 25: Wed 27 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Keratin Hair Mask Treatment at Home for a Smooth Glossy Finish](https://elegantlifeguides.com/guides/keratin-hair-mask-at-home.html) | Hair | none | subject: keratin hair mask treatment at home for a smooth glossy finish |
| [Low Ponytail Hairstyles, How to Do a Sleek Low Pony](https://elegantlifeguides.com/guides/low-ponytail-hairstyles-how-to.html) | Hair | none | subject: low ponytail hairstyles, how to do a sleek low pony |
| [Messy Bun Hairstyles for Long Hair, a Simple Tutorial](https://elegantlifeguides.com/guides/messy-bun-hairstyles-for-long-hair.html) | Hair | none | subject: messy bun hairstyles for long hair, a simple tutorial |
| [Hair care tips for every hair type](https://elegantlifeguides.com/topics/hair-care-tips.html) | Hair | none | subject: hair care tips for every hair type |
| [7 Steps to Shape a Perfect Brow](https://elegantlifeguides.com/guides/7-steps-to-shape-a-perfect-brow.html) | Makeup | none | subject: steps to shape a perfect brow |
| [7 Ways to Make Your Lipstick Last All Day](https://elegantlifeguides.com/guides/7-ways-to-make-your-lipstick-last-all-day.html) | Makeup | none | subject: ways to make your lipstick last all day |
| [Glossy Lip Looks for Fresh Summer Shine](https://elegantlifeguides.com/guides/glossy-lip-looks-for-fresh-summer-shine.html) | Makeup | none | subject: glossy lip looks for fresh summer shine |
| [Shimmer Eyeshadow Looks Step by Step for Golden Summer Evenings](https://elegantlifeguides.com/guides/shimmer-eyeshadow-looks-for-golden-summer-evenings.html) | Makeup | none | subject: shimmer eyeshadow looks step by step for golden summer evenings |
| [Sweat Proof Makeup Products and a Summer Routine That Helps Makeup Last](https://elegantlifeguides.com/guides/sweat-proof-makeup-products-summer-routine.html) | Makeup | none | subject: sweat proof makeup products and a summer routine that helps makeup last |
| [Tinted Brow Styling Gel, How to Use It Without Stiff Brows](https://elegantlifeguides.com/guides/tinted-brow-styling-gel-how-to-use.html) | Makeup | none | subject: tinted brow styling gel, how to use it without stiff brows |

### Day 26: Thu 28 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Makeup ideas for beginners and events](https://elegantlifeguides.com/topics/makeup-ideas.html) | Makeup | none | subject: makeup ideas for beginners and events |
| [7 Nail Shapes for Every Hand](https://elegantlifeguides.com/guides/7-nail-shapes-for-every-hand.html) | Nails | none | subject: nail shapes for every hand |
| [Nail art ideas: easy designs for every season](https://elegantlifeguides.com/topics/nail-art-ideas.html) | Nails | none | subject: nail art ideas: easy designs for every season |
| [7 Ways to Make Your Perfume Last All Day](https://elegantlifeguides.com/guides/7-ways-to-make-your-perfume-last-all-day.html) | Perfume | none | subject: ways to make your perfume last all day |
| [Healthy food ideas for skin and hair](https://elegantlifeguides.com/topics/healthy-food-for-glowing-skin.html) | Food and calories | none | subject: healthy food ideas for skin and hair |
| [6 Travel Skincare Tips for Long Flights](https://elegantlifeguides.com/guides/6-travel-skincare-tips-for-long-flights.html) | Travel | none | subject: travel skincare tips for long flights |
| [7 Carry-on Essentials for Stress-free Flights](https://elegantlifeguides.com/guides/7-carry-on-essentials-for-stress-free-flights.html) | Travel | none | subject: carry-on essentials for stress-free flights |
| [Packing tips and airport outfits](https://elegantlifeguides.com/topics/travel-packing-tips.html) | Travel | none | subject: packing tips and airport outfits |
| [6 Christmas Nail Ideas for the Holidays](https://elegantlifeguides.com/guides/6-christmas-nail-ideas-for-the-holidays.html) | Christmas | none | subject: christmas nail ideas for the holidays |
| [Christmas DIY Decorations for an Australian Summer](https://elegantlifeguides.com/guides/christmas-diy-decorations.html) | Christmas | none | subject: christmas diy decorations for an australian summer |

### Day 27: Fri 29 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Christmas decor ideas for indoors and out](https://elegantlifeguides.com/topics/christmas-decor-ideas.html) | Christmas | none | subject: christmas decor ideas for indoors and out |
| [How to choose an online interior design course](https://elegantlifeguides.com/topics/interior-design-course-guide.html) | Courses | none | subject: how to choose an online interior design course |
| [Hunting clothing: how to choose layers](https://elegantlifeguides.com/topics/hunting-clothing-guide.html) | Outdoor clothing | none | subject: hunting clothing: how to choose layers |
| [Area Converter](https://elegantlifeguides.com/calculators/area-converter.html) | Everyday calculators | none | subject: area converter |
| [Business Days Calculator](https://elegantlifeguides.com/calculators/business-days-calculator.html) | Everyday calculators | none | subject: business days calculator |
| [CM to Feet and Inches Converter](https://elegantlifeguides.com/calculators/cm-to-feet-converter.html) | Everyday calculators | none | subject: cm to feet and inches converter |
| [Cooking Measurement Converter](https://elegantlifeguides.com/calculators/cooking-converter-calculator.html) | Everyday calculators | none | subject: cooking measurement converter |
| [Countdown Calculator](https://elegantlifeguides.com/calculators/countdown-calculator.html) | Everyday calculators | none | subject: countdown calculator |
| [Data Storage Converter](https://elegantlifeguides.com/calculators/data-storage-converter.html) | Everyday calculators | none | subject: data storage converter |
| [Download Time Calculator](https://elegantlifeguides.com/calculators/download-time-calculator.html) | Everyday calculators | none | subject: download time calculator |

### Day 28: Sat 30 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [EV Charging Cost Calculator](https://elegantlifeguides.com/calculators/ev-charging-cost-calculator.html) | Everyday calculators | none | subject: ev charging cost calculator |
| [Fuel Consumption Calculator](https://elegantlifeguides.com/calculators/fuel-consumption-calculator.html) | Everyday calculators | none | subject: fuel consumption calculator |
| [Hours Calculator](https://elegantlifeguides.com/calculators/hours-calculator.html) | Everyday calculators | none | subject: hours calculator |
| [Kg to Stone and Pounds Converter](https://elegantlifeguides.com/calculators/kg-to-stone-converter.html) | Everyday calculators | none | subject: kg to stone and pounds converter |
| [Length Converter](https://elegantlifeguides.com/calculators/length-converter.html) | Everyday calculators | none | subject: length converter |
| [Ohm's Law Calculator](https://elegantlifeguides.com/calculators/ohms-law-calculator.html) | Everyday calculators | none | subject: ohm's law calculator |
| [Password Generator](https://elegantlifeguides.com/calculators/password-generator.html) | Everyday calculators | none | subject: password generator |
| [Recipe Scaler Calculator](https://elegantlifeguides.com/calculators/recipe-scaler-calculator.html) | Everyday calculators | none | subject: recipe scaler calculator |
| [Split Bill Calculator](https://elegantlifeguides.com/calculators/split-bill-calculator.html) | Everyday calculators | none | subject: split bill calculator |
| [Subnet Calculator](https://elegantlifeguides.com/calculators/subnet-calculator.html) | Everyday calculators | none | subject: subnet calculator |

**Check day:** read Search Console and fill in the results table.

### Day 29: Sun 31 Jan

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Temperature Converter](https://elegantlifeguides.com/calculators/temperature-converter.html) | Everyday calculators | none | subject: temperature converter |
| [Time Calculator](https://elegantlifeguides.com/calculators/time-calculator.html) | Everyday calculators | none | subject: time calculator |
| [Time Card Calculator](https://elegantlifeguides.com/calculators/time-card-calculator.html) | Everyday calculators | none | subject: time card calculator |
| [Time Zone Converter](https://elegantlifeguides.com/calculators/time-zone-converter.html) | Everyday calculators | none | subject: time zone converter |
| [Unit Price Calculator](https://elegantlifeguides.com/calculators/unit-price-calculator.html) | Everyday calculators | none | subject: unit price calculator |
| [Volume Converter](https://elegantlifeguides.com/calculators/volume-converter.html) | Everyday calculators | none | subject: volume converter |
| [Week Number Calculator](https://elegantlifeguides.com/calculators/week-number-calculator.html) | Everyday calculators | none | subject: week number calculator |
| [Weight Converter](https://elegantlifeguides.com/calculators/weight-converter.html) | Everyday calculators | none | subject: weight converter |
| [Ad Metrics Calculator](https://elegantlifeguides.com/calculators/ad-metrics-calculator.html) | Money calculators | none | subject: ad metrics calculator |
| [Break Even Calculator](https://elegantlifeguides.com/calculators/break-even-calculator.html) | Money calculators | none | subject: break even calculator |

### Day 30: Mon 1 Feb

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Budget Calculator](https://elegantlifeguides.com/calculators/budget-calculator.html) | Money calculators | none | subject: budget calculator |
| [Commission Calculator](https://elegantlifeguides.com/calculators/commission-calculator.html) | Money calculators | none | subject: commission calculator |
| [Compound Interest Calculator](https://elegantlifeguides.com/calculators/compound-interest-calculator.html) | Money calculators | none | subject: compound interest calculator |
| [Debt Payoff Calculator](https://elegantlifeguides.com/calculators/debt-payoff-calculator.html) | Money calculators | none | subject: debt payoff calculator |
| [Debt to Income Ratio Calculator](https://elegantlifeguides.com/calculators/debt-to-income-calculator.html) | Money calculators | none | subject: debt to income ratio calculator |
| [Depreciation Calculator](https://elegantlifeguides.com/calculators/depreciation-calculator.html) | Money calculators | none | subject: depreciation calculator |
| [Discount Calculator](https://elegantlifeguides.com/calculators/discount-calculator.html) | Money calculators | none | subject: discount calculator |
| [Extra Repayment Calculator](https://elegantlifeguides.com/calculators/extra-repayment-calculator.html) | Money calculators | none | subject: extra repayment calculator |
| [Finance Calculator](https://elegantlifeguides.com/calculators/finance-calculator.html) | Money calculators | none | subject: finance calculator |
| [GST Calculator](https://elegantlifeguides.com/calculators/gst-calculator.html) | Money calculators | none | subject: gst calculator |

### Day 31: Tue 2 Feb

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Inflation Calculator](https://elegantlifeguides.com/calculators/inflation-calculator.html) | Money calculators | none | subject: inflation calculator |
| [Interest Calculator](https://elegantlifeguides.com/calculators/interest-calculator.html) | Money calculators | none | subject: interest calculator |
| [Interest Rate Calculator](https://elegantlifeguides.com/calculators/interest-rate-calculator.html) | Money calculators | none | subject: interest rate calculator |
| [Margin Calculator](https://elegantlifeguides.com/calculators/margin-calculator.html) | Money calculators | none | subject: margin calculator |
| [Net Worth Calculator](https://elegantlifeguides.com/calculators/net-worth-calculator.html) | Money calculators | none | subject: net worth calculator |
| [Overtime Pay Calculator](https://elegantlifeguides.com/calculators/overtime-calculator.html) | Money calculators | none | subject: overtime pay calculator |
| [Payback Period Calculator](https://elegantlifeguides.com/calculators/payback-period-calculator.html) | Money calculators | none | subject: payback period calculator |
| [Present Value Calculator](https://elegantlifeguides.com/calculators/present-value-calculator.html) | Money calculators | none | subject: present value calculator |
| [Refinance Calculator](https://elegantlifeguides.com/calculators/refinance-calculator.html) | Money calculators | none | subject: refinance calculator |
| [ROI Calculator](https://elegantlifeguides.com/calculators/roi-calculator.html) | Money calculators | none | subject: roi calculator |

### Day 32: Wed 3 Feb

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Tip Calculator](https://elegantlifeguides.com/calculators/tip-calculator.html) | Money calculators | none | subject: tip calculator |
| [Calories Burned Calculator](https://elegantlifeguides.com/calculators/calories-burned-calculator.html) | Health calculators | none | subject: calories burned calculator |
| [Lean Body Mass Calculator](https://elegantlifeguides.com/calculators/lean-body-mass-calculator.html) | Health calculators | none | subject: lean body mass calculator |
| [One Rep Max Calculator](https://elegantlifeguides.com/calculators/one-rep-max-calculator.html) | Health calculators | none | subject: one rep max calculator |
| [Ovulation Calculator](https://elegantlifeguides.com/calculators/ovulation-calculator.html) | Health calculators | none | subject: ovulation calculator |
| [Pregnancy Calculator](https://elegantlifeguides.com/calculators/pregnancy-calculator.html) | Health calculators | none | subject: pregnancy calculator |
| [Protein Calculator](https://elegantlifeguides.com/calculators/protein-calculator.html) | Health calculators | none | subject: protein calculator |
| [Race Time Predictor](https://elegantlifeguides.com/calculators/race-time-calculator.html) | Health calculators | none | subject: race time predictor |
| [Target Heart Rate Calculator](https://elegantlifeguides.com/calculators/target-heart-rate-calculator.html) | Health calculators | none | subject: target heart rate calculator |
| [TDEE Calculator](https://elegantlifeguides.com/calculators/tdee-calculator.html) | Health calculators | none | subject: tdee calculator |

### Day 33: Thu 4 Feb

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Waist to Height Ratio Calculator](https://elegantlifeguides.com/calculators/waist-to-height-ratio-calculator.html) | Health calculators | none | subject: waist to height ratio calculator |
| [Waist to Hip Ratio Calculator](https://elegantlifeguides.com/calculators/waist-to-hip-ratio-calculator.html) | Health calculators | none | subject: waist to hip ratio calculator |
| [Area Calculator](https://elegantlifeguides.com/calculators/area-calculator.html) | Maths calculators | none | subject: area calculator |
| [Average Calculator](https://elegantlifeguides.com/calculators/average-calculator.html) | Maths calculators | none | subject: average calculator |
| [Circle Calculator](https://elegantlifeguides.com/calculators/circle-calculator.html) | Maths calculators | none | subject: circle calculator |
| [Exponent Calculator](https://elegantlifeguides.com/calculators/exponent-calculator.html) | Maths calculators | none | subject: exponent calculator |
| [Factor Calculator](https://elegantlifeguides.com/calculators/factor-calculator.html) | Maths calculators | none | subject: factor calculator |
| [LCM and GCF Calculator](https://elegantlifeguides.com/calculators/lcm-gcf-calculator.html) | Maths calculators | none | subject: lcm and gcf calculator |
| [Logarithm Calculator](https://elegantlifeguides.com/calculators/logarithm-calculator.html) | Maths calculators | none | subject: logarithm calculator |
| [Long Division Calculator](https://elegantlifeguides.com/calculators/long-division-calculator.html) | Maths calculators | none | subject: long division calculator |

### Day 34: Fri 5 Feb

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Percent Error Calculator](https://elegantlifeguides.com/calculators/percent-error-calculator.html) | Maths calculators | none | subject: percent error calculator |
| [Permutation and Combination Calculator](https://elegantlifeguides.com/calculators/permutation-combination-calculator.html) | Maths calculators | none | subject: permutation and combination calculator |
| [Prime Factorization Calculator](https://elegantlifeguides.com/calculators/prime-factorization-calculator.html) | Maths calculators | none | subject: prime factorization calculator |
| [Probability Calculator](https://elegantlifeguides.com/calculators/probability-calculator.html) | Maths calculators | none | subject: probability calculator |
| [Quadratic Formula Calculator](https://elegantlifeguides.com/calculators/quadratic-formula-calculator.html) | Maths calculators | none | subject: quadratic formula calculator |
| [Ratio Calculator](https://elegantlifeguides.com/calculators/ratio-calculator.html) | Maths calculators | none | subject: ratio calculator |
| [Resistor Colour Code Calculator](https://elegantlifeguides.com/calculators/resistor-colour-code-calculator.html) | Maths calculators | none | subject: resistor colour code calculator |
| [Right Triangle Calculator](https://elegantlifeguides.com/calculators/right-triangle-calculator.html) | Maths calculators | none | subject: right triangle calculator |
| [Roman Numeral Converter](https://elegantlifeguides.com/calculators/roman-numeral-converter.html) | Maths calculators | none | subject: roman numeral converter |
| [Scientific Calculator](https://elegantlifeguides.com/calculators/scientific-calculator.html) | Maths calculators | none | subject: scientific calculator |

### Day 35: Sat 6 Feb

| Page | Topic | Seen | People searched |
|---|---|---|---|
| [Sequence Calculator](https://elegantlifeguides.com/calculators/sequence-calculator.html) | Maths calculators | none | subject: sequence calculator |
| [Slope Calculator](https://elegantlifeguides.com/calculators/slope-calculator.html) | Maths calculators | none | subject: slope calculator |
| [Standard Deviation Calculator](https://elegantlifeguides.com/calculators/standard-deviation-calculator.html) | Maths calculators | none | subject: standard deviation calculator |
| [Surface Area Calculator](https://elegantlifeguides.com/calculators/surface-area-calculator.html) | Maths calculators | none | subject: surface area calculator |
| [Z-Score Calculator](https://elegantlifeguides.com/calculators/z-score-calculator.html) | Maths calculators | none | subject: z-score calculator |
| [Carbon Footprint Calculator](https://elegantlifeguides.com/calculators/carbon-footprint-calculator.html) | Country and carbon calculators | none | subject: carbon footprint calculator |
| [Country Area Calculator](https://elegantlifeguides.com/calculators/country-area-calculator.html) | Country and carbon calculators | none | subject: country area calculator |
| [Country Population Calculator](https://elegantlifeguides.com/calculators/country-population-calculator.html) | Country and carbon calculators | none | subject: country population calculator |
| [Days Until Christmas Calculator](https://elegantlifeguides.com/calculators/days-until-christmas-calculator.html) | Country and carbon calculators | none | subject: days until christmas calculator |
| [Population Density Calculator](https://elegantlifeguides.com/calculators/population-density-calculator.html) | Country and carbon calculators | none | subject: population density calculator |

**Check day:** read Search Console and fill in the results table.

### Day 36: Sun 7 Feb

Basic pages: home, guides list, calculators list, about, contact, editorial policy, how we choose products, data study, subscribe, privacy, terms and cookies. Then a full review: which pages came back, which did not, what to merge, and what to do next.

## Results

| Date | Pages in Google | Impressions, last 7 days | Clicks, last 7 days | Note |
|---|---|---|---|---|
| 2 Jan 2027 | 94 (28 Dec) | 0 to 1 | 0 | Start |

## Log

| Date | Page | What was added | Sources | Result |
|---|---|---|---|---|
| 2 Jan 2027 | Income tax calculator | Real Australian rates, offsets, levy, surcharge, study loans | Australian Taxation Office | Live |
| 2 Jan 2027 | Hotel bed guide | One labelled picture | Owner's Pinterest | Live, full research still to do on day 1 |
| 2 Jan 2027 | Hotel bed guide | What hotels use, fabric study table, crease and hot wash advice | Journal of Sleep Research review, National Asthma Council, Tom's Guide | Day 1 done |
| 2 Jan 2027 | Airport outfits | Security clothing table, compression sock evidence | Home Affairs, Cochrane | Day 1 done |
| 2 Jan 2027 | White shirt vs black shirt | Heat and sun findings, choice by situation | Building and Environment 2026, Nature 1980, Cancer Council | Day 1 done |
| 2 Jan 2027 | Hair products | Guide by hair type, shampoo pH, dryer distance | Three dermatology papers on PubMed Central | Day 1 done |
| 2 Jan 2027 | Rounding calculator | Round half to even, 5 cent cash rounding, exact halves fixed | NIST, WA Consumer Protection | Day 1 done |
| 2 Jan 2027 | Binary calculator | Two's complement answers, by-hand methods | Cornell University | Day 1 done |
| 2 Jan 2027 | Grade calculator | Marks like 15/20, best possible mark, exam score table, hurdles | Adelaide University, Melbourne Law School | Day 1 done |
| 2 Jan 2027 | Oven converter | Gas mark and convection input, dial setting, safe food temperatures | Food Safety Information Council, Coles | Day 1 done |
| 2 Jan 2027 | Fraction calculator | Mixed numbers, percentage, working shown | US Institute of Education Sciences | Day 1 done |
| 2 Jan 2027 | Pythagorean calculator | Angles, working, 3-4-5 table, ladder example | SafeWork NSW | Day 1 done |
| 2 Jan 2027 | All ten day 1 pages | New layout after the expert review | See the review table | Layout done |
