"""Check the Pinterest boards and refresh the website's featured pins.

Runs on a schedule (GitHub Actions). Safe by design: if anything goes wrong,
the current website is left exactly as it is.
"""
import os, re, sys, json, html, shutil, tempfile, urllib.request, email.utils
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate import build, ROOT

USER = os.environ.get("PINTEREST_USER", "raotraders429")
BOARDS = {  # board slug on Pinterest -> (category on the site, label)
    "elegant-home": ("home", "Elegant Home"),
    "elegant-fashion": ("fashion", "Elegant Fashion"),
    "elegant-beauty": ("beauty", "Elegant Beauty"),
}
HOW_MANY = int(os.environ.get("FEATURED_COUNT", "6"))
FEED_OVERRIDE = os.environ.get("FEED_DIR")  # for local testing: folder of <board>.rss files
UA = {"User-Agent": "Mozilla/5.0 (ElegantLife site updater)"}

def fetch(url):
    if url.startswith("file://"): return open(url[7:], "rb").read()
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.read()

def read_board(slug):
    cat, label = BOARDS[slug]
    url = f"file://{FEED_OVERRIDE}/{slug}.rss" if FEED_OVERRIDE else f"https://www.pinterest.com/{USER}/{slug}.rss"
    raw = fetch(url)
    try: root = ET.fromstring(raw)
    except ET.ParseError:
        print(f"  {slug}: not an RSS feed. Start of reply: {raw[:300]!r}"); return []
    pins = []
    for it in root.iter("item"):
        link = (it.findtext("link") or "").strip()
        m = re.search(r"/pin/(\d+)", link)
        if not m: continue
        desc_html = it.findtext("description") or ""
        img = re.search(r'src=["\']([^"\']+)', desc_html)
        if not img: continue
        img_url = re.sub(r"/\d+x(\d+)?/", "/736x/", img.group(1))
        text = html.unescape(re.sub(r"<[^>]+>", " ", desc_html)).strip()
        text = re.sub(r"\s+", " ", text)
        title = html.unescape((it.findtext("title") or "").strip()) or text[:60] or label
        try: when = email.utils.parsedate_to_datetime(it.findtext("pubDate")).timestamp()
        except Exception: when = 0
        pins.append({"id": m.group(1), "cat": cat, "board": label, "href": link, "img_url": img_url,
                     "title": title, "text": text, "when": when})
    print(f"  {slug}: {len(list(root.iter('item')))} items in feed, {len(pins)} usable pins")
    if not pins:
        first = next(root.iter("item"), None)
        print("  first item:", ET.tostring(first, encoding="unicode")[:900] if first is not None else raw[:600])
    return pins

def meta_from(text, title):
    t = text.replace(title, "", 1).strip(" .-–—|")
    if not t: return "Tap to open the full guide on Pinterest."
    sentence = re.split(r"(?<=[.!?])\s", t)[0][:150]
    sentence = sentence[:1].upper() + sentence[1:]
    return html.escape(sentence)

def main():
    data_path = os.path.join(ROOT, "data/pins.json")
    current = json.load(open(data_path))["featured"]
    known = {p["id"]: p for p in current}
    for f in ("data/archive.json",):
        fp = os.path.join(ROOT, f)
        if os.path.exists(fp):
            for p in json.load(open(fp)): known.setdefault(p["id"], p)

    found = []
    for slug in BOARDS:
        try: found += read_board(slug)
        except Exception as e: print(f"! could not read board {slug}: {e}")
    if not found:
        print("No pins could be read — leaving the website unchanged."); return 0
    found.sort(key=lambda p: -p["when"])
    newest = found[:HOW_MANY]
    if [p["id"] for p in newest] == [p["id"] for p in current]:
        print("No new pins. Nothing to do."); return 0

    from process import process
    featured = []
    for n, pin in enumerate(newest):
        if pin["id"] in known:
            featured.append(known[pin["id"]]); continue
        print(f"+ new pin {pin['id']}: {pin['title']}")
        try:
            tmp = tempfile.mkdtemp()
            src = os.path.join(tmp, "pin.img")
            open(src, "wb").write(fetch(pin["img_url"]))
            rel = f"assets/pins/{pin['id']}"
            r = process(src, os.path.join(ROOT, rel), rel, seed=int(pin["id"][-6:]))
            print("  found:", r["found"])
            shutil.rmtree(tmp, ignore_errors=True)
        except Exception as e:
            print(f"  ! skipped (could not process): {e}"); continue
        featured.append({"id": pin["id"], "cat": pin["cat"], "href": pin["href"], "image": r["image"],
                         "alt": f"{pin['title']} — guide cover", "tag": "", "title": pin["title"],
                         "meta_html": meta_from(pin["text"], pin["title"]), "plate": r["plate"],
                         "items": r["items"], "source": "auto"})
    if not featured:
        print("Nothing usable — leaving the website unchanged."); return 0

    # keep the old pins in an archive so they never get re-processed
    arch_path = os.path.join(ROOT, "data/archive.json")
    archive = json.load(open(arch_path)) if os.path.exists(arch_path) else []
    ids = {p["id"] for p in archive}
    archive += [p for p in current if p["id"] not in ids and p["id"] not in {f["id"] for f in featured}]
    for p in featured:
        if not p.get("tag"):
            label = [v[1] for v in BOARDS.values() if v[0] == p["cat"]][0]
            nums = [int(m.group(1)) for a in archive + featured if a.get("tag", "").startswith(label)
                    for m in [re.search(r"(\d+)\s*$", a["tag"])] if m]
            p["tag"] = f"{label} · {max(nums, default=0) + 1:03d}"
    json.dump(archive, open(arch_path, "w"), indent=1)
    json.dump({"featured": featured}, open(data_path, "w"), indent=1)
    build()
    print(f"Website rebuilt with {len(featured)} pins.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
