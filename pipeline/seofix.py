"""Self-healing step: runs at the end of every rebuild and closes the technical SEO problems we know how to fix.

It only touches search information (descriptions, hidden schema, sitemap, email protection), never visible text.
Safe to run again and again.
"""
import datetime, glob, hashlib, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://elegantlifeguides.com"
PINTEREST = "https://www.pinterest.com/raotraders429/"
TAILS = (" A free step-by-step guide from Elegant Life.",
         " Elegant Life shares free home, fashion and beauty guides.",
         " Easy to read.")
# First publish dates of the hand-written topic pages (from the repository history).
TOPIC_DATES = {"topics/bathroom-ideas.html": "2026-12-10", "topics/bedroom-ideas.html": "2026-12-10",
               "topics/living-room-ideas.html": "2026-12-11",
               "topics/skincare-routine.html": "2026-12-11",
               "topics/fashion-style.html": "2026-12-12"}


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


def link_fixes():
    """Old address -> new address, collected by the daily guard (seoguard.py)."""
    try:
        with open(os.path.join(ROOT, "data", "link_fixes.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def drop_dead_links(page, text):
    """A link to a page of ours that no longer exists becomes plain text."""
    def check(m):
        href = m.group(1).split("#")[0].split("?")[0]
        if not href.endswith(".html") or re.match(r"[a-z]+:|//", href):
            return m.group(0)
        base = ROOT if href.startswith("/") else os.path.join(ROOT, os.path.dirname(page))
        return m.group(0) if os.path.exists(os.path.join(base, href.lstrip("/"))) else m.group(2)
    parts = re.split(r"(<script\b.*?</script>)", text, flags=re.S)
    return "".join(p if p.startswith("<script") else re.sub(r'<a [^>]*href="([^"{}+\']*)"[^>]*>(.*?)</a>', check, p, flags=re.S) for p in parts)


def fix_page(page, text):
    if page in ("404.html", "status.html", "dashboard.html") or not indexable(text):
        return text
    if "editorial-policy.html\">" not in text.split("<footer")[-1]:
        text = re.sub(r'(<footer\b(?:(?!</footer>).)*?)(<a [^>]*href="(?:/|(?:\.\./)*)contact\.html"[^>]*>[^<]*</a>)',
                      lambda m: m.group(1) + m.group(2) + ' · <a href="/editorial-policy.html">Editorial policy</a> · <a href="/how-we-choose-products.html">How we choose products</a>', text, count=1, flags=re.S)
    for old, new in link_fixes().items():
        text = text.replace(f'href="{html.escape(old)}"', f'href="{html.escape(new)}"')
    text = drop_dead_links(page, text)
    # A page built without the site settings gets an empty profile link and a half share-picture address.
    text = text.replace('<a href="" target="_blank" rel="noopener">Pinterest', f'<a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest')
    text = re.sub(r'(<meta property="og:image" content=")(/(?!/))', lambda m: m.group(1) + SITE + m.group(2), text)
    text = re.sub(r'(<meta name="description" content=")([^"]*)(")',
                  lambda m: m.group(1) + (longer(m.group(2)) if len(html.unescape(m.group(2))) < 110 else m.group(2)) + m.group(3), text, count=1)
    # Cloudflare hides email addresses behind a link that search crawlers see as broken.
    if "mailto:" in text and "<!--email_off-->" not in text:
        text = re.sub(r"(<body[^>]*>)", r"\1<!--email_off-->", text, count=1).replace("</body>", "<!--/email_off--></body>", 1)
    if "application/ld+json" not in text:
        title = re.search(r"<title>(.*?)</title>", text, re.S)
        if title:
            data = {"@context": "https://schema.org", "@type": "WebPage", "name": html.unescape(title.group(1)).strip(),
                    "url": url_of(page), "publisher": {"@type": "Organization", "name": "Elegant Life", "url": SITE + "/"}}
            text = text.replace("</head>", '<script type="application/ld+json">' + json.dumps(data) + "</script></head>", 1)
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


MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
STATE = os.path.join(ROOT, "data", "sitemap_state.json")


def page_fingerprint(page):
    """Hash of a page with its date stamps removed, so a new day alone does not count as a change."""
    try:
        text = open(os.path.join(ROOT, page), encoding="utf-8").read()
    except OSError:
        return ""
    text = re.sub(r"\d{4}-\d{2}-\d{2}|\d{1,2} (?:%s) \d{4}|(?:%s) \d{1,2}, \d{4}" % (MONTHS, MONTHS), "", text)
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def fix_sitemap(live, page_of):
    """Every public page is listed once; hidden pages are not.

    lastmod only moves when the page itself changed (build stamped every page with today before,
    which makes the dates useless to search engines).
    """
    path = os.path.join(ROOT, "sitemap.xml")
    xml = open(path, encoding="utf-8").read()
    have = {m.group(1): m.group(0) for m in re.finditer(r"[ \t]*<url>\s*<loc>([^<]+)</loc>.*?</url>\n?", xml, re.S)}
    try:
        state = json.load(open(STATE, encoding="utf-8"))
    except (OSError, ValueError):
        state = {}
    today = datetime.date.today().isoformat()
    new_state, out = {}, ""
    for url in live:
        block = have.get(url) or f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n"
        fp = page_fingerprint(page_of[url])
        old = state.get(url)
        if old and old.get("hash") == fp:
            date = old["date"]
        elif old:
            date = today
        else:
            found = re.search(r"<lastmod>([^<]+)</lastmod>", block)
            date = found.group(1) if found else today
        block = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{date}</lastmod>", block, count=1)
        new_state[url] = {"hash": fp, "date": date}
        out += block if block.endswith("\n") else block + "\n"
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(new_state, open(STATE, "w", encoding="utf-8"), indent=0, sort_keys=True)
    open(path, "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + out + "</urlset>\n")


def stamp_modified(page_of):
    """Every Article gets a dateModified (hidden schema only). It is the page's own sitemap date, so it moves only when the page changes."""
    try:
        state = json.load(open(STATE, encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    done = 0
    for url, page in page_of.items():
        date = (state.get(url) or {}).get("date")
        if not date or not page.startswith(("topics/", "wellness/")):
            continue
        path = os.path.join(ROOT, page)
        text = open(path, encoding="utf-8").read()

        def fix(m):
            try:
                data = json.loads(m.group(1))
            except ValueError:
                return m.group(0)
            items = data if isinstance(data, list) else [data]
            hit = False
            for item in items:
                if isinstance(item, dict) and item.get("@type") in ("Article", "BlogPosting"):
                    if str(item.get("dateModified", "")) < date:
                        item["dateModified"] = date
                        hit = True
            if not hit:
                return m.group(0)
            return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
        new = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, text, flags=re.S)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            done += 1
    return done


def run():
    live, changed, page_of = [], 0, {}
    for page in pages():
        path = os.path.join(ROOT, page)
        text = open(path, encoding="utf-8").read()
        new = fix_page(page, text)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            changed += 1
        if indexable(new) and page not in ("404.html", "status.html", "dashboard.html"):
            live.append(url_of(page))
            page_of[url_of(page)] = page
    fix_sitemap(sorted(live, key=lambda u: (u != SITE + "/", u)), page_of)
    stamped = stamp_modified(page_of)
    print(f"seofix: {changed} pages repaired, {stamped} got a modified date, {len(live)} pages in sitemap")


if __name__ == "__main__":
    run()
