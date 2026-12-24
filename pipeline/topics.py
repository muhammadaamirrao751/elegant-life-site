"""Topic pages: one longer page per subject that links to its guides, and the guides link back."""
import html, json, os, re

from hubs import EXTRA, HUBS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# In the text, [words](guide-slug) becomes an internal link.
BEDROOM = {
    "slug": "bedroom-ideas",
    "name": "Bedroom ideas",
    "title": "Calm Bedroom Ideas: Bedding, Colour and Layout",
    "h1": "Calm bedroom ideas: bedding, colour and layout",
    "desc": "How to plan a calm bedroom: choose sheets, pick a colour palette, layer the bed, style a small room and adjust for summer and winter.",
    "intro": "A calm bedroom does not need new furniture. Work in this order: light and clutter first, then colour, then the bed itself. Each part below links to a short step-by-step guide.",
    "sections": [
        ("Start with light and clutter", [
            "Before you buy anything, clear the bedside tables, move laundry out of sight and swap harsh overhead light for a warm lamp. Check what you see from the pillow, because that is the view you end and start the day with.",
            "If the room still feels busy, compare it with the [common bedroom mistakes](5-bedroom-mistakes-that-ruin-your-sleep-space) and the simple [dos and don'ts for a calm room](7-bedroom-rules-for-a-calm-room). For evenings, see how to [style a bedroom for better sleep](7-ways-to-style-a-bedroom-for-better-sleep)."]),
        ("Choose one colour palette", [
            "Pick one main colour and one or two quiet partners. Repeat them on the bed, curtains and cushions so the eye has less to sort out. Test a pillowcase in the room in daylight and again under your lamp before buying a full set.",
            "For ideas, look at [calm bedding colours](6-bedding-colours-that-make-a-bedroom-feel-calm) or build a [neutral bed with texture](7-neutral-bedding-ideas-for-a-calm-bedroom)."]),
        ("Pick the right sheets", [
            "Choose by how warm you sleep. Cotton percale and linen feel airy, sateen feels smoother and flannel feels warmer. Before ordering, measure your mattress depth so the fitted sheet stays put.",
            "Compare the options in [sheet fabrics to know](6-sheet-fabrics-to-know-for-better-sleep), or read more about [why bamboo sheets feel soft](6-reasons-bamboo-sheets-feel-so-soft)."]),
        ("Make the bed look finished", [
            "Three layers are usually enough: sheets, a duvet and a throw across the foot. Keep the pillows to a number you are happy to move every night.",
            "Follow the steps for a [hotel-style duvet fold](7-steps-to-style-a-duvet-cover-like-a-luxury-hotel) or a full [hotel-style bed](7-ways-to-make-your-bed-look-like-a-hotel-bed). For a softer look, try [linen bedding](7-linen-bedding-ideas-for-a-luxury-hotel-bedroom), [layered bedding](7-ways-to-layer-your-bedding-for-a-cozy-bedroom) or one of these [pillow arrangements](6-pillow-arrangements-for-a-styled-bed). To keep it fresh, see how to [keep white bedding bright](7-ways-to-keep-white-bedding-bright)."]),
        ("Small and rented bedrooms", [
            "In a small room, keep the floor visible and give every piece a job. In a rental, spend on things you can take with you, such as bedding, lamps, a mirror that leans against the wall and storage that slides under the bed. Check your lease before drilling or painting.",
            "Start with [small bedroom styling](7-ways-to-style-a-small-bedroom)."]),
        ("Change it with the season", [
            "Keep the base the same and swap the top layers. In hot weather, store the heavy duvet and use light, open weaves. In cold weather, add warmth in layers you can peel back.",
            "See how to [sleep cooler on hot nights](7-ways-to-sleep-cooler-on-hot-nights) and how to build a [cosy winter bed](6-ways-to-make-a-cozy-winter-bed)."]),
        ("Getting ready for guests", [
            "Think about what a guest would otherwise have to ask for: a towel, water, a phone charger, a spare blanket and somewhere to put a bag.",
            "The full list is in [guest bedroom ideas](7-guest-bedroom-ideas-that-feel-like-a-hotel)."]),
    ],
}
BATHROOM = {
    "slug": "bathroom-ideas",
    "name": "Bathroom ideas",
    "title": "Elegant Bathroom Ideas: Small Spaces and Style",
    "h1": "Elegant bathroom ideas: space, light, storage and style",
    "desc": "How to plan an elegant bathroom: make a small room feel bigger, choose a vanity, mirror and lighting, add storage and update a rental.",
    "intro": "An elegant bathroom starts with a clear counter and good light. Decide what must be stored, then choose the larger pieces, then add warmth. Each part below links to a short guide.",
    "sections": [
        ("Plan the space first", [
            "Measure the room, the door swing and where the water and drain already are. Moving plumbing usually costs far more than changing a mirror, tap or cabinet, and plumbing and electrical work should be done by licensed trades.",
            "For tight rooms, see [small bathroom ideas](6-small-bathroom-ideas-that-save-space-and-look-luxe), the [small hotel-style bathroom](7-ways-to-make-a-small-bathroom-feel-like-a-hotel) and [basement bathroom ideas](7-smart-ways-to-add-a-basement-bathroom-anywhere)."]),
        ("Choose the vanity", [
            "A floating vanity shows more floor, while a vanity on legs or the floor can hold more. Check drawer clearance and whether two people really need two basins.",
            "Compare [floating vanities](7-ways-a-floating-vanity-makes-a-small-bathroom-feel-bigger), [double vanities](6-double-vanity-ideas-for-a-shared-bathroom) and [farmhouse and rattan styles](7-farmhouse-and-rattan-vanity-ideas-for-a-warm-elegant-bathroom)."]),
        ("Get the mirror and light right", [
            "Light from both sides of the mirror at face height gives fewer shadows than a single light from above. Use fittings rated for bathrooms.",
            "See [bathroom lighting tips](7-bathroom-lighting-tips-for-a-flattering-glow), [statement mirrors](7-bathroom-mirror-ideas-that-make-a-statement) and [lighted mirror cabinets](7-lighted-mirror-cabinet-ideas-for-a-luxe-bathroom)."]),
        ("Hide the clutter", [
            "Keep daily items at hand and move spares elsewhere. A mirror cabinet, drawers with dividers and matching baskets do most of the work.",
            "Start with [storage that hides clutter](7-bathroom-storage-ideas-that-hide-clutter)."]),
        ("Showers and tubs", [
            "A frameless screen keeps the view open. A freestanding tub needs room around it for cleaning, and a curbless shower needs proper falls and waterproofing.",
            "Look at [curbless shower looks](6-curbless-walk-in-shower-looks-with-frameless-glass) and [freestanding tubs](6-freestanding-tub-ideas-for-a-spa-feel)."]),
        ("Add warmth and finish", [
            "Repeat one metal finish, add wood or stone, and keep towels in one colour.",
            "Try [warmth for a white bathroom](6-ways-to-add-warmth-to-a-white-bathroom), [black fixtures](6-black-fixture-ideas-for-a-modern-bathroom), [spa touches](7-calm-touches-for-a-spa-bathroom-at-home) or [ways to look expensive](7-ways-to-make-your-bathroom-look-expensive)."]),
        ("Renting", [
            "Choose changes you can reverse and take with you, and ask your landlord before drilling or replacing fittings.",
            "See [rental bathroom updates](7-ways-to-update-a-rental-bathroom-without-renovating)."]),
    ],
}
LIVING = {
    "slug": "living-room-ideas",
    "name": "Living room ideas",
    "title": "Elegant Living Room Ideas: Space, Light and Sofa",
    "h1": "Elegant living room ideas: space, light, sofa and finishing touches",
    "desc": "How to plan an elegant living room: make a small space feel bigger, choose a sofa and rug, layer warm lighting and style the finishing touches.",
    "intro": "An elegant living room is mostly about space and light. Clear what you do not use, place the large pieces, then add lamps and a few finishing touches. Each part below links to a short guide.",
    "sections": [
        ("Start with the space", [
            "Look at the room from the doorway. Notice what blocks the window, what crowds the walkway and what you no longer use. Moving furniture costs nothing, so try that before buying.",
            "Check your room against these [layout and decor mistakes](7-living-room-mistakes-that-make-it-look-smaller). For tight rooms, see how to [make a small living room look bigger](7-ways-to-make-a-small-living-room-look-bigger) or browse more [small-space ideas](8-small-living-room-ideas-that-feel-bigger)."]),
        ("Choose the sofa", [
            "The sofa is usually the largest piece, so measure the wall, the doorway and any stairs first. Sit on it before you decide, and pick a fabric that suits pets, children and how you really live.",
            "Work through the [checks to make before buying a sofa](7-things-to-check-before-buying-a-sofa). If yours is a pale one, see [cream sofa styling](7-ways-to-style-a-cream-sofa)."]),
        ("Decide about the rug", [
            "A rug marks out where people sit and softens sound. Going without shows more floor and is easier to clean. If you use one, check that it is large enough to connect the seats.",
            "Compare both sides in [rug or no rug](rug-vs-no-rug-in-a-small-living-room-which-one-wins)."]),
        ("Layer the light", [
            "One ceiling light tends to feel flat. Add a lamp beside the seat you use most and another in a darker corner, and use warm bulbs. Keep cords away from walkways.",
            "See how to [light the room in layers](7-ways-to-light-a-living-room-like-a-designer), and what to look for in a [reading lamp](6-features-of-a-perfect-reading-lamp)."]),
        ("Add texture and finishing touches", [
            "A few larger pieces usually look calmer than many small ones. Repeat two or three colours and let the textures do the rest.",
            "For ideas, look at [throw blanket textures](6-throw-blanket-textures-that-matter), a [curated bookshelf](7-ways-to-style-a-bookshelf-that-looks-curated), a [cosy reading corner](7-details-of-a-cozy-reading-nook) and affordable [upgrades that look more luxurious](7-living-room-upgrades-from-cheap-to-luxe)."]),
        ("Keep it easy every day", [
            "A room stays elegant when tidying takes minutes. Give remotes, chargers and blankets one home each.",
            "Try this simple [daily living room routine](7-steps-for-a-calm-living-room-day)."]),
    ],
}
SKINCARE = {
    "slug": "skincare-routine",
    "kind": "Beauty",
    "name": "Skincare ideas",
    "title": "Simple Skincare Routine: Morning, Night and Mistakes",
    "h1": "A simple skincare routine: morning, night and common mistakes",
    "desc": "How to build a simple skincare routine: what to do morning and night, how to add one product at a time and which everyday mistakes to avoid.",
    "intro": "A good routine is one you will actually keep: cleanse, moisturise and use sunscreen in the day. This is general information, not medical advice. For a skin condition, a reaction, pregnancy or prescription products, ask a pharmacist, doctor or dermatologist.",
    "sections": [
        ("Start with the basics", [
            "Begin with a gentle cleanser, a moisturiser and a sunscreen. Add anything else later, one product at a time, so you can tell what suits you. Patch test first and stop if your skin stings or turns red.",
            "Read these [everyday skincare rules](7-skincare-rules-for-healthy-skin), and if budget matters, the [affordable swaps](7-affordable-swaps-for-glowing-skin)."]),
        ("Morning", [
            "Keep mornings short. Sunscreen goes last in your skincare, before makeup. Follow the label for how much to use and when to reapply.",
            "See how to [use a vitamin C serum](7-ways-to-use-a-vitamin-c-serum), and adjust for warm weather with these [summer tips](7-summer-skincare-tips-for-healthy-glowing-skin)."]),
        ("Night", [
            "Take off makeup and sunscreen before bed, then moisturise. Extra steps are optional.",
            "Follow a [step-by-step evening routine](7-steps-for-a-night-skincare-routine), or save a slower [Sunday reset](7-steps-for-a-relaxing-sunday-skincare-reset) for the weekend."]),
        ("Choosing ingredients", [
            "Check the ingredient list and the directions on the pack. Strong ingredients are easier to judge when you introduce them one at a time.",
            "Get to know [common serum ingredients](6-serum-ingredients-that-matter), or compare [vitamin C and retinol](vitamin-c-vs-retinol-which-one-wins)."]),
        ("Mistakes to avoid", [
            "Scrubbing hard, very hot water and many new products at once are easy habits to change.",
            "Check the lists for [dry-feeling skin](7-skincare-mistakes-that-dry-out-your-skin) and for [breakouts](7-skincare-mistakes-that-cause-breakouts)."]),
        ("Travel and tools", [
            "On a trip, take the few products you already know. Clean any tool after each use.",
            "See [skincare for long flights](6-travel-skincare-tips-for-long-flights) and how to [use a jade roller](7-ways-to-use-a-jade-roller)."]),
        ("Makeup after skincare", ["Once skincare has settled, see [makeup steps for beginners](6-easy-makeup-steps-for-beginners), [makeup that lasts](7-ways-to-make-your-makeup-last-all-day), [foundation shades](7-foundation-shades-for-every-skin-tone), [lipstick shades](7-lipstick-shades-for-every-skin-tone) and [drugstore beauty finds](7-drugstore-beauty-finds-that-look-luxe)."]),
    ],
}
FASHION = {
    "slug": "fashion-style",
    "name": "Fashion ideas",
    "kind": "Fashion",
    "title": "Elegant Outfit Ideas and Style Basics",
    "h1": "Elegant outfit ideas: basics, layers, bags and travel",
    "desc": "Build elegant outfits that repeat well: wardrobe basics, blazers and coats, denim and shoes, bags that finish a look and easy travel outfits.",
    "intro": "Elegant dressing starts with a few pieces that fit well and work together. Choose the base, add one layer, then finish with shoes and a bag. Each part below links to a short guide.",
    "sections": [
        ("Start with the wardrobe", [
            "Keep what you wear often and note what is missing before buying anything. A small set in two or three colours that match makes mornings easier.",
            "See [building a capsule wardrobe](7-steps-to-build-a-capsule-wardrobe-in-a-week) and [getting dressed in 10 minutes](6-steps-to-get-dressed-in-10-minutes)."]),
        ("Layers that pull it together", [
            "A blazer or a coat changes the same base outfit. Check the shoulders first, because they are the hardest part to alter.",
            "Try [wearing a blazer casually](7-ways-to-wear-a-blazer-casually), [blazer rules](7-blazer-rules-for-a-polished-look), [trench coat details](6-details-of-a-perfect-trench-coat) and [winter coat styles](7-coat-styles-for-every-winter)."]),
        ("Denim and shoes", [
            "A clean, well fitted pair of jeans and one comfortable shoe cover many days.",
            "Read [denim rules](7-denim-rules-for-great-jeans) and [ways to style ankle boots](6-ways-to-style-ankle-boots)."]),
        ("Finish with a bag", [
            "Pick the bag for what you carry, then for the colour.",
            "Start with [bags every wardrobe needs](7-bags-every-elegant-wardrobe-needs) and [work totes](7-elegant-work-totes-for-the-office)."]),
        ("Dressing for travel", [
            "Choose soft fabrics, layers and shoes you can walk in.",
            "See [airport outfits](7-airport-outfits-that-look-effortless) and [packing light for winter](6-ways-to-pack-light-for-a-winter-trip)."]),
        ("The white shirt", ["A white shirt carries many outfits. See [ways to style a white shirt](7-ways-to-style-a-white-shirt) or compare [a white shirt with a black shirt](white-shirt-vs-black-shirt-which-one-wins)."]),
    ],
}
for _t in (BEDROOM, BATHROOM, LIVING, SKINCARE, FASHION):
    _t["sections"] += EXTRA[_t["slug"]]
TOPICS = [BEDROOM, BATHROOM, LIVING, SKINCARE, FASHION] + HUBS
# Questions people search for (from keyword research), answered briefly.
FAQ = {
    "bedroom-ideas": [
        ("How can I decorate a bedroom on a budget?", "Spend first on what you see and touch most: a duvet cover, pillowcases and one warm lamp. Then clear surfaces and reuse what you own before buying furniture."),
        ("What are good bedroom decor ideas for small rooms?", "Use one light main colour, keep the floor visible, lean a mirror against the wall and choose furniture with storage inside."),
        ("What bedroom decor works for couples?", "Agree on two or three colours first, give each side its own lamp and surface, and keep personal items to a few that you both like."),
        ("How do I decorate a teenage bedroom?", "Let them pick the accent colour, keep the big pieces plain and change the look with bedding, posters and lights. Keep fairy lights and cords away from bedding."),
        ("What bedding goes with a white comforter?", "Add one soft colour through pillowcases or a throw, or keep it all white and mix textures such as linen, cotton and a knit."),
        ("What bedding suits dark wood furniture?", "Light shades such as white, cream or oat give contrast. Warm tones such as rust or olive give a richer, quieter look."),
    ],
    "bathroom-ideas": [
        ("How can I update a small bathroom on a budget?", "Change the things that need no plumbing: the mirror, lighting cover, shower curtain, towels, hooks and storage. Paint made for wet rooms also makes a large difference."),
        ("Where do towels go in a small bathroom?", "Use the back of the door, a row of hooks or a narrow rail. Hooks take less width than a bar, but towels dry faster when spread on a rail."),
        ("What are good half bathroom ideas?", "With no shower there is little steam, so a half bathroom can take bolder paint or wallpaper, a statement mirror and a small shelf."),
        ("How can I decorate bathroom walls?", "Use a large mirror, a shelf with two or three items, or framed prints kept away from splashes."),
        ("Can I fit a bathtub in a small bathroom?", "Sometimes. A shower over the bath or a short tub can work. Measure the room and door swing and ask a licensed plumber before buying."),
        ("What makes a bathroom look more modern?", "A clear counter, one metal finish for fittings, a simple mirror and matching towels."),
    ],
    "living-room-ideas": [
        ("How do I decorate a living room on a budget?", "Move furniture first, then add light and textiles. A rug, two cushions and a second lamp usually change more than new furniture."),
        ("What are good living room ideas for apartments?", "Pick a smaller sofa on legs, a nesting or round table and tall storage, and leave a clear walking path."),
        ("Can a living room work without a couch?", "Yes. Two comfortable armchairs, floor cushions or a daybed can give enough seating. Check that guests of all ages can sit and stand easily."),
        ("Where should a sectional go?", "Usually in a corner or to divide an open room. Mark its size on the floor with tape first and leave space to walk around it."),
        ("What colours suit a living room with a grey couch?", "Warm it with cream, tan or wood, or add one deeper accent such as green, rust or navy."),
        ("What home decor works for beginners?", "Start with one colour palette, one larger piece of art or a mirror, a plant and warm lamps. Add slowly."),
    ],
    "skincare-routine": [
        ("What is the order of a skincare routine for beginners?", "Morning: cleanser, moisturiser, sunscreen. Night: remove sunscreen or makeup, cleanse, moisturise. Serums usually go before moisturiser; follow the label."),
        ("What is a simple skincare routine for dry skin?", "Use a gentle, non-foaming cleanser, apply a richer moisturiser while skin is slightly damp and wear sunscreen in the day."),
        ("What is a simple skincare routine for oily skin?", "Cleanse gently morning and night, use a light non-comedogenic moisturiser and a sunscreen that does not feel heavy."),
        ("What should a skincare routine for men include?", "The same three basics: cleanser, moisturiser and sunscreen. After shaving, choose products without strong fragrance if your skin stings."),
        ("What about acne, rosacea or tretinoin?", "These need personal advice. Ask a pharmacist, doctor or dermatologist before changing products, and use prescription creams as directed."),
        ("Do children need a skincare routine?", "Most children only need gentle washing, moisturiser if dry and sunscreen. Anti-ageing products and strong acids are not made for them."),
    ],
    "fashion-style": [
        ("What makes an outfit look elegant?", "Good fit, two or three calm colours, smooth fabrics and one finishing piece such as a structured bag or simple jewellery."),
        ("What are good office outfit ideas for women?", "Tailored trousers with a fine knit, a shirt with a midi skirt, or a blazer over a simple dress. Check your workplace dress code."),
        ("What are good office outfit ideas for men?", "Chinos or suit trousers, a pressed shirt, clean leather shoes and a blazer for meetings."),
        ("What can I wear to the office in winter?", "Layer a fine knit under a blazer and wool coat, with tights or lined trousers and closed shoes."),
        ("How do I dress elegantly over 50 or 60?", "There are no age rules. Choose what fits your shape now, comfortable shoes and colours you like near your face."),
        ("What is an elegant outfit for a Christmas party?", "A deep colour such as green, navy or red, or black with one metallic piece. A satin skirt with a knit top is an easy start."),
    ],
}
LINK = re.compile(r"\[([^\]]+)\]\(([a-z0-9-]+)\)")


def members(topic):
    return [slug for _, paras in topic["sections"] for p in paras for _, slug in LINK.findall(p)]


def back_link(slug):
    """Shown on each guide that belongs to a topic."""
    return "".join(f'<p class="muted">Part of our <a href="../topics/{t["slug"]}.html">{t["name"].lower()}</a> page.</p>'
                   for t in TOPICS if slug in members(t))


MUSE_FAQ = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "muse_pages.json"), encoding="utf-8"))["hubfaq"]

DIRECT = {
    "bedroom-ideas": "Start with the bed, then light, then storage. A calm bedroom usually needs bedding that fits properly, one warm light near the bed, curtains that close fully and a clear surface beside the bed. Colour comes after those four things work.",
    "living-room-ideas": "A living room works when the sofa, rug, light and walking path agree. Keep a clear path through the room, put the front legs of the sofa on or near the rug where the room allows, and use more than one light source after dark.",
    "bathroom-ideas": "A small bathroom feels better when daily items have one home, the mirror light is even and wet things can dry. Start with storage for what you use every morning, then towel hooks, then colour.",
    "fashion-style": "Elegant outfits usually come from fit, fabric and one clear colour story. Start with pieces that fit the shoulder and waist properly, keep the bag and shoes in good condition, and repeat a small set of colours so outfits mix without effort.",
    "skincare-routine": "A simple routine is cleanser, moisturiser and sunscreen in the morning, then cleanser and moisturiser at night. Add one treatment product at a time, use it for several weeks and stop if your skin reacts. This is general information, not medical advice.",
}


NEW_SLUGS = {p["slug"] for p in json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "muse_pages.json"), encoding="utf-8"))["pages"]}


def write(guides, site):
    from guides import page
    by = {g["slug"]: g for g in guides}
    out = os.path.join(ROOT, "topics"); os.makedirs(out, exist_ok=True)
    for t in TOPICS:
        def link(m):
            words, slug = m.group(1), m.group(2)
            return f'<a href="../guides/{slug}.html">{words}</a>' if slug in by or slug in NEW_SLUGS else words
        text = "".join(f"<h2>{html.escape(h)}</h2>" + "".join(f"<p>{LINK.sub(link, p)}</p>" for p in ps)
                       for h, ps in t["sections"])
        asked = FAQ.get(t["slug"]) or MUSE_FAQ.get(t["slug"], [])
        if asked:
            text += "<h2>Common questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(x)}</p>" for q, x in asked)
        have = [by[s] for s in dict.fromkeys(members(t)) if s in by]
        cards = "".join(f'<a class="card" href="../guides/{g["slug"]}.html"><img src="../{g["image"]}" alt="{html.escape(g["title"])}" width="760" height="1140" loading="lazy"/><div><b>{html.escape(g["title"])}</b><span>{len(g["steps"])} steps</span></div></a>' for g in have)
        url = f"{site}/topics/{t['slug']}.html"
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t["title"], "url": url, "description": t["desc"],
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{site}/guides/{g['slug']}.html", "name": g["title"]} for i, g in enumerate(have)]}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Elegant Life", "item": site + "/"},
                  {"@type": "ListItem", "position": 2, "name": t["name"], "item": url}]}]
        if asked:
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in asked]})
        body = f"""<p class="crumbs"><a href="../">Home</a> › <a href="../guides/">Guides</a> › {t['name']}</p>
<p class="k">Elegant {t.get('kind', 'Home')} · Topic</p>
<h1>{html.escape(t['h1'])}</h1>
<p class="tldr">{html.escape(DIRECT.get(t["slug"], t['intro']))}</p>
<p class="muted">Muhammad Aamir Rao is the founder of Elegant Life, a Sydney home, fashion and beauty guides publication. Updated 19 December 2026.</p>
{text}
<p class="muted">From our own Pinterest account: <a href="../pinterest-saves-data-study.html">what people save, in real numbers</a>.</p>
<p class="muted">More topics: {" · ".join(f'<a href="{o["slug"]}.html">{o["name"]}</a>' for o in TOPICS if o is not t)}</p>
<h2>All {t['name'].lower().replace(' ideas', '')} guides</h2><div class="cards">{cards}</div>"""
        image = f"{site}/{have[0]['image']}" if have else None
        open(os.path.join(out, t["slug"] + ".html"), "w", encoding="utf-8").write(
            page(f"{t['title']} | Elegant Life" if len(t["title"]) <= 45 else t["title"], t["desc"], url, body, ld, image, prefix="../"))
    print("wrote", len(TOPICS), "topic pages")
