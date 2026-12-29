"""Pages Muse wrote and the owner approved (muse/report.md, 19 December 2026): 16 guides and 2 trust pages.

The copy is in data/muse_pages.json. MORE adds practical detail to the shortest guides.
"""
import glob, html, json, os, re
import cards
import evidence

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "muse_pages.json"), encoding="utf-8"))
PUBLISHED, SHOWN = "2026-12-19", "19 December 2026"

MORE = {
    "messy-bun-hairstyles-for-long-hair": [
        ("What you need", ["One soft hair tie that holds, four to six pins that match your hair colour, and your fingers. A claw clip is a quicker option when you do not want pins pulling."]),
        ("Three easy variations", ["High bun: tie at the crown for a lifted look. Low bun: tie at the nape, which suits work and dinners. Half-up: take only the top section and leave the rest loose, which is the easiest choice for very thick or layered hair."])],
    "sweat-proof-makeup-products-summer-routine": [
        ("What to look for on the label", ["Words such as long-wear, water-resistant, transfer-resistant and non-comedogenic are useful starting points, but none means sweat will have no effect. Water-resistant mascara and liner usually matter most around the eyes."]),
        ("A small touch-up kit", ["Blotting paper, a little pressed powder, your lip colour and a few cotton buds for smudges. Keep the kit out of a hot car, where creams can soften and separate."])],
    "tinted-brow-styling-gel-how-to-use": [
        ("Tinted gel, clear gel or pencil?", ["Tinted gel adds colour and hold to brows that already have hair. Clear gel holds shape without changing colour. A pencil draws in gaps. Many people use a pencil first on sparse spots and gel on top."]),
        ("Removing it and keeping the wand clean", ["Remove brow gel with your usual cleanser or micellar water, without rubbing hard. Close the tube tightly, do not pump the wand, and do not share it."])],
    "low-ponytail-hairstyles-how-to": [
        ("Three finishes to try", ["Sleek: a centre or side parting, a brush and a little smoothing cream. Soft: loosen a few pieces around the face. Wrapped: take a thin section from the tail, wind it over the tie and pin it underneath."]),
        ("Keeping it gentle on your hair", ["Choose a soft, fabric-covered tie and do not pull it painfully tight. Change the position now and then, and take it out before sleeping."])],
    "self-care-rituals-cooling-daily-reset": [
        ("A ten minute version", ["Two minutes: drink a glass of water and open a window or turn on a fan. Three minutes: rinse your face and apply a light moisturiser. Five minutes: sit somewhere shaded with your phone out of reach."]),
        ("When heat is more than discomfort", ["Dizziness, confusion, fainting, a very high temperature or heavy cramping need attention straight away. Move to a cool place and call for medical help."])],
    "aloe-vera-gel-skincare-routine": [
        ("Where aloe fits in the order", ["Cleanse, apply a thin layer of aloe to skin that is still slightly damp, let it settle, then moisturise. In the morning finish with sunscreen. Aloe does not replace either step."]),
        ("Choosing a gel", ["A short ingredient list and no added fragrance make a reaction easier to avoid. Patch test on the inner arm for a few days, and do not use it on deep or infected wounds."])],
    "french-twist-hairstyle-tutorial": [
        ("What you need", ["A brush, long hair pins or a comb slide, a few small grips and a light texture spray. Hair that reaches past the shoulders is easiest to roll."]),
        ("If the twist falls out", ["Cross two pins so they lock into each other, and push them through the fold into the hair against the head. Day-old hair usually holds better than freshly washed hair."])],
}

# Longer sections and questions per article, one JSON file per batch.
for _f in sorted(glob.glob(os.path.join(ROOT, "pipeline", "rich_articles", "*.json"))):
    for _p in DATA["pages"]:
        _x = json.load(open(_f, encoding="utf-8")).get(_p["slug"])
        if _x:
            MORE[_p["slug"]] = MORE.get(_p["slug"], []) + [tuple(s) for s in _x.get("sections", [])]
            _p["faq"] = _p["faq"] + _x.get("faq", [])

CAT = {"home": "Home", "fashion": "Fashion", "beauty": "Beauty"}
DISCLOSURE = ('This page contains an affiliate link. If you buy through it, Elegant Life may earn a commission at no extra cost to you. '
              'Check the shop page for the exact item, size, delivery area and final price. See <a href="../how-we-choose-products.html">how we choose products</a>.')


def _ld(site, url, name, crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate([("Elegant Life", site + "/")] + crumbs + [(name, url)])]}


def _title(path, titles):
    if path in titles:
        return titles[path]
    slug = path.rsplit("/", 1)[1][:-5]
    return slug.replace("-", " ").capitalize()


def index_section():
    items = "".join(f'<li><a href="{p["slug"]}.html">{html.escape(p["title"])}</a></li>' for p in DATA["pages"])
    return f"<h2>New how-to guides</h2><ul>{items}</ul>"


def llms_lines(site):
    return ([f"- [{p['title']}]({site}/guides/{p['slug']}.html): {p['quick']}" for p in DATA["pages"]]
            + [f"- [{XMAS[1]}]({site}/guides/{XMAS[0]}.html): {XMAS[2]}"]
            + [f"- [{STUDY[1]}]({site}/{STUDY[0]}.html): {STUDY[2]}"]
            + [f"- [Editorial policy]({site}/editorial-policy.html): how guides are written, checked and corrected.",
               f"- [How we choose products]({site}/how-we-choose-products.html): how affiliate links are picked and labelled."])


# One data study, approved by the owner on 20 December 2026. Figures are from Pinterest analytics, read on the date shown.
STUDY = ("pinterest-saves-data-study", "Pinterest Saves Are the Signal: 30 Days of Real Numbers",
         "Pinterest saves from a new Australian site: dated 30 day figures for impressions, saves and outbound clicks, what we changed and the limits.")
STUDY_LINKS = ("shimmer-eyeshadow-looks-for-golden-summer-evenings", "living-room-wall-art-ideas-large-abstract-art")
STUDY_ROWS = (("2 December 2026", "728", "0", "0", "0.0", "0.0"), ("14 December 2026", "19,489", "15", "48", "0.8", "2.5"),
              ("17 December 2026", "42,546", "86", "65", "2.0", "1.5"), ("19 December 2026", "48,511", "92", "75", "1.9", "1.5"))


STUDY_FAQ = [
    ("How many Pinterest impressions and saves did the account get?", "In the 30 days to 19 December 2026 it had 48,511 impressions, 92 saves and 75 outbound clicks."),
    ("Which pin was saved the most?", "A shimmer eyeshadow pin, with 3,276 impressions and 17 saves, the most of any pin in the last window."),
    ("Where do the figures come from?", "Pinterest analytics for Elegant Life's own account. The last window is a real-time estimate on a UTC basis, so it may change."),
    ("Do these numbers apply to other accounts?", "No. They show what happened on one new Australian account with home, fashion and beauty pins, not what will happen elsewhere."),
]


def write_study(site, page, person, org):
    slug, title, desc = STUDY
    url = f"{site}/{slug}.html"
    head = ("30 days to", "Impressions", "Saves", "Outbound clicks", "Saves per 1,000", "Clicks per 1,000")
    rows = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in STUDY_ROWS)
    table = ('<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Table of the numbers"><table style="border-collapse:collapse;width:100%;font-size:.9rem" cellpadding="8" border="1">'
             "<thead><tr>" + "".join(f'<th scope="col">{h}</th>' for h in head) + f"</tr></thead><tbody>{rows}</tbody></table></div>")
    body = f"""<p class="crumbs"><a href="./">Home</a> › Pinterest saves data study</p>
<h1>Pinterest saves are the signal</h1>
<p class="muted">By Muhammad Aamir Rao. Published {SHOWN.replace("19", "20")}. Source: Pinterest analytics for our own account.</p>
<p class="tldr"><b>Quick answer:</b> In the 30 days to 19 December 2026, our new Pinterest account had 48,511 impressions, 92 saves and 75 outbound clicks. On 2 December it had 728 impressions in 30 days and no saves.</p>
<h2>Method and sample</h2>
<p>Figures come from Pinterest analytics for one account, our own. Each row in the table is a 30 day window ending on the date shown. The windows overlap, so the rows must not be added together. Saves and clicks per 1,000 impressions let windows of different size be compared.</p>
<p>On 2 December our Pinterest account had 728 impressions in 30 days and not one save. People looked. Nobody kept anything.</p>
<p>In the 30 days to 19 December the same account had 48,511 impressions, 92 saves and 75 outbound clicks. Still small. But the shape changed, and the shape is the useful part.</p>
<h2>The numbers</h2>
{table}
<p>The last row covers 19 November to 19 December 2026. It is a Pinterest real-time estimate on a UTC basis, so it may change.</p>
<h2>Why saves matter to us</h2>
<p>A click says a picture looked good for a moment. A save says someone wants it again: with a tape measure in hand, or before a night out. We now plan for the second person.</p>
<p>What got saved was rarely the prettiest room. Beauty looks people could copy got kept. A shimmer eyeshadow pin reached 3,276 impressions and 17 saves, the most of any pin in the last window, ahead of home pins we spent longer on.</p>
<h2>What we changed</h2>
<p>Every image now has to carry an idea a reader can copy without clicking first. Outfits are shown from the front, because a back view hides the clothes. Rooms show one clear measurement or layout choice.</p>
<h2>What did not work</h2>
<p>Volume on its own. We posted a lot in early December and saves stayed at zero while pins pointed at boards instead of guides. Linking pins to a real page mattered. So did titles people actually search for.</p>
<h2>Limits</h2>
<p>This is one new Australian account with home, fashion and beauty mixed together. The 30 day windows overlap, saves and clicks are small numbers, and the rates will move. These figures show what happened here, not what will happen elsewhere, and they say nothing about revenue.</p>
<h2>Common questions</h2>{"".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in STUDY_FAQ)}
<h2>Quoting these figures</h2>
<p>You can quote the numbers above with their dates and a link to this page. For a newer window, <a href="contact.html">contact us</a>.</p>
<p>Read next: <a href="guides/{STUDY_LINKS[0]}.html">shimmer eyeshadow looks</a> and <a href="guides/{STUDY_LINKS[1]}.html">living room wall art ideas</a>.</p>"""
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Pinterest saves are the signal", "description": desc,
           "datePublished": "2026-12-20", "dateModified": "2026-12-22", "author": person, "publisher": org, "mainEntityOfPage": url},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in STUDY_FAQ]},
          _ld(site, url, "Pinterest saves data study", [])]
    open(os.path.join(ROOT, slug + ".html"), "w", encoding="utf-8").write(page(title, desc, url, body, ld))


def founder_html():
    return ('<h2 id="founder">About the founder</h2>' + "".join(f"<p>{html.escape(x)}</p>" for x in DATA["founder"])
            + '<p><a href="editorial-policy.html">Editorial policy</a> · <a href="how-we-choose-products.html">How we choose products</a></p>')


# Pictures: the site's own pin images, or the pin a page was written for. A page with no true match has none.
PICS = {
    "sweat-proof-makeup-products-summer-routine": ("assets/pins/aaf3b2f53a93/cover.webp", "Woman getting ready at a sunlit dressing table with makeup products"),
    "tinted-brow-styling-gel-how-to-use": ("assets/pins/1503830e7fb4/cover.webp", "Close view of a neatly groomed eyebrow"),
    "low-ponytail-hairstyles-how-to": ("assets/pins/81ffdb626a03/cover.webp", "Woman with a sleek low ponytail and gold hoop earrings"),
    "self-care-rituals-cooling-daily-reset": ("assets/pins/58aafd81cfaf/cover.webp", "Woman applying cream to her face beside a sunny window"),
    "aloe-vera-gel-skincare-routine": ("assets/pins/54369bdb1035/cover.webp", "Woman applying a skincare product to her cheek"),
    "living-room-wall-art-ideas-large-abstract-art": ("assets/pins/9a586b2e8c23/cover.webp", "Bright living room with abstract art on the wall"),
    "rattan-pendant-light-for-dining-room": ("assets/pins/84db66b2b512/cover.webp", "Rattan pendant light over a set dining table"),
    "outfit-ideas-for-women-with-glasses": ("assets/pins/fd67a85e6c7c/cover.webp", "Woman in glasses and a cream blazer"),
    "comfortable-walking-shoes-for-dresses": ("assets/pins/cac2c1795f9f/cover.webp", "Woman in a cream dress and flat sandals walking in a sunny street"),
    "how-to-use-hair-texture-spray-for-men": ("assets/pins/5b238905ef94/cover.webp", "Man with textured hair holding a spray bottle by the sea"),
    "shimmer-eyeshadow-looks-for-golden-summer-evenings": ("https://i.pinimg.com/736x/ed/e0/4c/ede04cccb2f7d7d01f6569487940d09c.jpg", "Gold shimmer eyeshadow with winged liner"),
    "glossy-lip-looks-for-fresh-summer-shine": ("https://i.pinimg.com/736x/d6/d4/97/d6d4975c6fb9c5341fcabd25363f50f5.jpg", "Glossy berry pink lips"),
}


# Hand-written search descriptions, 140 to 160 characters, so none is cut off mid-sentence.
DESC = {
    "aloe-vera-gel-skincare-routine": "Aloe vera gel skincare routine: apply a pea-sized amount after cleansing, let it dry, then seal with cream for a fresh, hydrated feel. Patch test first.",
    "comfortable-walking-shoes-for-dresses": "Comfortable walking shoes for dresses: choose real cushioning, a sole that grips and a simple shape, so you can walk all day and the outfit still works.",
    "earring-stack-ideas-whole-ear": "Earring stack ideas for the whole ear: put the largest hoop first, add smaller pieces and leave a gap, so the gold or silver stack looks styled, not busy.",
    "french-twist-hairstyle-tutorial": "French twist hairstyle tutorial: gather, roll upward and pin into the base, for a polished summer style that stays in place and keeps hair off your neck.",
    "glossy-lip-looks-for-fresh-summer-shine": "Glossy lip looks start with smooth lips and a clean edge. Prepare them first, then add gloss, for fresh summer shine that does not slide around by lunch.",
    "how-to-use-hair-texture-spray-for-men": "How to use hair texture spray for men: mist dry hair from 20 to 30 cm away, then work it through with your fingers for lift and hold without any crunch.",
    "keratin-hair-mask-at-home": "Keratin hair mask at home: shampoo, squeeze out water, apply to mid-lengths and ends, time it as the jar says and rinse well for a smooth, glossy finish.",
    "living-room-wall-art-ideas-large-abstract-art": "Living room wall art ideas: choose large abstract art about two thirds as wide as the sofa and hang it near eye level, so the room looks calm and balanced.",
    "low-ponytail-hairstyles-how-to": "Low ponytail hairstyles: part, smooth and tie at the nape, then wrap a small section over the tie for a sleek, calm look that works with summer dresses.",
    "messy-bun-hairstyles-for-long-hair": "Messy bun hairstyles for long hair: gather high, twist, pin the ends and loosen a few pieces, for a secure, relaxed bun in about three minutes a day.",
    "outfit-ideas-for-women-with-glasses": "Outfit ideas for women with glasses: start with the frame, then pair cat-eye, round or bold styles with simple pieces, so the whole look feels considered.",
    "rattan-pendant-light-for-dining-room": "Rattan pendant light for a dining room: hang it 75 to 90 cm above the table and size it to the tabletop, for warm light and texture that feel in scale.",
    "self-care-rituals-cooling-daily-reset": "Self care rituals for hot days: cool your face, walk in shade and drink water before your phone, so one small daily reset is easy to repeat all summer.",
    "shimmer-eyeshadow-looks-for-golden-summer-evenings": "Shimmer eyeshadow looks, step by step: put shimmer on the lid and keep the rest quiet, for a golden summer evening look that is soft, bright and wearable.",
    "sweat-proof-makeup-products-summer-routine": "Sweat proof makeup works best in thin layers: light moisturiser, primer where you shine, a set T-zone, so your makeup has a better chance in the heat.",
    "tinted-brow-styling-gel-how-to-use": "Tinted brow styling gel: wipe the wand, brush brows up and then across, and use two light coats for soft colour and hold without stiff, heavy brows.",
}


def _whole(text, limit=160):
    """As many whole sentences as fit."""
    out = ""
    for s in re.split(r"(?<=[.!?]) ", text):
        if len(out) + len(s) + 1 > limit:
            break
        out = (out + " " + s).strip()
    return out or text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "."


# Search titles of 60 characters or fewer; the heading on the page keeps the full wording.
SHORT = {
    "sweat-proof-makeup-products-summer-routine": "Sweat Proof Makeup Products: A Summer Routine",
    "keratin-hair-mask-at-home": "Keratin Hair Mask Treatment at Home: Steps and Timing",
    "living-room-wall-art-ideas-large-abstract-art": "Living Room Wall Art Ideas: Large Abstract Art",
    "outfit-ideas-for-women-with-glasses": "Outfit Ideas for Women With Glasses | Elegant Life",
    "rattan-pendant-light-for-dining-room": "Rattan Pendant Light for Dining Rooms: Height and Size",
    "shimmer-eyeshadow-looks-for-golden-summer-evenings": "Shimmer Eyeshadow Looks for Summer Evenings",
}


# One essential Christmas page, ordered by the owner's team on 21 December 2026. It matches six pin themes.
XMAS = ("christmas-diy-decorations", "Christmas DIY Decorations for an Australian Summer",
        "Six easy Christmas DIY decorations for a warm Australian summer: orange garland, salt dough ornaments, paper stars, candy jars, candy canes and swag.")
XMAS_QUICK = "Start with the project that suits your time: paper stars and chains take an evening, dried orange and salt dough pieces need a few hours of low heat, and jar gifts and candy canes take minutes."
XMAS_INTRO = [
    "A summer Christmas asks different things of decorations. Rooms are warm, windows are open, and fresh greenery and chocolate do not last long. The six projects here use paper, fruit, flour, jars and foam, so they cope better with heat and can be made with children beside you.",
    "You do not need a craft room. A kitchen table, scissors, string and an oven cover most of it. Make two or three of these rather than all six, and repeat the same two or three colours so the house looks planned.",
]
XMAS_PROJECTS = [
    ("Dried orange garland", "A few hours, mostly waiting",
     ["4 oranges", "a sharp knife and board (adult job)", "baking paper and a tray", "kitchen string or thin ribbon", "a large blunt needle"],
     ["Slice the oranges about 5 mm thick and pat both sides dry with a towel.", "Lay the slices flat on a lined tray with space between them.", "Dry in a low oven, about 100 degrees, turning every half hour until leathery and no longer sticky. This often takes two to three hours.", "Cool completely, then thread the string through each slice near the rind, knotting between slices so they stay spaced."],
     "Even slices matter more than perfect ones. If a slice is still soft in the middle, give it more time, because damp fruit can grow mould. Hang the garland out of direct sun and away from steam. Bay leaves or cinnamon sticks tied between the slices add texture."),
    ("Salt dough ornaments", "One afternoon",
     ["2 cups plain flour", "1 cup salt", "about 1 cup water", "cookie cutters or a glass", "a straw for the hanging hole", "string, and paint if you like"],
     ["Mix flour and salt, then add water a little at a time until the dough holds together without sticking.", "Roll to about 5 mm and cut shapes.", "Press the straw through the top of each shape to make a hole.", "Bake at about 100 degrees for two to three hours, turning once, until hard right through. Cool, paint and thread."],
     "Salt dough is not food. Keep it away from young children's mouths and from pets, because that much salt is harmful to dogs and cats. Press a sprig of rosemary or a lace scrap into the dough before baking for a pattern without paint. Store the ornaments somewhere dry, as humidity softens them."),
    ("Paper stars and paper chain", "One evening",
     ["coloured or brown paper", "scissors", "a glue stick or tape", "a ruler", "string"],
     ["For the chain, cut strips about 3 cm wide and 20 cm long.", "Loop one strip and glue it closed, thread the next through it and repeat.", "For a star, fold a square in half twice and then on the diagonal, cut a point at the open end and unfold.", "Layer two stars with one turned slightly, glue the centres and hang."],
     "Paper is the best choice for renters and for small homes: it weighs little, comes down easily and recycles. Stick to two colours plus white. Count the days with the chain by making one link for each day left, and remove one each morning. Keep paper away from lamps, heaters and any flame."),
    ("Candy jar host gifts", "Ten minutes a jar",
     ["clean glass jars with lids", "wrapped sweets", "a circle of fabric or paper for each lid", "ribbon", "a paper tag"],
     ["Wash and dry the jars completely.", "Fill with wrapped sweets in one or two colours.", "Cover the lid with the fabric circle and tie the ribbon around it.", "Add a tag with the name and what is inside."],
     "Wrapped sweets stay cleaner and stick together less than loose ones in warm weather. Avoid chocolate if the jar will sit in a car. Write any common allergens on the tag, or keep the original wrappers so your host can check. A small jar given well looks better than a large one half full."),
    ("Pool noodle candy canes", "Twenty minutes a pair",
     ["white pool noodles", "red tape", "stiff wire or an old coat hanger", "scissors or a craft knife (adult job)"],
     ["Push the wire through the hollow centre of the noodle, leaving a little spare at each end.", "Wind red tape around the noodle in an even spiral.", "Bend the top into a hook.", "Tuck the wire ends inside and tape over them so nothing is sharp."],
     "These are light, cheap to make and safe to bump into on a veranda or beside the front door. Stand them in a pot of pebbles or tie them to a post. Outdoors, secure them well, because foam blows away in a summer storm, and bring them in on very windy days so they do not end up in a neighbour's yard."),
    ("Railing or stair swag", "Half an hour",
     ["a length of jute rope or sturdy ribbon", "dried or artificial leaves", "paper stars or orange slices from above", "soft ties or ribbon"],
     ["Measure the rail and cut the rope longer than it, to allow for the drape.", "Tie the rope to the rail at even points, letting it dip between them.", "Attach leaves, stars or slices, spacing them evenly.", "Check that the handrail can still be gripped all the way along."],
     "Keep the decoration on the outer side of the rail or below it. A swag that covers the place where hands go is a fall risk, especially for older visitors. Use soft ties instead of nails or tape that lifts paint. Choose dried or artificial leaves in hot weather, as cut greenery browns quickly."),
]
XMAS_MORE = [
    ("Keeping one look across the house", "Pick a base and one accent: kraft paper with white, or white with red, or green with natural string. Use the base for large pieces such as chains and swags and the accent for small ones. Put the fullest decoration where people arrive, then keep other rooms simple. One strong spot by the door reads better than small pieces on every surface."),
    ("A plan for the last few days", "Make the things that need heat first, in the cool of the morning, so the oven is off before the day warms up. Do paper work in the afternoon with children. Fill jars the night before you visit. Hang outdoor pieces on a still day. Our days until Christmas countdown shows how long you have left."),
    ("Storing them for next year", "Let everything dry fully, wrap ornaments in paper and keep them in a lidded box in a dry cupboard, not a hot shed or roof space. Check dried fruit and salt dough for mould or softness before you reuse them, and throw away anything that has spoiled."),
]
XMAS_FAQ = [
    ("What Christmas decorations can I make at home in summer?", "Paper stars and chains, dried orange garlands, salt dough ornaments, jar gifts, foam candy canes and a rope swag all work in warm weather."),
    ("How long does it take to dry orange slices?", "Often two to three hours in a low oven, turning every half hour. It depends on the thickness of the slices and your oven."),
    ("Is salt dough safe for children and pets?", "Children can shape it with supervision, but it must not be eaten. Keep it away from pets, as the salt can harm them."),
    ("Which Christmas DIY is quickest?", "The candy jar gift takes about ten minutes, and a short paper chain is nearly as fast."),
    ("How can I decorate without damaging a rental?", "Use string, soft ties and removable tape, hang light paper pieces and test tape on a hidden spot first."),
]


def write_xmas(site, page, person, org):
    slug, title, desc = XMAS
    url = f"{site}/guides/{slug}.html"
    e = html.escape
    body = [f'<p class="crumbs"><a href="../">Home</a> › <a href="./">Guides</a> › Home decor</p>\n<p class="k">Elegant Home · Christmas guide</p>\n<h1>{e(title)}</h1>',
            f'<p class="tldr"><b>Quick answer:</b> {e(XMAS_QUICK)}</p>'] + [f"<p>{e(p)}</p>" for p in XMAS_INTRO]
    body.append('<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%" cellpadding="8" border="1"><tr><th scope="col">Project</th><th scope="col">Time</th></tr>'
                + "".join(f'<tr><th scope="row">{e(n)}</th><td>{e(t)}</td></tr>' for n, t, *_ in XMAS_PROJECTS) + "</table></div>")
    for n, t, need, steps, note in XMAS_PROJECTS:
        body.append(f'<h2>{e(n)}</h2><p><b>Time:</b> {e(t)}. <b>You need:</b> {e(", ".join(need))}.</p><ol class="steps">'
                    + "".join(f"<li>{e(s)}</li>" for s in steps) + f"</ol><p>{e(note)}</p>")
    body += [f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in XMAS_MORE]
    body.append("<h2>Common questions</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in XMAS_FAQ))
    body.append('<h2>Read next</h2><ul class="list"><li><a href="../calculators/days-until-christmas-calculator.html">Days until Christmas calculator</a></li>'
                '<li><a href="7-entryway-decor-ideas-for-a-great-first-impression.html">Entryway decor ideas</a></li>'
                '<li><a href="7-steps-to-refresh-your-home-for-the-weekend.html">Refresh your home for the weekend</a></li></ul>')
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": "2026-12-22",
           "dateModified": "2026-12-22", "author": person, "publisher": org, "mainEntityOfPage": url, "image": site + "/assets/og.jpg"},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in XMAS_FAQ]},
          _ld(site, url, title, [("Guides", site + "/guides/")])]
    open(os.path.join(ROOT, "guides", slug + ".html"), "w", encoding="utf-8").write(
        page("Christmas DIY Decorations: 6 Summer Ideas", desc, url, "\n".join(body), ld, prefix="../"))
    return slug + ".html"


def write(guides, site, page, person):
    """Returns the guide file names written, so the builder does not remove them."""
    org = {"@type": "Organization", "name": "Elegant Life", "url": site + "/"}
    titles = {f"/guides/{g['slug']}.html": g["title"] for g in guides}
    titles.update({f"/guides/{p['slug']}.html": p["title"] for p in DATA["pages"]})
    names = {write_xmas(site, page, person, org)}
    for p in DATA["pages"]:
        url = f"{site}/guides/{p['slug']}.html"
        desc = DESC.get(p["slug"]) or _whole(p["quick"])
        text = ""
        for head, paras in p["sections"] + MORE.get(p["slug"], []):
            text += (f"<h2>{html.escape(head)}</h2>" if head else "") + "".join(f"<p>{html.escape(x)}</p>" for x in paras)
        text += "<h2>Common questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in p["faq"])
        shop = ""
        if "shop" in p:
            label, link = p["shop"]
            code = f"<p>{html.escape(p['code'])}</p>" if "code" in p else ""
            shop = (f'<div class="rule" id="shop"><p class="muted"><small>{DISCLOSURE}</small></p>'
                    f'<p><a class="btn" href="{html.escape(link)}" target="_blank" rel="sponsored nofollow noopener">{html.escape(label)} (affiliate link)</a></p>{code}{cards.cards(p["slug"])}</div>')
        near = "".join(f'<li><a href="..{u}">{html.escape(_title(u, titles))}</a></li>' for u in p["links"]
                       if os.path.exists("\\\\?\\" + os.path.join(ROOT, *u.strip("/").split("/")) if os.name == "nt" else os.path.join(ROOT, u.strip("/")))
                       or u in titles)
        ld = [
            {"@context": "https://schema.org", "@type": "Article", "headline": p["title"][:110], "description": desc, "datePublished": PUBLISHED,
             "dateModified": PUBLISHED, "author": person, "publisher": org, "mainEntityOfPage": url, "image": site + "/assets/og.jpg"},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
            _ld(site, url, p["title"], [("Guides", site + "/guides/")]),
        ]
        cat = CAT[p["cat"]]
        picture, og = "", None
        if p["slug"] in PICS:
            src, alt = PICS[p["slug"]]
            og = src if src.startswith("http") else f"{site}/{src}"
            ld[0]["image"] = og
            picture = (f'<p><img src="{src if src.startswith("http") else "../" + src}" alt="{html.escape(alt)}" width="760" height="1140" loading="lazy" decoding="async" '
                       'style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;border-radius:14px"></p>')
        body = f"""<p class="crumbs"><a href="../">Home</a> › <a href="./">Guides</a> › {cat}</p>
<p class="k">Elegant {cat} · Guide</p>
<h1>{html.escape(p['title'])}</h1>
<p class="tldr"><b>Quick answer:</b> {html.escape(p['quick'])}</p>
{picture}
{shop}
{text}{evidence.table_html(p['slug'])}{evidence.source_html_for(p['slug'])}
<h2>Read next</h2><ul>{near}</ul>
{'<p><a href="../pinterest-saves-data-study.html">What our readers save on Pinterest: the numbers</a></p>' if p["slug"] in STUDY_LINKS else ''}
<p class="muted">Muhammad Aamir Rao is the founder of <a href="../about.html">Elegant Life</a>. Published and updated {SHOWN}. <a href="../editorial-policy.html">Editorial policy</a>.</p>"""
        open(os.path.join(ROOT, "guides", p["slug"] + ".html"), "w", encoding="utf-8").write(
            page(SHORT[p["slug"]] if p["slug"] in SHORT else p["title"] if len(p["title"]) > 45 else p["title"] + " | Elegant Life", desc, url, body, ld, og, prefix="../"))
        names.add(p["slug"] + ".html")
    for name, title, paras, desc, links in (
            ("editorial-policy", "Editorial policy", DATA["editorial"], "How Elegant Life guides are written, checked, updated and corrected, including the use of AI tools and illustrations.",
             '<a href="about.html">About</a> · <a href="contact.html">Contact</a> · <a href="how-we-choose-products.html">How we choose products</a>'),
            ("how-we-choose-products", "How we choose products", DATA["choose"], "How Elegant Life picks affiliate products and shops, how links are labelled and what to check before you buy.",
             '<a href="editorial-policy.html">Editorial policy</a> · <a href="about.html">About</a>')):
        url = f"{site}/{name}.html"
        ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "author": person, "publisher": org, "dateModified": PUBLISHED},
              _ld(site, url, title, [])]
        body = (f'<p class="crumbs"><a href="./">Home</a> › {title}</p><h1>{title}</h1>' + "".join(f"<p>{html.escape(x)}</p>" for x in paras)
                + f'<p>{links}</p><p class="muted">Updated {SHOWN}.</p>')
        open(os.path.join(ROOT, name + ".html"), "w", encoding="utf-8").write(page(f"{title} | Elegant Life", desc, url, body, ld))
    write_study(site, page, person, org)
    return names
