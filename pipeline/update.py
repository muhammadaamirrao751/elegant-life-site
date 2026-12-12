"""Check the Pinterest boards and refresh the website's featured pins.

Runs on a schedule (GitHub Actions). Safe by design: if anything goes wrong,
the current website is left exactly as it is.
"""
import os, re, sys, json, html, shutil, tempfile, urllib.request, email.utils
import hashlib
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate import build, ROOT
import buildstate

USER = os.environ.get("PINTEREST_USER", "raotraders429")
BOARDS = {  # board slug on Pinterest -> (category on the site, label)
    "elegant-home-decor-ideas": ("home", "Elegant Home"),
    "elegant-outfit-ideas-fashion-tips": ("fashion", "Elegant Fashion"),
    "elegant-beauty-skincare-tips": ("beauty", "Elegant Beauty"),
    "elegant-bedroom-bedding-ideas": ("home", "Elegant Home"),
    "elegant-bathroom-decor-ideas": ("home", "Elegant Home"),
    "elegant-handbags-bag-outfit-ideas": ("fashion", "Elegant Fashion"),
    "elegant-travel-packing-ideas": ("fashion", "Elegant Fashion"),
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
        m = re.search(r"/pin/([\w-]+)", link)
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

def page_info(url):
    """Title + description from the pin's own page (the feed leaves them blank)."""
    try:
        page = fetch(url).decode("utf-8", "ignore")
    except Exception:
        return "", ""
    def meta(name):
        m = re.search(r'<meta[^>]+(?:property|name)="%s"[^>]+content="([^"]*)"' % name, page)
        return html.unescape(m.group(1)).strip() if m else ""
    t = meta("og:title") or meta("twitter:title")
    d = meta("og:description") or meta("description")
    if t.lower() in ("pinterest", "") or t.lower().startswith("pin on"): t = ""
    return t, d

def ocr_title(path):
    """Fallback: the biggest headline written on the pin itself."""
    try:
        import pytesseract
        from PIL import ImageOps
        g = Image.open(path).convert("L")
        g = g.resize((g.width * 1400 // max(g.height, 1), 1400))
    except Exception:
        return ""
    cands = []
    for img in (g, ImageOps.invert(g)):
        d = pytesseract.image_to_data(img, config="--psm 3", output_type=pytesseract.Output.DICT)
        lines = {}
        for i, w in enumerate(d["text"]):
            try: c = float(d["conf"][i])
            except Exception: c = -1
            if w.strip() and c > 45:
                k = (d["block_num"][i], d["par_num"][i], d["line_num"][i])
                lines.setdefault(k, []).append((d["left"][i], d["top"][i], d["height"][i], w.strip()))
        L = []
        for ws in lines.values():
            alpha = sum(1 for x in ws if sum(ch.isalpha() for ch in x[3]) >= 2)
            if alpha < 1: continue
            L.append((float(np.median([x[2] for x in ws])), min(x[1] for x in ws), " ".join(x[3] for x in sorted(ws))))
        if not L: continue
        L.sort(key=lambda x: -x[0] * (1.35 if x[1] < img.height * .3 else 1))
        h, top, text = L[0]
        group = [(top, text)]
        for hh, tt, tx in L[1:]:
            if abs(hh - h) < h * .2 and min(abs(tt - t) for t, _ in group) < h * 2.6: group.append((tt, tx))
        cands.append((h, " ".join(tx for _, tx in sorted(group))))
    best = max(cands, default=(0, ""))
    t = re.sub(r"[^\w\s&'’,:!?-]", "", best[1]).strip()
    t = re.sub(r"^(?:[a-z]{1,2}\s+)+", "", t)          # stray specks read as letters
    return t[:70]

def dhash(path_or_img):
    im = path_or_img if isinstance(path_or_img, Image.Image) else Image.open(path_or_img)
    a = np.asarray(im.convert("L").resize((17, 16), Image.LANCZOS), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()

def same_picture(a_path, b_path):
    try:
        from process import cover
        ha = dhash(cover(Image.open(a_path).convert("RGB")))
        hb = dhash(cover(Image.open(b_path).convert("RGB")))
        return int((ha != hb).sum()) <= 40
    except Exception:
        return False

def tidy(raw, fallback_title=""):
    """Long Pinterest descriptions -> short card title + one highlighted line."""
    raw = re.sub(r"\(AI[- ]generated[^)]*\)", "", raw, flags=re.I)
    raw = re.sub(r"\s+", " ", raw).strip()
    parts = [x.strip() for x in re.split(r"(?<=[.!?])\s+", raw) if x.strip()]
    if not parts: return fallback_title, "Tap to open the full guide on Pinterest."
    title = parts[0].rstrip(".")
    if len(title) > 72: title = title[:70].rsplit(" ", 1)[0] + "…"
    title = " ".join(w if (w.isupper() and len(w) > 1) or w.lower() in ("to", "a", "an", "the", "for", "of", "and", "in", "on", "at", "vs", "with")
                     and i else w[:1].upper() + w[1:] for i, w in enumerate(title.split()))
    rule = next((x for x in parts if x.lower().startswith("the rule")), None)
    if rule:
        head, _, tail = rule.partition(":")
        meta = f"{html.escape(head.strip())}: <b>{html.escape(tail.strip())}</b>" if tail else html.escape(rule)
    else:
        rest = [x for x in parts[1:] if not re.match(r"^\d+\s", x) and not x.lower().startswith("save this")]
        meta = html.escape(rest[0]) if rest else "Tap to open the full guide on Pinterest."
    return title, meta

def meta_from(text, title):
    t = text.replace(title, "", 1).strip(" .-–—|")
    if not t: return "Tap to open the full guide on Pinterest."
    sentence = re.split(r"(?<=[.!?])\s", t)[0][:150]
    sentence = sentence[:1].upper() + sentence[1:]
    return html.escape(sentence)

def sync_library(found):
    """Every pin with a step-by-step text gets its own guide page, not just the newest few.
    data/library.json keeps them; new pins from the boards are added here automatically."""
    from guides import parse
    path = os.path.join(ROOT, "data/library.json")
    lib = json.load(open(path)) if os.path.exists(path) else []
    have = {x["id"] for x in lib}
    seen_path = os.path.join(ROOT, "data/seen.json")
    seen = set(json.load(open(seen_path))) if os.path.exists(seen_path) else set()
    changed = False
    for pin in found:
        if pin["id"] in have or pin["id"] in seen: continue
        text = pin["text"] if len(pin["text"]) > 40 else (page_info(pin["href"])[1] or pin["title"])
        seen.add(pin["id"])
        if any(re.sub(r"\W+", "", text)[:80] == re.sub(r"\W+", "", x["raw"])[:80] for x in lib):
            continue   # same pin reached through a different link
        if parse(text):
            lib.append({"id": pin["id"], "cat": pin["cat"], "raw": text, "img": pin["img_url"]}); have.add(pin["id"])
            print(f"+ library: {text[:60]}")
    for x in lib:
        x.setdefault("href", f"https://www.pinterest.com/pin/{x['id']}/")
        x.setdefault("title", tidy(x["raw"])[0])
        x.setdefault("tag", "")
        if x.get("image"): continue
        key = hashlib.sha1(x["id"].encode()).hexdigest()[:12]
        rel = f"assets/guides/{key}.webp"
        try:
            im = Image.open(__import__("io").BytesIO(fetch(x["img"]))).convert("RGB")
            if im.width > 760: im = im.resize((760, round(im.height * 760 / im.width)), Image.LANCZOS)
            os.makedirs(os.path.join(ROOT, "assets/guides"), exist_ok=True)
            im.save(os.path.join(ROOT, rel), "WEBP", quality=82)
            x["image"] = rel; changed = True
            print(f"  saved picture for {x['title']}")
        except Exception as e:
            print(f"  ! picture failed for {x['id']}: {e}")
    json.dump(lib, open(path, "w"), indent=1, ensure_ascii=False)
    json.dump(sorted(seen), open(seen_path, "w"), indent=0)
    return changed, lib

def refresh_stats():
    """Live pin counts for the home page (board pages carry "pin_count"). Keeps the last good numbers on failure."""
    path = os.path.join(ROOT, "data/stats.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    new = dict(old)
    sums, failed = {}, set()
    for slug, (cat, _) in BOARDS.items():
        try:
            page = fetch(f"https://www.pinterest.com/{USER}/{slug}/").decode("utf-8", "ignore")
            m = re.search(r'"pin_count"\s*:\s*(\d+)', page)
            if m: sums[cat] = sums.get(cat, 0) + int(m.group(1))
            else: failed.add(cat); print(f"  stats: no pin count on {slug}")
        except Exception as e:
            failed.add(cat); print(f"  stats: could not read {slug}: {e}")
    for cat, n in sums.items():
        if cat not in failed: new[cat] = n
    if all(k in new for k in ("home", "fashion", "beauty")):
        new["total"] = max(new["home"] + new["fashion"] + new["beauty"], old.get("total", 0))
    print(f"  stats: {new}")
    if new != old:
        json.dump(new, open(path, "w"), indent=1); return True
    return False

def hero_photos(lib):
    """Full-resolution, text-free crops of the home page hero photos (top 74% of the original pin)."""
    from v2 import HERO_PICKS
    import io
    by_slug = {re.sub(r"[^a-z0-9]+", "-", x["title"].lower()).strip("-"): x for x in lib}
    changed = False
    for slug in HERO_PICKS:
        x = by_slug.get(slug)
        path = os.path.join(ROOT, f"assets/hero/{slug}.webp")
        if not x or not x.get("img"): continue
        if os.path.exists(path) and Image.open(path).width >= 1200: continue
        try:
            im = Image.open(io.BytesIO(fetch(re.sub(r"/\d+x/", "/originals/", x["img"])))).convert("RGB")
            if im.width < 1200: continue
            im = im.crop((0, 0, im.width, int(im.height * .74)))
            if im.width > 1800: im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            im.save(path, "WEBP", quality=68, method=6); changed = True
            print(f"  hero photo: {slug} {im.size}")
        except Exception as e:
            print(f"  ! hero photo {slug}: {e}")
    return changed

def main():
    data_path = os.path.join(ROOT, "data/pins.json")
    current = json.load(open(data_path))["featured"]
    known = {}
    for p in current:
        for k in [p["id"]] + p.get("aliases", []): known[k] = p
    for f in ("data/archive.json",):
        fp = os.path.join(ROOT, f)
        if os.path.exists(fp):
            for p in json.load(open(fp)):
                for k in [p["id"]] + p.get("aliases", []): known.setdefault(k, p)

    found = []
    for slug in BOARDS:
        try: found += read_board(slug)
        except Exception as e: print(f"! could not read board {slug}: {e}")
    if not found:
        print("No pins could be read — leaving the website unchanged."); return 0
    found.sort(key=lambda p: -p["when"])
    lib_changed, lib = sync_library(found)
    lib_changed = refresh_stats() or lib_changed
    lib_changed = hero_photos(lib) or lib_changed
    from looks import sync as sync_looks
    lib_changed = sync_looks() or lib_changed
    from inbox import changed as inbox_changed
    lib_changed = inbox_changed() or lib_changed
    lib_changed = buildstate.changed() or lib_changed  # new or fixed code must reach the site
    by_slug = {re.sub(r"[^a-z0-9]+", "-", x["title"].lower()).strip("-"): x["href"] for x in lib}
    newest = found[:HOW_MANY]
    if all(p["id"] in known for p in newest) and [known[p["id"]]["id"] for p in newest] == [p["id"] for p in current]:
        if not any(p.get("source") == "auto" and "raw" not in p for p in current):
            if lib_changed:
                build(); print("Guide library updated."); return 0
            print("No new pins. Nothing to do."); return 0

    from process import process
    featured = []
    for pin in newest:
        if pin["id"] in known:
            featured.append(known[pin["id"]]); continue
        tmp = tempfile.mkdtemp(); src = os.path.join(tmp, "pin.img")
        try:
            open(src, "wb").write(fetch(pin["img_url"]))
        except Exception as e:
            print(f"  ! could not download {pin['img_url']}: {e}"); continue
        # is this one of the pins already on the site (e.g. the hand-tuned ones)?
        match = next((p for p in known.values() if p.get("cat") == pin["cat"] and
                      same_picture(src, os.path.join(ROOT, p["image"]))), None)
        if match:
            match = dict(match); match["aliases"] = sorted(set(match.get("aliases", []) + [pin["id"]]))
            known[pin["id"]] = match; featured.append(match)
            print(f"= already on site: {match['title']}"); continue
        title, desc = page_info(pin["href"])
        title = title or pin["title"].strip() or ocr_title(src) or pin["board"]
        text = desc or pin["text"]
        key = hashlib.sha1(pin["id"].encode()).hexdigest()[:12]
        print(f"+ new pin: {title}")
        try:
            rel = f"assets/pins/{key}"
            r = process(src, os.path.join(ROOT, rel), rel, seed=int(key[:8], 16))
            print("  found:", r["found"])
        except Exception as e:
            print(f"  ! skipped (could not process): {e}"); continue
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        raw = text if len(text) > len(title) else title
        featured.append({"id": pin["id"], "cat": pin["cat"], "href": pin["href"], "image": r["image"],
                         "alt": "", "tag": "", "title": title, "raw": raw,
                         "meta_html": meta_from(text, title), "plate": r["plate"],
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
    for p in featured:
        if p.get("source") == "auto":
            p.setdefault("raw", p["title"])
            if len(p["raw"]) > 72 or "The rule" in p["raw"]:
                p["title"], p["meta_html"] = tidy(p["raw"], p["title"])
            p["alt"] = f"{p['title']} — guide cover"
    for p in featured:   # the board feed can give short-lived pin links; use the real /pin/<number>/ one when known
        real = by_slug.get(re.sub(r"[^a-z0-9]+", "-", p["title"].lower()).strip("-"))
        if real and "/pin/e1_" in p["href"]: p["href"] = real
    json.dump(archive, open(arch_path, "w"), indent=1)
    json.dump({"featured": featured}, open(data_path, "w"), indent=1)
    build()
    print(f"Website rebuilt with {len(featured)} pins.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
