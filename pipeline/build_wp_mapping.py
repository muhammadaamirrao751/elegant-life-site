"""Build wp-guide-links.md: match every dated WordPress post to its guide.

Decisions are manual (topic match, not fuzzy score). Run from repo root.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://elegantlifeguides.com"
BLOG = "https://elegantlifeofficial.wordpress.com"

# (wp slug, guide slug or None, note)
DECISIONS = [
    ("2026/12/10/gift-for-him-mens-styling-kit-3-looks", None, "No guide for men's styling kits."),
    ("2026/12/10/hair-clay-for-men-3-clean-looks", None, "No guide for men's hair clay."),
    ("2026/12/10/hair-texture-powder-for-men-3-volume-looks", None, "No guide for men's texture powder."),
    ("2026/12/10/sea-salt-spray-for-men-3-beachy-looks", None, "No guide for men's sea salt spray."),
    ("2026/12/10/7-ways-to-light-a-living-room-like-a-designer", "7-ways-to-light-a-living-room-like-a-designer", ""),
    ("2026/12/10/elegant-handbags-3-classic-looks", "7-bags-every-elegant-wardrobe-needs", ""),
    ("2026/12/10/elegant-home-decor-finds-3-warm-looks", None, "Generic finds roundup; no single guide covers warm home decor finds."),
    ("2026/12/10/bold-lip-looks-3-striking-finishes", "6-red-lipstick-shades-for-every-skin-tone", ""),
    ("2026/12/10/winter-coat-styling-3-elegant-looks", "7-coat-styles-for-every-winter", ""),
    ("2026/12/10/sideboard-styling-3-elegant-looks", None, "No sideboard guide."),
    ("2026/12/10/bookshelf-styling-3-colourful-looks", "7-ways-to-style-a-bookshelf-that-looks-curated", ""),
    ("2026/12/10/spring-mantel-3-fresh-looks", None, "No mantel guide."),
    ("2026/12/10/patio-dining-3-beautiful-looks", None, "No outdoor/patio dining guide (indoor dining-table guides are not the same topic)."),
    ("2026/12/10/tv-wall-styling-3-modern-looks", None, "No TV wall guide."),
    ("2026/12/10/hallway-runner-3-stylish-looks", "7-entryway-decor-ideas-for-a-great-first-impression", "Hallway runner is entryway decor."),
    ("2026/12/10/elegant-laundry-room-3-fresh-looks", None, "No laundry room guide."),
    ("2026/12/10/staircase-styling-3-beautiful-looks", None, "No staircase guide."),
    ("2026/12/10/breakfast-nook-3-bright-looks", None, "No breakfast nook guide."),
    ("2026/12/10/coffee-bar-at-home-3-stylish-looks", None, "No coffee bar guide."),
    ("2026/12/10/console-table-styling-3-elegant-looks", "7-entryway-decor-ideas-for-a-great-first-impression", "Console table is entryway furniture."),
    ("2026/12/10/window-seat-nook-3-cosy-looks", "7-details-of-a-cozy-reading-nook", "A window seat nook is a reading nook."),
    ("2026/12/10/face-serum-3-ways-to-use-it-for-glowing-skin", "7-ways-to-use-a-vitamin-c-serum", "Closest serum-use guide (the post is about a general face serum)."),
    ("2026/12/10/wall-art-ideas-5-ways-to-style-a-blank-wall", None, "No wall art guide live on the guides site yet (a draft exists in the Casadora Set 3 folder). Map this post once that guide is published."),
    ("2026/12/10/handbag-in-bold-colour-3-striking-looks", None, "No bold-colour handbag guide."),
    ("2026/12/10/freestanding-bath-styling-3-spa-looks", "6-freestanding-tub-ideas-for-a-spa-feel", ""),
    ("2026/12/10/guest-room-welcome-3-warm-looks", "7-guest-bedroom-ideas-that-feel-like-a-hotel", ""),
    ("2026/12/10/layered-bedding-in-colour-3-calm-looks", "7-ways-to-layer-your-bedding-for-a-cozy-bedroom", ""),
    ("2026/12/09/cream-blush-vs-powder-blush-which-one-wins", "cream-blush-vs-powder-blush-which-one-wins", ""),
    ("2026/12/09/6-winter-bag-colours-that-go-with-everything", "6-winter-bag-colours-that-go-with-everything", ""),
    ("2026/12/09/7-living-room-mistakes-that-make-a-small-room-look-smaller", "7-living-room-mistakes-that-make-it-look-smaller", ""),
    ("2026/12/08/how-to-choose-handmade-gifts-that-feel-personal-and-elegant", None, "No handmade gifts guide."),
    ("2026/12/04/how-to-look-elegant-every-day-without-buying-a-whole-new-wardrobe", "7-smart-swaps-to-look-expensive-on-a-budget", "Closest match: looking elegant/expensive without big spending."),
    ("2026/12/04/7-small-changes-that-make-a-living-room-feel-cozy-and-elegant", "8-small-living-room-ideas-that-feel-bigger", "Closest small-living-room guide."),
    ("2026/12/04/a-simple-morning-skincare-routine-for-calm-glowing-skin", "6-steps-for-a-10-minute-morning-beauty-routine", "Morning routine match."),
    ("2026/12/04/winter-elegance-cozy-layers-with-a-polished-finish", "7-coat-styles-for-every-winter", "Closest winter-fashion guide (no knitwear guide exists)."),
    ("2026/12/05/how-to-make-a-small-home-office-feel-calm-and-beautiful", None, "No home office guide."),
    ("2026/12/05/5-elegant-hairstyles-that-take-less-than-10-minutes", None, "No quick-hairstyles guide."),
    ("2026/12/05/capsule-wardrobe-basics-10-pieces-that-work-together", "7-steps-to-build-a-capsule-wardrobe-in-a-week", ""),
    ("2026/12/05/elegant-kitchen-touches-that-make-everyday-cooking-feel-special", "6-kitchen-ideas-that-refresh-your-space", ""),
    ("2026/12/05/7-small-changes-that-make-your-bathroom-look-expensive", "7-ways-to-make-your-bathroom-look-expensive", ""),
    ("2026/12/06/elegant-bathroom-ideas-floating-vanities-walk-in-showers-and-basement-bathrooms", "7-ways-a-floating-vanity-makes-a-small-bathroom-feel-bigger", "Roundup: also link 6-curbless-walk-in-shower-looks-with-frameless-glass and 7-smart-ways-to-add-a-basement-bathroom-anywhere."),
    ("2026/12/06/simple-makeup-for-an-elegant-everyday-look", "6-easy-makeup-steps-for-beginners", ""),
    ("2026/12/07/elegant-bedding-ideas-cooling-sheets-linen-and-a-hotel-style-bed", "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom", "Roundup: also link 7-ways-to-sleep-cooler-on-hot-nights and 7-ways-to-make-your-bed-look-like-a-hotel-bed."),
    ("2026/12/07/elegant-handbag-ideas-vintage-bags-work-totes-and-easy-bag-outfits", "7-elegant-work-totes-for-the-office", "Roundup: also link 7-vintage-style-vegan-leather-bags-that-look-timeless and 7-ways-to-style-a-tote-bag-for-work."),
]

def main():
    guides = {g["slug"]: g for g in json.load(open(os.path.join(ROOT, "data/guides.json"))).values()}
    matched, unmatched = [], []
    for wp, gslug, note in DECISIONS:
        wp_url = f"{BLOG}/{wp}/"
        if gslug:
            g = guides[gslug]
            matched.append((wp_url, f"{SITE}/guides/{gslug}.html",
                            f"Read the full guide: {g['title']}", note))
        else:
            unmatched.append((wp_url, note))
    lines = [
        "# WordPress posts to guides site: backlink mapping",
        "",
        "How to use: in each matched WordPress post, add one link to the matching guide page,",
        "using the link text in the third column. Put it near the end of the post, after the",
        "steps and before or after the Pinterest save link. Do not edit the 18 unmatched posts",
        "until a matching guide exists.",
        "",
        f"Posts checked: {len(DECISIONS)} dated posts from the WordPress sitemap (10 December 2026).",
        f"Matched: {len(matched)}. Unmatched: {len(unmatched)}.",
        "",
        "## Matched posts",
        "",
        "| WordPress post | Guide page | Link text to add | Notes |",
        "|---|---|---|---|",
    ]
    for wp_url, g_url, text, note in matched:
        lines.append(f"| {wp_url} | {g_url} | {text} | {note} |")
    lines += ["", "## Unmatched posts (no real matching guide yet)", ""]
    for wp_url, note in unmatched:
        lines.append(f"- {wp_url} — {note}")
    lines += ["",
              "## Notes",
              "",
              "- 3 posts are roundups covering 3 topics each. They map to one primary guide above,",
              "  and the Notes column lists the other two guides to link as well.",
              "- The wall art post will match once the Casadora Set 3 wall art guide is published",
              "  on the guides site (draft: wall-art-ideas-5-ways-to-style-a-blank-wall).",
              "- The 4 Simpletics posts (gift kit, hair clay, texture powder, sea salt spray) have",
              "  no guides site page. If a men's hair styling guide is written later, map them then.",
              ""]
    out = os.path.join(ROOT, "wp-guide-links.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"matched: {len(matched)}, unmatched: {len(unmatched)}, total: {len(DECISIONS)}")
    print("wrote", out)

if __name__ == "__main__":
    main()
