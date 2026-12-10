"""Build index.html from template/index.template.html + data/pins.json."""
import json, html, os, re, datetime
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

def library_html(guides, question, answer_text):
    if not guides: return ""
    items = "".join(f'''
          <details><summary>{html.escape(question(g["head"]))}</summary>
            <p class="ans">{html.escape(answer_text(g))} <a href="guides/{g["slug"]}.html">Read the full guide →</a></p></details>''' for g in guides[:10])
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

def write_llms(guides, answer_text):
    """llms.txt: a plain summary that AI assistants can read and quote."""
    lines = ["# Elegant Life", "",
             "> Elegant Life publishes simple, numbered home decor, fashion and beauty guides on Pinterest. "
             "Each guide gives 5-7 practical steps and one rule, written on the image itself.", "",
             f"- Website: {SITE}/", f"- About: {SITE}/about.html", f"- Pinterest: {PINTEREST}", f"- Blog (full articles): {BLOG}", f"- All guides: {SITE}/guides/", "",
             "## Brand facts", "",
             "- Name: Elegant Life",
             "- What: free step-by-step guides for home decor, fashion and beauty",
             "- Format: 5-7 numbered tips plus one rule, written on each Pinterest image and written out in full on this site",
             "- Pinterest boards: Elegant Home Decor Ideas, Elegant Outfit Ideas & Fashion Tips, Elegant Beauty & Skincare Tips",
             f"- Guides on this site: {len(guides)} (updated automatically)", "", "## Guides", ""]
    for g in guides:
        lines.append(f"- [{g['title']}]({SITE}/guides/{g['slug']}.html): {answer_text(g)}")
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

def seo_block(pins, guides=(), question=None, answer_text=None):
    """Structured data so Google understands the brand and the featured guides."""
    data = [
        {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "Elegant Life", "url": SITE + "/",
         "logo": SITE + "/assets/og.jpg", "description": "Free step-by-step home decor, fashion and beauty guides, published on Pinterest.",
         "sameAs": [PINTEREST, BLOG] + [PINTEREST + b + "/" for b in ("elegant-home-decor-ideas", "elegant-outfit-ideas-fashion-tips", "elegant-beauty-skincare-tips")]},
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Elegant Life", "url": SITE + "/",
         "description": "Home decor, fashion and beauty guides, explained on the image."},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Featured guides",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
             "@type": "CreativeWork", "name": p["title"], "url": p["href"],
             "image": SITE + "/" + p["image"], "genre": p["cat"].title(),
             "description": re.sub(r"<[^>]+>", "", html.unescape(p["meta_html"]))}} for i, p in enumerate(pins)]},
    ]
    if guides:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": question(g["head"]), "acceptedAnswer": {"@type": "Answer",
             "text": answer_text(g) + f" Full guide: {SITE}/guides/{g['slug']}.html"}} for g in guides[:10]]})
    return "\n".join('    <script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>" for d in data) + "\n"

def write_sitemap(pins, guides=()):
    today = datetime.date.today().isoformat()
    imgs = "".join(f"\n    <image:image><image:loc>{SITE}/{p['image']}</image:loc><image:title>{html.escape(p['title'])}</image:title></image:image>" for p in pins)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"  <url>\n    <loc>{SITE}/</loc>\n    <lastmod>{today}</lastmod>\n    <changefreq>daily</changefreq>{imgs}\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/about.html</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        f"  <url>\n    <loc>{SITE}/guides/</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        + "".join(f"  <url>\n    <loc>{SITE}/guides/{g['slug']}.html</loc>\n    <lastmod>{g['added']}</lastmod>\n"
                  f"    <image:image><image:loc>{SITE}/{g['image']}</image:loc><image:title>{html.escape(g['title'])}</image:title></image:image>\n  </url>\n" for g in guides)
        + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\n# AI search assistants are welcome to read and cite these guides\n"
        + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot-Extended"))
        + f"Sitemap: {SITE}/sitemap.xml\n")

def build():
    t = open(os.path.join(ROOT, "template/index.template.html"), encoding="utf-8").read()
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
    from guides import collect, write_all, question, answer_text
    arch_path = os.path.join(ROOT, "data/archive.json")
    archive = json.load(open(arch_path)) if os.path.exists(arch_path) else []
    lib_path = os.path.join(ROOT, "data/library.json")
    library = [p for p in (json.load(open(lib_path)) if os.path.exists(lib_path) else []) if p.get("image")]
    guides = write_all(collect(pins, archive + library, os.path.join(ROOT, "data/guides.json")), SITE, PINTEREST)
    out = out.replace("<!--LIBRARY-->", library_html(guides, question, answer_text), 1)
    out = out.replace("<!--SEO-->", seo_block(pins, guides, question, answer_text), 1)
    write_llms(guides, answer_text)
    from v2 import build_v2
    head = re.search(r'<meta name="google-site-verification"[^>]*>', t)
    extra = (head.group(0) if head else "") + "\n" + seo_block(pins, guides, question, answer_text)
    build_v2(guides, SITE, PINTEREST, st, out_name="v2.html", indexable=False)
    from motion import build_motion
    build_motion(guides, PINTEREST, st, out_name="index.html", indexable=True, extra_head=extra, qa=(question, answer_text))
    build_motion(guides, PINTEREST, st)
    open(os.path.join(ROOT, "classic.html"), "w", encoding="utf-8").write(out.replace('<meta name="robots" content="index', '<meta name="robots" content="noindex', 1))
    write_sitemap(pins, guides)
    add_consent()
    return out

def add_consent():
    """Put the consent banner + Google Tag Manager loader on every public page (idempotent)."""
    tag = '<script src="/assets/consent.js?v=2" defer></script>'
    pv = ('<h2 id="privacy">Privacy and cookies</h2><p>This website uses Google Analytics (through Google Tag Manager) '
          'to count visits and see which guides are read most. Analytics and advertising cookies are only set after you tap '
          'Accept on the cookie notice; if you tap Decline, none are set. You can change your choice at any time: '
          '<a href="#" onclick="elCookieSettings();return false">cookie settings</a>.</p>')
    for dp, dn, fs in os.walk(ROOT):
        if "/." in dp or "template" in dp or "/pipeline" in dp or "/assets" in dp or "/muse" in dp:
            continue
        for f in fs:
            if not f.endswith(".html") or f.startswith("google"):
                continue
            fp = os.path.join(dp, f); h = open(fp, encoding="utf-8").read(); o = h
            if "consent.js" not in h:
                h = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + tag, h, count=1)
            if f == "about.html" and dp == ROOT and 'id="privacy"' not in h:
                h = h.replace("<h2>Latest guides</h2>", pv + "<h2>Latest guides</h2>", 1)
            if h != o:
                open(fp, "w", encoding="utf-8").write(h)

if __name__ == "__main__":
    print(len(build()) // 1024, "KB")
