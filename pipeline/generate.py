"""Build index.html from template/index.template.html + data/pins.json."""
import json, html, os, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://muhammadaamirrao751.github.io/elegant-life-site")
PINTEREST = "https://www.pinterest.com/raotraders429/"
CATS = [("beauty", "Beauty"), ("fashion", "Fashion"), ("home", "Home")]

def guide_html(p):
    return f'''          <a class="guide fadein" data-cat="{p["cat"]}" href="{html.escape(p["href"])}" target="_blank" rel="noopener">
            <div class="gimg"><img src="{p["image"]}" alt="{html.escape(p["alt"])}" loading="lazy" /><span class="glare" aria-hidden="true"></span><span class="live">Live pin</span><span class="view" aria-hidden="true">View full size</span></div>
            <div class="gbody">
              <span class="gtag">{html.escape(p["tag"])}</span>
              <h3>{html.escape(p["title"])}</h3>
              <p class="gmeta">{p["meta_html"]}</p>
            </div>
          </a>'''

def seo_block(pins):
    """Structured data so Google understands the brand and the featured guides."""
    data = [
        {"@context": "https://schema.org", "@type": "Organization", "name": "Elegant Life", "url": SITE + "/",
         "logo": SITE + "/assets/og.jpg", "sameAs": [PINTEREST]},
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Elegant Life", "url": SITE + "/",
         "description": "Home decor, fashion and beauty guides, explained on the image."},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Featured guides",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
             "@type": "CreativeWork", "name": p["title"], "url": p["href"],
             "image": SITE + "/" + p["image"], "genre": p["cat"].title(),
             "description": re.sub(r"<[^>]+>", "", html.unescape(p["meta_html"]))}} for i, p in enumerate(pins)]},
    ]
    return "\n".join('    <script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>" for d in data) + "\n"

def write_sitemap(pins):
    today = datetime.date.today().isoformat()
    imgs = "".join(f"\n    <image:image><image:loc>{SITE}/{p['image']}</image:loc><image:title>{html.escape(p['title'])}</image:title></image:image>" for p in pins)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"  <url>\n    <loc>{SITE}/</loc>\n    <lastmod>{today}</lastmod>\n    <changefreq>daily</changefreq>{imgs}\n  </url>\n</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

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
    out = out.replace("<!--SEO-->", seo_block(pins), 1)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
    write_sitemap(pins)
    return out

if __name__ == "__main__":
    print(len(build()) // 1024, "KB")
