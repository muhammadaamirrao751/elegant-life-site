"""Magazine-style home page (index.html): photo hero, three category doors, newest guide updates,
shop, trust links, weekly email, calculators and quick answers. Rebuilt on every pipeline run.
"""
import os, datetime

import guides as G
import motion
from bodycheck import BLOCK as BODYCHECK
from htmlutil import heading_ids

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = motion.E
TITLE = "Elegant Life: Timeless Style, Home and Beauty Guides"
DOORS = (("home", "Home decor", "topics/home-decor-ideas.html", "7-ways-to-style-a-cream-sofa"),
         ("fashion", "Fashion", "topics/fashion-style.html", "7-ways-to-style-a-camel-coat"),
         ("beauty", "Beauty", "topics/skincare-routine.html", "7-ways-to-make-your-perfume-last-all-day"))
TOPICS = (("bedroom-ideas", "Bedroom"), ("bathroom-ideas", "Bathroom"), ("living-room-ideas", "Living room"),
          ("kitchen-decor-ideas", "Kitchen"), ("hair-care-tips", "Hair care"), ("makeup-ideas", "Makeup"),
          ("jewellery-ideas", "Jewellery"), ("travel-packing-tips", "Packing"))

CSS = """<style>
.wrap{max-width:1180px}
.hm h2{margin:0 0 .3rem;font-size:2rem}.hm>section{margin:4.5rem 0 0}
.lede{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:3rem;align-items:center;margin-top:2rem!important}
.lede h1{font-size:clamp(2.6rem,6vw,4.4rem);line-height:1.02}
.lede p{font-size:1.1rem;color:var(--muted);max-width:34rem}
.lede img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:18px;display:block}
.acts{display:flex;flex-wrap:wrap;gap:.8rem;margin-top:1.2rem}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--ink)}.btn.ghost:hover{background:var(--ink);color:var(--bg)}
.doors{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.4rem;margin-top:1.2rem}
.door img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:14px;display:block}
.door h3{margin:.8rem 0 0;font-size:1.6rem}.door ul{list-style:none;padding:0;margin:.4rem 0}
.door li{border-top:1px solid var(--line)}.door li a{display:flex;align-items:center;min-height:48px;color:var(--ink);text-decoration:none}
.hm .cards{grid-template-columns:repeat(4,minmax(0,1fr));margin-top:1.2rem}
.chips{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}.chips a{display:inline-flex;align-items:center;min-height:44px;padding:0 1rem;border:1px solid var(--line);border-radius:999px;color:var(--ink);text-decoration:none;background:var(--panel)}
.band{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:2rem}
.trust{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.4rem}.trust h3{margin:0}
.studio{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:2rem;align-items:center}.studio img{width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;border-radius:12px;display:block}
.eb{color:var(--gold);letter-spacing:.3em;text-transform:uppercase;font-size:.75rem}
.disp{text-transform:none}.scr{font-style:italic}
#shop{text-align:center}#shop .sd{color:var(--muted);font-size:.85rem;max-width:52ch;margin:0 auto 16px}
.ag{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;margin:0 auto 40px}.as{display:flex;flex-direction:column;text-decoration:none;color:var(--ink)}
.as img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:12px;display:block}.as small{color:var(--muted)}
.sg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}.sc{display:flex;flex-direction:column;gap:4px}
.sc img{width:100%;height:auto;aspect-ratio:2/3;object-fit:cover;object-position:top;border-radius:12px;display:block}
.sb{align-self:center;display:inline-flex;align-items:center;min-height:44px;font-size:.9rem}
.dk{--bg:#08070c;--ink:#f6eedd;--mute:#b4aa97;--muted:#b4aa97;--gold:#d4af6a;--gold2:#f3dca6;--gold-hi:#f3dca6;--line:rgba(212,175,106,.24);--card:rgba(20,17,28,.6);--panel:#14111c;--pc:#ffe2a8;background:var(--bg);color:var(--ink);border-radius:18px;overflow:hidden}
.dk #bodycheck{padding-top:3rem}.dk a{color:inherit}
.qa details{border-bottom:1px solid var(--line)}.qa summary{cursor:pointer;padding:1rem 0;min-height:44px}.qa summary h3{display:inline;margin:0}
.upd{color:var(--muted);font-size:.8rem}
@media(max-width:860px){.lede,.studio{grid-template-columns:1fr;gap:1.4rem}.doors,.trust{grid-template-columns:1fr}
.hm .cards,.sg{grid-template-columns:repeat(2,minmax(0,1fr))}.ag{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>"""


def _photo(g):
    return motion._hero(g)


def _day(value):
    try:
        d = datetime.date.fromisoformat(value)
    except (TypeError, ValueError):
        return ""
    return f"{d.day} {d:%B %Y}"


def _latest(guides, cat=None):
    pool = [g for g in guides if cat in (None, g["cat"])]
    return sorted(pool, key=lambda g: (g.get("updated") or "", g.get("added") or ""), reverse=True)


def body(guides, qa):
    by = {g["slug"]: g for g in guides}
    lead = by.get(DOORS[0][3]) or guides[0]
    src = _photo(lead)
    hero = (f'<section class="lede"><div>'
            f'<h1>Home, fashion and beauty guides</h1><p class="k">Live elegantly, one simple step at a time</p>'
            f'<p>Elegant Life is a Sydney guides publication founded by Muhammad Aamir Rao. '
            f'Pick a room, an outfit or a routine and follow the short guide.</p>'
            f'<div class="acts"><a class="btn" href="guides/">Browse all guides</a><a class="btn ghost" href="calculators/">Free calculators</a></div></div>'
            f'<a href="guides/{lead["slug"]}.html"><img src="{src}" {motion._srcset(src)}alt="{E(lead["title"])}" width="1800" height="1998" fetchpriority="high"></a></section>')
    doors = ""
    for cat, label, topic, pick in DOORS:
        rows = _latest(guides, cat)
        if not rows:
            continue
        face = by.get(pick) or rows[0]
        links = "".join(f'<li><a href="guides/{g["slug"]}.html">{E(g["title"])}</a></li>' for g in rows[:3])
        doors += (f'<div class="door"><a href="{topic}"><img src="{_photo(face)}" alt="{label} guides" width="600" height="450" loading="lazy" decoding="async"></a>'
                  f'<h3><a href="{topic}">{label}</a></h3><p class="muted">{len(rows)} guides</p><ul>{links}</ul></div>')
    cards = "".join(
        f'<a class="card" href="guides/{g["slug"]}.html"><img src="{g["image"]}" {motion._thumb(g["image"], "(max-width:860px) 45vw, 270px")}width="760" height="1140" alt="{E(g["title"])}" loading="lazy" decoding="async">'
        f'<div><b>{E(g["title"])}</b><span>Updated {_day(g.get("updated") or g.get("added"))}</span></div></a>' for g in _latest(guides)[:8])
    chips = "".join(f'<a href="topics/{s}.html">{n} ideas</a>' if n not in ("Hair care", "Packing") else f'<a href="topics/{s}.html">{n} tips</a>' for s, n in TOPICS)
    trust = ('<section class="band trust">'
             '<div><h3>How guides are written</h3><p>Short steps, sources named where a fact needs one. <a href="editorial-policy.html">Editorial policy</a></p></div>'
             '<div><h3>How we choose products</h3><p>Shop links are affiliate links, at no extra cost to you. <a href="how-we-choose-products.html">Read how we choose</a></p></div>'
             '<div><h3>Who is behind it</h3><p>Founded and edited by Muhammad Aamir Rao in Sydney. <a href="about.html">About Elegant Life</a> · <a href="pinterest-saves-data-study.html">Our Pinterest numbers</a></p></div></section>')
    email = ('<section class="band"><h2>One calm idea a week</h2><p>New guides for style, home and beauty in one short email. Free, and you can unsubscribe any time.</p>'
             '<a class="btn" href="subscribe.html">Join the weekly email</a></section>')
    studio = ('<section class="band studio"><a href="motion.html#studio"><img src="assets/studio/living.jpg" alt="Room Studio living room" width="900" height="999" loading="lazy" decoding="async"></a>'
              '<div><h2>Room Studio</h2><p>See one room in daylight, warm bulbs, candlelight or neon. Repaint the walls and bedding, add decor, then save your look.</p>'
              '<a class="btn" href="motion.html#studio">Open the Room Studio</a></div></section>')
    calcs = f'<section><div class="dk">{BODYCHECK}</div><p><a href="calculators/">See all calculators</a></p></section>'
    return ('<div class="hm">' + hero
            + f'<section><h2>Find your room, outfit or routine</h2><div class="doors">{doors}</div></section>'
            + f'<section><h2>Latest updated guides</h2><div class="cards">{cards}</div></section>'
            + f'<section><h2>Popular topics</h2><div class="chips">{chips}</div></section>'
            + studio + motion._shop(guides) + trust + email + calcs
            + motion._answers(guides, qa) + "</div>")


def write(guides, site, extra_head, qa):
    desc = f"Free step-by-step guides for timeless fashion, an elegant home and simple beauty. Each guide has one rule to remember."
    doc = G.page(TITLE, desc, f"{site}/", CSS + body(guides, qa), [], image=f"{site}/assets/og.jpg")
    doc = doc.replace('property="og:type" content="article"', 'property="og:type" content="website"', 1)
    doc = doc.replace("</head>", '<link rel="sitemap" type="application/xml" href="/sitemap.xml">\n' + extra_head + "</head>", 1)
    doc = doc.replace("</body>", motion.WEBMCP_SCRIPT + "</body>", 1)
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(heading_ids(doc))
