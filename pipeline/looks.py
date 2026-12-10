"""Landing pages for Pins: /looks/<pin id>.html with "Shop" and "Blog" buttons.

Pins can point at the website first without losing their shop or blog link.
A shop or blog link, once seen on a Pin, is kept in data/looks.json even after
the Pin's link is changed to the website.
"""
import html, json, os, re, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, "data/looks.json")
FEED = "https://widgets.pinterest.com/v3/pidgets/users/raotraders429/pins/"
BLOG = "https://elegantlifeofficial.wordpress.com/"
API = "https://public-api.wordpress.com/rest/v1.1/sites/elegantlifeofficial.wordpress.com/posts/"
AFFILIATE = ("awin1.com", "tidd.ly", "sovrn.co", "redirectingat.com", "viglink.com")


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (ElegantLife site updater)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def _host(url):
    return (urllib.parse.urlparse(url or "").hostname or "").lower()


def _is(url, domains):
    h = _host(url)
    return any(h == d or h.endswith("." + d) for d in domains)


def load():
    return json.load(open(STORE, encoding="utf-8")) if os.path.exists(STORE) else {}


def sync():
    """Read the newest Pins. Returns True when data/looks.json changed."""
    try:
        pins = _get(FEED)["data"]["pins"]
    except Exception as e:
        print(f"! looks: could not read pins: {e}"); return False
    store = load(); before = json.dumps(store, sort_keys=True)
    for p in pins:
        pid, link = str(p.get("id", "")), html.unescape(p.get("link") or "")
        if not pid.isdigit() or (pid not in store and "/guides/" in link and link.endswith(".html")):
            continue
        img = ((p.get("images") or {}).get("564x") or {}).get("url", "")
        if not img.startswith("https://i.pinimg.com/"):
            continue
        rec = store.get(pid, {})
        rec["image"] = img.replace("/564x/", "/736x/")
        rec["text"] = html.unescape(p.get("description") or "").strip()
        if _is(link, AFFILIATE):
            rec["shop"] = link
        elif _host(link) == "elegantlifeofficial.wordpress.com":
            rec["blog"] = link
        store[pid] = rec
    for pid, rec in store.items():
        if rec.get("blog"):
            continue
        try:   # a blog post that embeds this Pin
            found = _get(API + "?" + urllib.parse.urlencode({"search": pid, "number": 3, "fields": "URL,content"}))
            for post in found.get("posts", []):
                if pid in post.get("content", ""):
                    rec["blog"] = post["URL"]; break
        except Exception as e:
            print(f"! looks: blog search failed for {pid}: {e}")
    if json.dumps(store, sort_keys=True) == before:
        return False
    json.dump(store, open(STORE, "w", encoding="utf-8"), indent=1, ensure_ascii=False, sort_keys=True)
    return True


def write(site):
    from guides import page
    store = load()
    if not store:
        return
    out = os.path.join(ROOT, "looks"); os.makedirs(out, exist_ok=True)
    for pid, rec in store.items():
        text = re.sub(r"\s*#\w+", "", rec.get("text", "")).strip()
        m = re.match(r"(.{10,80}?[?!.])(\s+|$)", text)
        title = m.group(1).rstrip(".") if m else "Elegant Life look"
        intro = text[m.end():] if m else text
        intro = re.sub(r"\s*Save this for later\..*$", "", intro, flags=re.S)
        shop = rec.get("shop")
        shop_btn = (f'<a class="btn" href="{html.escape(shop)}" target="_blank" rel="sponsored noopener">Shop this look</a>'
                    if shop else '<a class="btn" href="../#shop">Shop the look</a>')
        note = ('<p class="muted">Affiliate link: we may earn a commission if you buy, at no extra cost to you.</p>'
                if shop else "")
        blog_label = "Read the story on the blog" if rec.get("blog") else "Visit the blog"
        body = f"""<p class="crumbs"><a href="../">Home</a> › Looks</p>
<p class="k">Elegant Life · Look</p>
<h1>{html.escape(title)}</h1>
<div class="grid"><div class="pic"><img src="{html.escape(rec['image'])}" alt="{html.escape(title)}" width="736" height="1104"/></div>
<div><p class="tldr">{html.escape(intro)}</p>
<p>{shop_btn}</p>{note}
<p><a class="btn" href="{html.escape(rec.get('blog') or BLOG)}" target="_blank" rel="noopener">{blog_label}</a></p>
<p><a class="btn" href="../guides/">See all free guides</a></p></div></div>"""
        url = f"{site}/looks/{pid}.html"
        doc = page(f"{title} | Elegant Life"[:70], (intro or title)[:155], url, body, [], rec["image"], prefix="../")
        # short landing pages: keep them out of search results, but let links be followed
        doc = doc.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"', 1)
        open(os.path.join(out, pid + ".html"), "w", encoding="utf-8").write(doc)
    print("wrote", len(store), "look pages")
