"""Contextual internal links (Muse Phase 2 plan, 19 Dec 2026). Runs after the pages are built.

Each entry adds one short sentence at the end of the named section of the source page.
A page that already links to the target is left alone, so running this twice changes nothing."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (source page, section heading id, target page, sentence with the link text in [brackets])
FASHION, SKIN, LIVING = "topics/fashion-style.html", "topics/skincare-routine.html", "topics/living-room-ideas.html"
G = "guides/"
LINKS = [
    (FASHION, "start-with-the-wardrobe", "7-ways-to-style-a-linen-dress", "For warm days, see [ways to style a linen dress]."),
    (FASHION, "layers-that-pull-it-together", "7-ways-to-style-wide-leg-trousers", "Under a jacket, the trouser shape matters too: see [how to style wide leg trousers]."),
    (FASHION, "denim-and-shoes", "7-shoe-pairs-every-woman-needs", "To plan beyond one pair, look through the [shoe pairs every wardrobe needs]."),
    (FASHION, "finish-with-a-bag", "6-ways-to-style-a-crossbody-bag", "For hands-free days, see [how to style a crossbody bag]."),
    (FASHION, "finish-with-a-bag", "7-vintage-style-vegan-leather-bags-that-look-timeless", "If you like older shapes, browse [vintage style vegan leather bags]."),
    (FASHION, "finish-with-a-bag", "cheap-vs-expensive-handbag-which-look-wins", "Before spending more, compare [cheap vs expensive handbag] looks."),
    (FASHION, "elegant-outfits-for-every-age-and-body", "gold-vs-silver-jewellery-which-one-wins", "For the finishing piece, compare [gold vs silver jewellery]."),
    (FASHION, "party-holiday-and-traditional-looks", "7-smart-swaps-to-look-expensive-on-a-budget", "To dress up what you own, try these [smart swaps to look expensive]."),
    (SKIN, "makeup-after-skincare", "7-ways-to-make-your-lipstick-last-all-day", "For lips, see [how to make lipstick last all day]."),
    (SKIN, "mistakes-to-avoid", "7-hair-washing-mistakes-that-damage-your-hair", "Hair has its own routine, so see the [hair washing mistakes to avoid]."),
    (LIVING, "start-with-the-space", "7-entryway-decor-ideas-for-a-great-first-impression", "If the front door opens near the room, these [entryway decor ideas] help."),
    (LIVING, "fun-and-family-touches", "7-ways-to-style-a-small-balcony", "If the room leads outside, see these [small balcony styling ideas]."),
    ("topics/bedroom-ideas.html", "make-the-bed-look-finished", "6-throw-blanket-textures-that-matter", "For that last layer, here are [throw blanket textures to know]."),
    (G + "7-steps-to-build-a-capsule-wardrobe-in-a-week.html", "what-is-a-capsule-wardrobe", "7-ways-to-style-a-white-shirt", "One easy starting piece is [a white shirt in a capsule wardrobe]."),
    (G + "7-steps-to-build-a-capsule-wardrobe-in-a-week.html", "how-many-pieces-should-it-have", "7-shoe-pairs-every-woman-needs", "For the footwear part, compare these [shoe pairs for a capsule wardrobe]."),
    (G + "7-ways-to-style-a-white-shirt.html", "how-do-you-wear-a-white-shirt-for-work", "gold-vs-silver-jewellery-which-one-wins", "Not sure which metal to pick? See [gold or silver jewellery with a white shirt]."),
    (G + "7-airport-outfits-that-look-effortless.html", "which-shoes-are-easiest-for-flying", "7-shoe-pairs-every-woman-needs", "Choosing a pair for the trip? Compare [shoes that work for travel days]."),
    (G + "7-ways-to-style-a-linen-dress.html", "what-shoes-go-with-a-linen-dress", "7-easy-straw-bag-looks-for-spring", "To finish the look, try these [straw bag looks for spring]."),
    (G + "7-shoe-pairs-every-woman-needs.html", "which-shoes-are-the-most-useful", "6-ways-to-style-ankle-boots", "If boots are on your list, see [how to style ankle boots]."),
    (G + "6-ways-to-style-a-crossbody-bag.html", "how-long-should-a-crossbody-strap-be", "7-airport-outfits-that-look-effortless", "Flying soon? A crossbody suits many of these [airport outfits that look smart]."),
    (G + "7-vintage-style-vegan-leather-bags-that-look-timeless.html", "how-do-you-spot-a-good-quality-one", "7-ways-to-keep-your-handbag-looking-new", "Once you have one, read about [keeping a handbag looking new]."),
    (G + "cheap-vs-expensive-handbag-which-look-wins.html", "can-an-affordable-handbag-look-expensive", "7-vintage-style-vegan-leather-bags-that-look-timeless", "Simple shapes are easy to find among [vintage style vegan leather bags]."),
    (G + "7-ways-to-make-your-bed-look-like-a-hotel-bed.html", "which-fabrics-feel-like-a-hotel-bed", "7-neutral-bedding-ideas-for-a-calm-bedroom", "If white feels too stark, try these [neutral bedding ideas]."),
    (G + "6-pillow-arrangements-for-a-styled-bed.html", "what-order-do-pillows-go-in", "7-ways-to-layer-your-bedding-for-a-cozy-bedroom", "For the rest of the bed, see [layering bedding for a cozy bedroom]."),
    (G + "6-reasons-bamboo-sheets-feel-so-soft.html", "what-should-you-check-on-the-label", "6-sheet-fabrics-to-know-for-better-sleep", "To see other options side by side, read [sheet fabrics compared]."),
    (G + "open-shelves-vs-closed-cabinets-which-one-wins.html", "can-you-mix-both", "7-ways-to-make-your-kitchen-look-expensive", "Storage is one part of [making a kitchen look expensive]."),
    (G + "7-ways-to-make-your-kitchen-look-expensive.html", "which-small-change-should-you-try-first", "open-shelves-vs-closed-cabinets-which-one-wins", "Planning storage too? Compare [open shelves vs closed cabinets]."),
    (G + "7-living-room-upgrades-from-cheap-to-luxe.html", "how-can-a-living-room-look-more-expensive", "7-entryway-decor-ideas-for-a-great-first-impression", "The same ideas carry into [entryway decor for a first impression]."),
    (G + "7-ways-to-light-a-living-room-like-a-designer.html", "what-are-the-three-layers-of-light", "7-ways-to-style-a-bookshelf-that-looks-curated", "If accent light falls on shelves, see [styling a bookshelf that looks curated]."),
    (G + "7-ways-to-style-a-small-balcony.html", "what-should-you-check-before-decorating-a-balcony", "7-steps-to-refresh-your-home-for-the-weekend", "To tidy the rooms inside as well, try [refreshing your home for the weekend]."),
    (G + "7-entryway-decor-ideas-for-a-great-first-impression.html", "what-does-a-small-entryway-need-most", "7-steps-to-refresh-your-home-for-the-weekend", "It fits neatly into [a weekend home refresh]."),
    (G + "7-ways-to-update-a-rental-bathroom-without-renovating.html", "what-can-you-change-in-a-rented-bathroom", "6-ways-to-add-warmth-to-a-white-bathroom", "If your rental is all white, see [adding warmth to a white bathroom]."),
    (G + "7-drugstore-beauty-finds-that-look-luxe.html", "which-drugstore-products-are-worth-trying-first", "cheap-vs-expensive-mascara-which-one-wins", "For one example, compare [cheap vs expensive mascara]."),
    (G + "gold-vs-silver-jewellery-which-one-wins.html", "can-you-mix-gold-and-silver", "7-details-of-a-perfect-outfit", "Jewellery is one of the [details of a perfect outfit]."),
    ("calculators/picture-hanging-calculator.html", "how-to-read-your-result", "7-ways-to-style-a-bookshelf-that-looks-curated", "Hanging art near shelves? Read about [styling a bookshelf around wall art]."),
]

MARK_END = "</p><!--more-->\n"

def place(html, section, slug, sentence):
    """Return the page with the sentence added at the end of the section, or unchanged."""
    if f"{slug}.html" in html:
        return html
    head = re.search(rf'<h2 id="{re.escape(section)}"', html)
    if not head:
        return html
    end = re.compile(r"<h2\b|</section>|</main>").search(html, head.end())
    if not end:
        return html
    link = re.sub(r"\[(.+?)\]", rf'<a href="../guides/{slug}.html">\1</a>', sentence)
    before, after = html[:end.start()], html[end.start():]
    if before.endswith(MARK_END):  # a sentence added here already: keep them in one paragraph
        return before[:-len(MARK_END)] + " " + link + MARK_END + after
    return before + f'<p class="more">{link}{MARK_END}' + after

def add_links(root=ROOT):
    """Apply every entry. Returns the entries that could not be placed."""
    missed = []
    for source, section, slug, sentence in LINKS:
        fp = os.path.join(root, *source.split("/"))
        if not os.path.exists(fp) or not os.path.exists(os.path.join(root, "guides", slug + ".html")):
            missed.append((source, slug)); continue
        with open(fp, encoding="utf-8") as fh:
            old = fh.read()
        new = place(old, section, slug, sentence)
        if new != old:
            with open(fp, "w", encoding="utf-8") as fh:
                fh.write(new)
        elif f"{slug}.html" not in old:
            missed.append((source, slug))
    for m in missed:
        print("link not placed:", *m)
    return missed
