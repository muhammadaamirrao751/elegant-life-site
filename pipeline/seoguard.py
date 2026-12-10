"""Daily SEO guard. Looks at the live website the way an audit tool does, repairs what is safe to
repair, and writes what is left to muse/seo-report.md. Needs no passwords or keys.

The mistakes it guards against are written down in muse/seo-lessons.md.
"""
import collections, concurrent.futures as cf, datetime, html, json, os, re, sys, urllib.error, urllib.request
from urllib.parse import urljoin, urlsplit

import seofix

ROOT, SITE = seofix.ROOT, seofix.SITE
BLOG = "elegantlifeofficial.wordpress.com"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ElegantLifeGuard/1.0; +https://elegantlifeguides.com)"}
AFFILIATE = ("awin1.com", "tidd.ly", "sovrn.co", "redirectingat.com", "viglink.com")  # redirect on purpose
SKIP = AFFILIATE + ("pinterest.com", "fonts.googleapis.com", "fonts.gstatic.com")


class _NoFollow(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_OPEN = urllib.request.build_opener(_NoFollow)


def get(url):
    """(status, redirect target, text). Status 0 means no answer."""
    try:
        with _OPEN.open(urllib.request.Request(url, headers=UA), timeout=30) as r:
            kind = r.headers.get("content-type", "")
            return r.status, "", r.read().decode("utf-8", "ignore") if ("html" in kind or "xml" in kind or "json" in kind) else ""
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("location", ""), ""
    except Exception:
        return 0, "", ""


def final(url):
    for _ in range(6):
        status, to, _text = get(url)
        if status in (301, 302, 303, 307, 308) and to:
            url = urljoin(url, to)
            continue
        return status, url
    return 0, url


def page_problems(url, text):
    out = []
    desc = re.search(r'<meta name="description" content="([^"]*)"', text)
    if not desc or len(html.unescape(desc.group(1))) < 110:
        out.append("description missing or short")
    if not re.search(r"<title>[^<]+</title>", text):
        out.append("no title")
    if len(re.findall(r"<h1[\s>]", re.sub(r"<script\b.*?</script>", "", text, flags=re.S))) != 1:
        out.append("needs exactly one main heading")
    if 'rel="canonical"' not in text:
        out.append("no canonical")
    if 'property="og:title"' not in text:
        out.append("no share tags")
    if "/cdn-cgi/l/email-protection" in text:
        out.append("hidden email link that crawlers see as broken")
    path = urlsplit(url).path
    if path.startswith(("/guides/", "/topics/")) and not path.endswith("/"):
        if not re.search(r'"@type":\s*"(Article|BlogPosting)"', text):
            out.append("no Article schema")
        if '"datePublished"' not in text:
            out.append("no publish date")
    return out


def check_site():
    status, _to, xml = get(SITE + "/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", xml)
    if status != 200 or not urls or not xml.rstrip().endswith("</urlset>") or re.search(r"</url>\s*[^<\s]", xml):
        return {"serious": ["The sitemap cannot be read."], "open": [], "fixed": [], "thin": [], "pages": 0}
    serious, open_, fixed, thin = [], [], [], []
    links = collections.defaultdict(set)
    with cf.ThreadPoolExecutor(6) as pool:
        for url, (code, _to, text) in zip(urls, pool.map(get, urls)):
            if code != 200:
                serious.append(f"{url} answers {code}")
                continue
            open_ += [f"{url}: {p}" for p in page_problems(url, text)]
            plain = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S)
            plain_words = re.sub(r'<p class="readnext">.*?</p>', " ", plain, flags=re.S)  # not real content
            if "/guides/" in url and not url.endswith("/") and len(re.sub(r"<[^>]+>", " ", plain_words).split()) < 300:
                thin.append(url)
            for href in re.findall(r'<a [^>]*href="([^"{}]+)"', plain):
                href = html.unescape(href)
                if not href.startswith(("#", "mailto:", "tel:", "javascript:")):
                    links[urljoin(url, href).split("#")[0]].add(url)
    fixes = seofix.link_fixes()
    check = [u for u in links if u.startswith("http") and not any(urlsplit(u).netloc.endswith(d) for d in SKIP)]
    with cf.ThreadPoolExecutor(6) as pool:
        for link, (code, to, _text) in zip(check, pool.map(get, check)):
            source = sorted(links[link])[0]
            ours = urlsplit(link).netloc.endswith("elegantlifeguides.com")
            if code in (404, 410):
                (serious if ours else open_).append(f"Broken link {link} on {source}")
            elif code in (301, 302, 303, 307, 308):
                end_code, end = final(urljoin(link, to))
                same_site = urlsplit(end).netloc == urlsplit(link).netloc
                if end_code == 200 and same_site and urlsplit(end).path not in ("", "/") and "login" not in end:
                    fixes[link] = end
                    fixed.append(f"Updated moved link {link} to {end}")
                else:
                    open_.append(f"Moved link {link} on {source}, new address not clear")
    with open(os.path.join(ROOT, "data", "link_fixes.json"), "w", encoding="utf-8") as f:
        json.dump(fixes, f, indent=1, sort_keys=True)
    return {"serious": serious, "open": open_, "fixed": fixed, "thin": thin, "pages": len(urls)}


def check_blog():
    """The blog cannot be edited from here, so problems go to the Blog Muse."""
    posts = []
    for n in range(1, 6):
        status, _to, text = get(f"https://public-api.wordpress.com/wp/v2/sites/{BLOG}/posts?per_page=100&page={n}&_fields=link,excerpt,content")
        if status != 200:
            break
        batch = json.loads(text)
        posts += batch
        if len(batch) < 100:
            break
    if not posts:
        return ["Could not read the blog today."]
    out, inside = [], collections.defaultdict(set)
    for p in posts:
        excerpt = html.unescape(re.sub(r"<[^>]+>", "", p["excerpt"]["rendered"])).strip()
        if len(excerpt) < 110:
            out.append(f"Excerpt too short, write 120 to 155 characters: {p['link']}")
        for href in re.findall(rf'href="(https://{re.escape(BLOG)}/\d{{4}}/[^"?#&]+)"', p["content"]["rendered"]):
            inside[href].add(p["link"])
    for href, sources in inside.items():
        if get(href)[0] == 404:
            out.append(f"Broken link {href} in {sorted(sources)[0]}")
    return out


def muse_may_write(urls):
    """Muse is only allowed to write longer home and fashion guides."""
    with open(os.path.join(ROOT, "data", "guides.json"), encoding="utf-8") as f:
        data = json.load(f)
    items = data if isinstance(data, list) else data.get("guides", list(data.values()))
    ok = {g["slug"] for g in items if g.get("cat") in ("home", "fashion")}
    return [u for u in urls if u.rsplit("/", 1)[-1][:-5] in ok]


def report(site, blog):
    def block(title, items, limit=25):
        more = [f"- and {len(items) - limit} more"] if len(items) > limit else []
        return [f"## {title} ({len(items)})"] + ([f"- {i}" for i in items[:limit]] + more or ["- none"]) + [""]
    lines = ["# SEO guard report", "", f"Date: {datetime.date.today().isoformat()}. Website pages checked: {site['pages']}.", ""]
    lines += block("Serious", site["serious"]) + block("Fixed by itself today", site["fixed"])
    lines += block("Website: still open", site["open"]) + block("Blog: jobs for Blog Muse", blog)
    lines += block("Thin home and fashion guides: Muse writes longer ones in inbox/, up to 2 a day", sorted(muse_may_write(site["thin"])), 10)
    lines += ["Left on purpose: shop (affiliate) links redirect, so they are not changed."]
    with open(os.path.join(ROOT, "muse", "seo-report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    site = check_site()
    blog = check_blog()
    seofix.run()
    report(site, blog)
    print(f"guard: {len(site['serious'])} serious, {len(site['fixed'])} fixed, {len(site['open'])} open, {len(blog)} blog jobs, {len(site['thin'])} thin")


if __name__ == "__main__":
    main()
    if "--strict" in sys.argv and "## Serious (0)" not in open(os.path.join(ROOT, "muse", "seo-report.md"), encoding="utf-8").read():
        sys.exit(1)
