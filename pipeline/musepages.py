"""Pages Muse wrote and the owner approved (muse/report.md, 19 December 2026): 16 guides and 2 trust pages.

The copy is in data/muse_pages.json. MORE adds practical detail to the shortest guides.
"""
import html, json, os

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
            + [f"- [Editorial policy]({site}/editorial-policy.html): how guides are written, checked and corrected.",
               f"- [How we choose products]({site}/how-we-choose-products.html): how affiliate links are picked and labelled."])


def founder_html():
    return ('<h2 id="founder">About the founder</h2>' + "".join(f"<p>{html.escape(x)}</p>" for x in DATA["founder"])
            + '<p><a href="editorial-policy.html">Editorial policy</a> · <a href="how-we-choose-products.html">How we choose products</a></p>')


def write(guides, site, page, person):
    """Returns the guide file names written, so the builder does not remove them."""
    org = {"@type": "Organization", "name": "Elegant Life", "url": site + "/"}
    titles = {f"/guides/{g['slug']}.html": g["title"] for g in guides}
    titles.update({f"/guides/{p['slug']}.html": p["title"] for p in DATA["pages"]})
    names = set()
    for p in DATA["pages"]:
        url = f"{site}/guides/{p['slug']}.html"
        desc = p["quick"] if len(p["quick"]) <= 160 else p["quick"][:157].rsplit(" ", 1)[0] + "..."
        text = ""
        for head, paras in p["sections"] + MORE.get(p["slug"], []):
            text += (f"<h2>{html.escape(head)}</h2>" if head else "") + "".join(f"<p>{html.escape(x)}</p>" for x in paras)
        text += "<h2>Common questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in p["faq"])
        shop = ""
        if "shop" in p:
            label, link = p["shop"]
            code = f"<p>{html.escape(p['code'])}</p>" if "code" in p else ""
            shop = (f'<div class="rule" id="shop"><p class="muted"><small>{DISCLOSURE}</small></p>'
                    f'<p><a class="btn" href="{html.escape(link)}" target="_blank" rel="sponsored nofollow noopener">{html.escape(label)} (affiliate link)</a></p>{code}</div>')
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
        body = f"""<p class="crumbs"><a href="../">Home</a> › <a href="./">Guides</a> › {cat}</p>
<p class="k">Elegant {cat} · Guide</p>
<h1>{html.escape(p['title'])}</h1>
<p class="tldr"><b>Quick answer:</b> {html.escape(p['quick'])}</p>
{shop}
{text}
<h2>Read next</h2><ul>{near}</ul>
<p class="muted">Muhammad Aamir Rao is the founder of <a href="../about.html">Elegant Life</a>. Published and updated {SHOWN}. <a href="../editorial-policy.html">Editorial policy</a>.</p>"""
        open(os.path.join(ROOT, "guides", p["slug"] + ".html"), "w", encoding="utf-8").write(
            page(p["title"] if len(p["title"]) > 45 else p["title"] + " | Elegant Life", desc, url, body, ld, None, prefix="../"))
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
    return names
