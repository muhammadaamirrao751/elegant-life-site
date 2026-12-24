import email.utils
"""Build index.html from template/index.template + data/pins.json."""
import json, html, os, re, datetime
from htmlutil import heading_ids
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://elegantlifeguides.com")
PINTEREST = "https://www.pinterest.com/raotraders429/"
BLOG = "https://elegantlifeofficial.wordpress.com/"
CATS = [("beauty", "Beauty"), ("fashion", "Fashion"), ("home", "Home")]

def _dims(rel):
    try:
        from PIL import Image
        return Image.open(os.path.join(ROOT, rel)).size
    except Exception:
        return (736, 1104)

def guide_html(p):
    return f'''          <a class="guide fadein" data-cat="{p["cat"]}" href="{html.escape(p["href"])}" target="_blank" rel="noopener">
            <div class="gimg"><img src="{p["image"]}" width="{_dims(p["image"])[0]}" height="{_dims(p["image"])[1]}" alt="{html.escape(p["alt"])}" loading="lazy" decoding="async" /><span class="glare" aria-hidden="true"></span><span class="live">Live pin</span><span class="view" aria-hidden="true">View full size</span></div>
            <div class="gbody">
              <span class="gtag">{html.escape(p["tag"])}</span>
              <h3>{html.escape(p["title"])}</h3>
              <p class="gmeta">{p["meta_html"]}</p>
            </div>
          </a>'''

def library_html(guides, question, answer_text, snippet_answer=None):
    if not guides: return ""
    short = snippet_answer or answer_text
    items = "".join(f'''
          <details><summary>{html.escape(question(g["head"]))}</summary>
            <p class="ans">{html.escape(short(g))} <a href="guides/{g["slug"]}.html">Read the full guide →</a></p></details>''' for g in guides[:10])
    return f'''      <section id="answers">
        <div class="sec-head fadein">
          <h2>Quick Answers</h2>
          <div class="rule"></div>
        </div>
        <div class="qa fadein">{items}
        </div>
        <p class="more"><a href="guides/">Browse all {len(guides)} guides</a></p>
        <p class="upd">Updated <time datetime="{datetime.date.today().isoformat()}">{datetime.date.today().strftime("%-d %B %Y")}</time></p>
      </section>
'''

def guides_live():
    """How many guide pages exist, counted from the files, so the number can never go stale."""
    return len([f for f in os.listdir(os.path.join(ROOT, "guides")) if f.endswith(".html") and f != "index.html"])


def write_llms(guides, answer_text):
    """llms.txt: a plain summary that AI assistants can read and quote."""
    lines = ["# Elegant Life", "",
             "> Elegant Life publishes simple, numbered home decor, fashion and beauty guides on Pinterest. "
             "Each guide gives 5-7 practical steps and one rule, written on the image itself.", "",
             f"- Website: {SITE}/", f"- About: {SITE}/about.html", f"- Pinterest: {PINTEREST}", f"- Blog (full articles): {BLOG}", f"- All guides: {SITE}/guides/", f"- Home calculators (rug, curtain, paint, wallpaper): {SITE}/calculators/", f"- Calorie calculator (calories, TDEE, protein, BMI): {SITE}/wellness/calorie-calculator.html", f"- What is a calorie deficit: {SITE}/wellness/what-is-a-calorie-deficit.html", f"- TDEE explained: {SITE}/wellness/tdee-explained.html", f"- Bedroom ideas (topic page): {SITE}/topics/bedroom-ideas.html", f"- Bathroom ideas (topic page): {SITE}/topics/bathroom-ideas.html", f"- Living room ideas (topic page): {SITE}/topics/living-room-ideas.html", f"- Skincare routine (topic page): {SITE}/topics/skincare-routine.html",
             f"- Full text of every guide: {SITE}/llms-full.txt", "",
             "## Brand facts", "",
             "- Name: Elegant Life",
             "- Founder: Muhammad Aamir Rao, Sydney",
             "- Substack: https://elegantlifeguides.substack.com",
             "- This file lists the homepage, about and contact pages, all guides, trust pages and selected calculators. The full page list is in sitemap.xml.",
             "- What: free step-by-step guides for home decor, fashion and beauty",
             "- Format: 5-7 numbered tips plus one rule, written on each Pinterest image and written out in full on this site",
             "- Pinterest boards: Elegant Home Decor Ideas, Elegant Outfit Ideas & Fashion Tips, Elegant Beauty & Skincare Tips",
             f"- Guides on this site: {guides_live()} (counted from the live pages)", "", "## Guides", ""]
    for g in guides:
        lines.append(f"- [{g['title']}]({SITE}/guides/{g['slug']}.html): {answer_text(g)}")
    import musepages
    lines += musepages.llms_lines(SITE)
    import worldcalc
    lines += ["", "## Country, event and carbon footprint calculators", ""] + [f"- [{c[1]}]({SITE}/calculators/{c[0]}.html): {c[3]}" for c in worldcalc.CALCS]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

def write_feed(guides):
    """RSS feed of the newest guides."""
    items = ""
    for x in sorted(guides, key=lambda x: x["added"], reverse=True)[:30]:
        url = f'{SITE}/guides/{x["slug"]}.html'
        day = datetime.date.fromisoformat(x["added"])
        stamp = email.utils.format_datetime(datetime.datetime(day.year, day.month, day.day, tzinfo=datetime.timezone.utc))
        items += (f"<item><title>{html.escape(x['title'])}</title><link>{url}</link><guid>{url}</guid>"
                  f"<pubDate>{stamp}</pubDate><description>{html.escape(x['title'])}: a step-by-step guide from Elegant Life.</description></item>\n")
    open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Elegant Life</title>'
        f"<link>{SITE}/</link><description>New home, fashion and beauty guides.</description><language>en</language>\n{items}</channel></rss>\n")


def write_ai_files(guides, question, answer_text):
    """Small discovery files some AI crawlers and GEO checkers look for."""
    about = "Free step-by-step home decor, fashion and beauty guides, each with one rule to remember."
    for d in (".well-known", "ai"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    open(os.path.join(ROOT, ".well-known/ai.txt"), "w").write(f"User-Agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    files = {
        "summary": {"name": "Elegant Life", "description": about, "url": SITE + "/", "about": SITE + "/about.html"},
        "faq": {"faqs": [{"question": question(x["head"]), "answer": answer_text(x), "url": f'{SITE}/guides/{x["slug"]}.html'} for x in guides[:10]]},
        "service": {"name": "Elegant Life", "description": about, "url": SITE + "/",
                    "capabilities": ["Home decor guides", "Fashion guides", "Beauty guides", "Free weekly email"]},
    }
    for name, data in files.items():
        with open(os.path.join(ROOT, f"ai/{name}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)

def write_llms_full(guides, answer_text):
    """llms-full.txt: the complete text of every guide, so AI assistants can read and quote it."""
    lines = ["# Elegant Life — Full Guide Text", "",
             "> The complete text of every Elegant Life guide: each guide's quick answer, all numbered steps and its rule.",
             "",
             f"- Website: {SITE}/",
             f"- Blog (full articles): {BLOG}",
             f"- Guides on this site: {guides_live()}. This file has the text of {len(guides)} of them.",
             "",
             "## Brand facts",
             "",
             "- Name: Elegant Life",
             "- Founder: Muhammad Aamir Rao, Sydney",
             "- Substack: https://elegantlifeguides.substack.com",
             "- This file lists the homepage, about and contact pages, all guides, trust pages and selected calculators. The full page list is in sitemap.xml.",
             "- What: free step-by-step guides for home decor, fashion and beauty",
             "- Format: 5-7 numbered tips plus one rule, written on each Pinterest image and written out in full on this site",
             ""]
    for g in guides:
        lines.append(f"## {g['title']}")
        lines.append("")
        lines.append(f"Link: {SITE}/guides/{g['slug']}.html")
        lines.append(f"Quick answer: {answer_text(g)}")
        lines.append("")
        for n, s in enumerate(g["steps"], 1):
            lines.append(f"{n}. {s}")
        if g["rule"]:
            lines.append("")
            lines.append(f"The rule: {g['rule']}.")
        lines.append("")
    open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(lines))

def seo_block(pins, guides=(), question=None, answer_text=None):
    """Structured data so Google understands the brand and the featured guides."""
    data = [
        {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "Elegant Life", "url": SITE + "/",
         "logo": SITE + "/assets/og.jpg", "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "url": SITE + "/contact.html"},
         "description": "Free step-by-step home decor, fashion and beauty guides, published on Pinterest.",
         "sameAs": [PINTEREST, BLOG] + [PINTEREST + b + "/" for b in ("elegant-home-decor-ideas", "elegant-outfit-ideas-fashion-tips", "elegant-beauty-skincare-tips")]},
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Elegant Life", "url": SITE + "/",
         "description": "Home decor, fashion and beauty guides, explained on the image."},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Featured guides", "numberOfItems": len(pins), "itemListOrder": "https://schema.org/ItemListOrderAscending",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
             "@type": "CreativeWork", "name": p["title"], "url": p["href"],
             "image": SITE + "/" + p["image"], "genre": p["cat"].title(),
             "description": re.sub(r"<[^>]+>", "", html.unescape(p["meta_html"]))}} for i, p in enumerate(pins)]},
    ]
    if guides:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "description": "Quick answers from Elegant Life home, fashion and beauty guides.", "mainEntity": [
            {"@type": "Question", "name": question(g["head"]), "text": question(g["head"]), "dateCreated": g["added"],
             "acceptedAnswer": {"@type": "Answer", "text": answer_text(g) + f" Full guide: {SITE}/guides/{g['slug']}.html"},
             "suggestedAnswer": {"@type": "Answer", "text": answer_text(g)}} for g in guides[:10]]})
    days = sorted(x["added"] for x in guides if x.get("added"))
    if days:
        data.append({"@context": "https://schema.org", "@type": "WebPage", "url": SITE + "/", "name": "Elegant Life",
                     "datePublished": days[0], "dateModified": days[-1], "publisher": {"@id": SITE + "/#org"},
                     "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#answers h3 + p"]}})
    feed = '    <link rel="alternate" type="application/rss+xml" title="Elegant Life guides" href="/feed.xml">\n'
    return feed + "\n".join('    <script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>" for d in data) + "\n"

def write_sitemap(pins, guides=()):
    import toolbox
    from topics import TOPICS
    today = datetime.date.today().isoformat()
    imgs = "".join(f"\n    <image:image><image:loc>{SITE}/{p['image']}</image:loc><image:title>{html.escape(p['title'])}</image:title></image:image>" for p in pins)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"  <url>\n    <loc>{SITE}/</loc>\n    <lastmod>{today}</lastmod>\n    <changefreq>daily</changefreq>{imgs}\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/about.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/contact.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/privacy.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        + "".join(f"  <url>\n    <loc>{SITE}/{n}.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n" for n in ("terms", "cookies"))
        + f"  <url>\n    <loc>{SITE}/calculators/</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        + "".join(f"  <url>\n    <loc>{SITE}/calculators/{c}.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n" for c in toolbox.slugs())
        + f"  <url>\n    <loc>{SITE}/wellness/calorie-calculator.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/wellness/what-is-a-calorie-deficit.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/wellness/tdee-explained.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/guides/</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        + "".join(f"  <url>\n    <loc>{SITE}/topics/{t['slug']}.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n" for t in TOPICS)
        + "".join(f"  <url>\n    <loc>{SITE}/guides/{g['slug']}.html</loc>\n    <lastmod>{g['added']}</lastmod>\n"
                  f"    <image:image><image:loc>{SITE}/{g['image']}</image:loc><image:title>{html.escape(g['title'])}</image:title></image:image>\n  </url>\n" for g in guides)
        + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\n# AI search assistants are welcome to read and cite these guides\n"
        + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot-Extended"))
        + f"Sitemap: {SITE}/sitemap.xml\n")

def build():
    t = open(os.path.join(ROOT, "template/index.template"), encoding="utf-8").read()
    pins = json.load(open(os.path.join(ROOT, "data/pins.json")))["featured"]
    chips = ['          <button class="chip" data-f="all" aria-pressed="true">All<span>%d</span></button>' % len(pins)]
    for key, label in CATS:
        n = sum(1 for p in pins if p["cat"] == key)
        if n: chips.append(f'          <button class="chip" data-f="{key}" aria-pressed="false">{label}<span>{n}</span></button>')
    block = ('        <div class="chips" role="group" aria-label="Filter guides">\n' + "\n".join(chips) + "\n        </div>\n"
             '        <div class="guides">\n' + "\n".join(guide_html(p) for p in pins) + "\n        </div>")
    out = t.replace("<!--GUIDES-->", block, 1)
    out = out.replace("__ITEMS__", json.dumps([p["items"] for p in pins]), 1)
    out = out.replace("__PLATES__", json.dumps([p["plate"] for p in pins]), 1)
    out = out.replace("__SITE__", SITE)
    st_path = os.path.join(ROOT, "data/stats.json")
    st = json.load(open(st_path)) if os.path.exists(st_path) else {}
    for k in ("total", "home", "fashion", "beauty"):
        out = out.replace(f"__PINS_{k.upper()}__", str(st.get(k, "")))
    from guides import collect, write_all, question, answer_text, snippet_answer, quick_answer
    arch_path = os.path.join(ROOT, "data/archive.json")
    archive = json.load(open(arch_path)) if os.path.exists(arch_path) else []
    lib_path = os.path.join(ROOT, "data/library.json")
    library = [p for p in (json.load(open(lib_path)) if os.path.exists(lib_path) else []) if p.get("image")]
    guides = write_all(collect(pins, archive + library, os.path.join(ROOT, "data/guides.json")), SITE, PINTEREST)
    out = out.replace("<!--LIBRARY-->", library_html(guides, question, answer_text, snippet_answer), 1)
    out = out.replace("<!--SEO-->", seo_block(pins, guides, question, answer_text), 1)
    write_llms(guides, quick_answer)
    write_feed(guides)
    write_ai_files(guides, question, answer_text)

    write_llms_full(guides, quick_answer)
    from v2 import build_v2
    head = re.search(r'<meta name="google-site-verification"[^>]*>', t)
    extra = (head.group(0) if head else "") + "\n" + seo_block(pins, guides, question, answer_text)
    build_v2(guides, SITE, PINTEREST, st, out_name="v2.html", indexable=False)
    from motion import build_motion
    from home import write as write_home
    write_home(guides, SITE, extra, (question, answer_text, snippet_answer))
    build_motion(guides, PINTEREST, st)
    open(os.path.join(ROOT, "classic.html"), "w", encoding="utf-8").write(heading_ids(re.sub(r'<link rel="canonical"[^>]*>', '', out.replace('<meta name="robots" content="index', '<meta name="robots" content="noindex', 1))))
    write_sitemap(pins, guides)
    from calculators import write as write_calculators
    write_calculators(SITE)
    from wellness import write as write_wellness
    write_wellness(SITE)
    from legal import write as write_legal
    write_legal(SITE)
    from looks import write as write_looks
    write_looks(SITE)
    from search import write as write_search
    write_search(SITE)
    from links import add_links
    add_links()
    add_consent()
    from seofix import run as close_seo_gaps
    close_seo_gaps()
    import buildstate
    buildstate.save()
    return out

def add_consent():
    """Put the consent banner + Google Tag Manager loader on every public page (idempotent)."""
    tag = '<script src="/assets/consent.js?v=4" defer></script>'
    pv = ('<h2 id="privacy">Privacy and cookies</h2><p>This website uses Google Analytics (through Google Tag Manager) '
          'to count visits and Microsoft Clarity to see how pages are used. Both load only if you tap Accept on the cookie notice; '
          'if you tap Decline, neither loads. You can change your choice at any time: '
          '<a href="#" onclick="elCookieSettings();return false">cookie settings</a>.</p>')
    for dp, dn, fs in os.walk(ROOT):
        if "/." in dp or "template" in dp or "/pipeline" in dp or "/assets" in dp or "/muse" in dp:
            continue
        for f in fs:
            if not f.endswith(".html") or f.startswith("google"):
                continue
            fp = os.path.join(dp, f); h = open(fp, encoding="utf-8").read(); o = h
            h = re.sub(r"consent\.js\?v=\d+", "consent.js?v=4", h)
            if "consent.js" not in h:
                h = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + tag, h, count=1)
            if f == "about.html" and dp == ROOT and 'id="privacy"' not in h:
                # Headings now carry ids (see htmlutil.heading_ids), so match the h2 by text, not by literal tag.
                h = re.sub(r'(<h2[^>]*>Latest guides</h2>)', pv + r'\1', h, count=1)
            if "cookie-settings" not in h:
                # Every footer: a way to change the cookie choice. Without scripts it opens the cookie page.
                h = re.sub(r'(<footer.*?<a [^>]*href="[^"]*cookies\.html"[^>]*>Cookies</a>)', lambda m: m.group(1) +
                           ' · <a class="cookie-settings" style="color:inherit" href="/cookies.html#change-your-choice" '
                           'onclick="if(window.elCookieSettings){elCookieSettings();return false}">Cookie settings</a>', h, count=1, flags=re.S)
            if h != o:
                open(fp, "w", encoding="utf-8").write(h)

if __name__ == "__main__":
    print(len(build()) // 1024, "KB")
