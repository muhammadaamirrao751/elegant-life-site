"""Topic pages: one longer page per subject that links to its guides, and the guides link back."""
import html, os, re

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
TOPICS = [BEDROOM, BATHROOM]
LINK = re.compile(r"\[([^\]]+)\]\(([a-z0-9-]+)\)")


def members(topic):
    return [slug for _, paras in topic["sections"] for p in paras for _, slug in LINK.findall(p)]


def back_link(slug):
    """Shown on each guide that belongs to a topic."""
    return "".join(f'<p class="muted">Part of our <a href="../topics/{t["slug"]}.html">{t["name"].lower()}</a> page.</p>'
                   for t in TOPICS if slug in members(t))


def write(guides, site):
    from guides import page
    by = {g["slug"]: g for g in guides}
    out = os.path.join(ROOT, "topics"); os.makedirs(out, exist_ok=True)
    for t in TOPICS:
        def link(m):
            words, slug = m.group(1), m.group(2)
            return f'<a href="../guides/{slug}.html">{words}</a>' if slug in by else words
        text = "".join(f"<h2>{html.escape(h)}</h2>" + "".join(f"<p>{LINK.sub(link, p)}</p>" for p in ps)
                       for h, ps in t["sections"])
        have = [by[s] for s in dict.fromkeys(members(t)) if s in by]
        cards = "".join(f'<a class="card" href="../guides/{g["slug"]}.html"><img src="../{g["image"]}" alt="{html.escape(g["title"])}" width="760" height="1140" loading="lazy"/><div><b>{html.escape(g["title"])}</b><span>{len(g["steps"])} steps</span></div></a>' for g in have)
        url = f"{site}/topics/{t['slug']}.html"
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t["title"], "url": url, "description": t["desc"],
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{site}/guides/{g['slug']}.html", "name": g["title"]} for i, g in enumerate(have)]}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Elegant Life", "item": site + "/"},
                  {"@type": "ListItem", "position": 2, "name": t["name"], "item": url}]}]
        body = f"""<p class="crumbs"><a href="../">Home</a> › <a href="../guides/">Guides</a> › {t['name']}</p>
<p class="k">Elegant Home · Topic</p>
<h1>{html.escape(t['h1'])}</h1>
<p class="tldr">{html.escape(t['intro'])}</p>
{text}
<h2>All {t['name'].split()[0].lower()} guides</h2><div class="cards">{cards}</div>"""
        image = f"{site}/{have[0]['image']}" if have else None
        open(os.path.join(out, t["slug"] + ".html"), "w", encoding="utf-8").write(
            page(f"{t['title']} | Elegant Life", t["desc"], url, body, ld, image, prefix="../"))
    print("wrote", len(TOPICS), "topic pages")
