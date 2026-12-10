"""Self-healing step: runs at the end of every rebuild and closes the technical SEO problems we know how to fix.

It only touches search information (descriptions, hidden schema, sitemap, email protection), never visible text.
Safe to run again and again.
"""
import datetime, glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://elegantlifeguides.com"
TAILS = (" A free step-by-step guide from Elegant Life.",
         " Elegant Life shares free home, fashion and beauty guides.",
         " Easy to read.")
# First publish dates of the hand-written topic pages (from the repository history).
TOPIC_DATES = {"topics/bathroom-ideas.html": "2026-12-10", "topics/bedroom-ideas.html": "2026-12-10"}


def pages():
    for p in sorted(glob.glob("**/*.html", recursive=True, root_dir=ROOT)):
        if not p.startswith(("template", "muse", "google")):
            yield p.replace(os.sep, "/")


def indexable(text):
    return not re.search(r'<meta name="robots" content="noindex', text) and 'http-equiv="refresh"' not in text


def url_of(page):
    return f"{SITE}/{page[:-len('index.html')] if page.endswith('index.html') else page}"


def longer(desc):
    out = html.unescape(desc).strip()
    if out and out[-1] not in ".!?":
        out += "."
    for tail in TAILS:
        if len(out) >= 110:
            break
        if len(out + tail) <= 160:
            out += tail
    return html.escape(out, quote=True)


def fix_page(page, text):
    if page in ("404.html", "status.html", "dashboard.html") or not indexable(text):
        return text
    text = re.sub(r'(<meta name="description" content=")([^"]*)(")',
                  lambda m: m.group(1) + (longer(m.group(2)) if len(html.unescape(m.group(2))) < 110 else m.group(2)) + m.group(3), text, count=1)
    # Cloudflare hides email addresses behind a link that search crawlers see as broken.
    if "mailto:" in text and "<!--email_off-->" not in text:
        text = re.sub(r"(<body[^>]*>)", r"\1<!--email_off-->", text, count=1).replace("</body>", "<!--/email_off--></body>", 1)
    if 'property="og:title"' not in text:
        title = re.search(r"<title>(.*?)</title>", text, re.S)
        desc = re.search(r'<meta name="description" content="([^"]*)"', text)
        if title and desc:
            name, about, image = title.group(1).strip(), desc.group(1), SITE + "/assets/og.jpg"
            tags = (f'<meta property="og:type" content="website"/><meta property="og:title" content="{name}"/>'
                    f'<meta property="og:description" content="{about}"/><meta property="og:url" content="{url_of(page)}"/>'
                    f'<meta property="og:image" content="{image}"/><meta name="twitter:card" content="summary_large_image"/>')
            text = text.replace("</head>", tags + "</head>", 1)
    is_article = page.startswith(("guides/", "topics/")) and not page.endswith("index.html")
    if is_article and not re.search(r'"@type":\s*"(Article|BlogPosting)"', text):
        title = re.search(r"<title>(.*?)</title>", text, re.S)
        image = re.search(r'<meta property="og:image" content="([^"]+)"', text)
        published = re.search(r'"datePublished":\s*"([^"]+)"', text)
        modified = re.search(r'"dateModified":\s*"([^"]+)"', text)
        if title:
            data = {"@context": "https://schema.org", "@type": "Article",
                    "headline": html.unescape(title.group(1)).split(" | ")[0][:110], "mainEntityOfPage": url_of(page),
                    "author": {"@type": "Person", "name": "Muhammad Aamir Rao", "url": SITE + "/about.html#author"},
                    "publisher": {"@type": "Organization", "name": "Elegant Life", "url": SITE + "/"}}
            if image:
                data["image"] = html.unescape(image.group(1))
            first = published.group(1) if published else TOPIC_DATES.get(page)
            if first:
                data["datePublished"] = first
                data["dateModified"] = modified.group(1) if modified else first
            block = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
            text = text.replace("</head>", block + "</head>", 1)
    return text


def fix_sitemap(live):
    """Every public page is listed once; hidden pages are not."""
    path = os.path.join(ROOT, "sitemap.xml")
    xml = open(path, encoding="utf-8").read()
    have = {m.group(1): m.group(0) for m in re.finditer(r"[ \t]*<url>\s*<loc>([^<]+)</loc>.*?</url>\n?", xml, re.S)}
    today = datetime.date.today().isoformat()
    out = ""
    for url in live:
        block = have.get(url) or f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        out += block if block.endswith("\n") else block + "\n"
    open(path, "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + out + "</urlset>\n")


def run():
    live, changed = [], 0
    for page in pages():
        path = os.path.join(ROOT, page)
        text = open(path, encoding="utf-8").read()
        new = fix_page(page, text)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            changed += 1
        if indexable(new) and page not in ("404.html", "status.html", "dashboard.html"):
            live.append(url_of(page))
    fix_sitemap(sorted(live, key=lambda u: (u != SITE + "/", u)))
    print(f"seofix: {changed} pages repaired, {len(live)} pages in sitemap")


if __name__ == "__main__":
    run()
