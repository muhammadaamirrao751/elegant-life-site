"""Self-check for the website. Runs in the robot after each rebuild, before publishing.

IF the new build is broken      -> stop, do not publish, the run fails (GitHub emails the owner).
IF the live site does not load  -> status page turns red and the run fails after publishing.
IF something only needs a look  -> status page shows yellow.
It writes status.html. It never opens shop links, so it creates no fake clicks.
"""
import datetime, glob, html, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import toolbox

SITE = "https://elegantlifeguides.com"
AFFID = "3177781"
KEY_PAGES = ["index.html", "about.html", "contact.html", "subscribe.html", "sitemap.xml", "robots.txt",
             "guides/index.html", "topics/bedroom-ideas.html", "topics/bathroom-ideas.html", "topics/living-room-ideas.html", "topics/skincare-routine.html",
             "calculators/index.html", "wellness/calorie-calculator.html", "privacy.html", "terms.html", "cookies.html"]
KEY_PAGES += [f"calculators/{slug}.html" for slug in toolbox.slugs()]


def read(path):
    return open(os.path.join(ROOT, path), encoding="utf-8").read()


def build_checks():
    pages = [p for p in glob.glob("**/*.html", recursive=True, root_dir=ROOT)
             if not p.startswith(("template", "muse", "google")) and p not in ("status.html", "dashboard.html")]
    broken, schema, affiliate = [], [], []
    for page in pages:
        text = read(page)
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
            try:
                json.loads(block)
            except ValueError:
                schema.append(page)
        body = re.sub(r"<script\b.*?</script>", "", text, flags=re.S)
        for link in re.findall(r'(?:href|src)="([^"]+)"', body):
            link = html.unescape(link)
            if "awin1.com/cread" in link and f"awinaffid={AFFID}" not in link:
                affiliate.append(page)
            if re.match(r"(https?:|mailto:|tel:|data:|//|#)", link):
                continue
            link = link.split("#")[0].split("?")[0]
            if not link:
                continue
            target = os.path.normpath(os.path.join(ROOT, link.lstrip("/") if link.startswith("/") else os.path.join(os.path.dirname(page), link)))
            if os.path.isdir(target):
                target = os.path.join(target, "index.html")
            if not os.path.exists(target):
                broken.append(f"{page} -> {link}")
    missing = [p for p in KEY_PAGES if not os.path.exists(os.path.join(ROOT, p))]
    guides = json.load(open(os.path.join(ROOT, "data/guides.json"), encoding="utf-8"))
    written = len([p for p in pages if p.startswith("guides/") and p != "guides/index.html"])
    out = []

    def add(name, bad, detail_ok, detail_bad):
        out.append((name, "red" if bad else "green", detail_bad if bad else detail_ok))

    add("Important pages exist", missing, "All there", "Missing: " + ", ".join(missing))
    add("Links inside the website", broken, "No broken links", f"{len(broken)} broken, e.g. {broken[:3]}")
    add("Information for Google", schema, "Readable", f"Broken on {len(schema)} pages")
    seo = []
    try:
        import xml.dom.minidom
        xml.dom.minidom.parse(os.path.join(ROOT, "sitemap.xml"))
    except Exception:
        seo.append("sitemap.xml cannot be read")
    add("Sitemap can be read", seo, "Yes", "Broken sitemap")
    titles, bad_meta = {}, []
    for page in pages:
        text = read(page)
        if 'content="noindex' in text or 'http-equiv="refresh"' in text:
            continue
        found = re.search(r"<title>(.*?)</title>", text, re.S)
        if found:
            titles.setdefault(found.group(1).strip(), []).append(page)
        if 'rel="canonical"' not in text or any(" alt=" not in tag for tag in re.findall(r"<img\b[^>]*>", re.sub(r"<script\b.*?</script>", "", text, flags=re.S))):
            bad_meta.append(page)
    doubled = [v for v in titles.values() if len(v) > 1]
    add("Every page has its own title", doubled, "Yes", f"Same title on {doubled[:2]}")
    add("Main address and picture text", bad_meta, "All set", f"Missing on {len(bad_meta)} pages, e.g. {bad_meta[:3]}")
    from seofix import pages as seo_pages, indexable, fix_page
    open_loops = [p for p in seo_pages() if fix_page(p, read(p)) != read(p)]
    out.append(("Search problems left open", "yellow" if open_loops else "green",
                f"{len(open_loops)} pages, e.g. {open_loops[:3]}" if open_loops else "None found"))
    add("Our ID on shop links", affiliate, "Correct", f"Missing on {len(set(affiliate))} pages")
    add("Guide pages", written < len(guides), f"{written} pages", f"Only {written} of {len(guides)} built")
    return out, guides


def look_checks(guides):
    """Yellow items: nothing is broken, but someone may want to look."""
    today = datetime.date.today()
    newest = max(datetime.date.fromisoformat(g["added"]) for g in guides.values())
    age = (today - newest).days
    sys.path.insert(0, os.path.join(ROOT, "pipeline"))
    from guides import DEALS, SHOP, NEW_GUIDES_PAUSED
    if NEW_GUIDES_PAUSED:
        out = [("New guides from Pinterest", "green", f"Paused on purpose. Newest: {newest:%-d %b}")]
    else:
        out = [("New guides from Pinterest", "yellow" if age > 3 else "green",
                f"Newest: {newest:%-d %b}" + (" (is Muse still posting?)" if age > 3 else ""))]
    soon = sorted({d[3] for items in DEALS.values() for d in items if d[3] and 0 <= (datetime.date.fromisoformat(d[3]) - today).days <= 7})
    out.append(("Shop deals", "yellow" if soon else "green", "Ending soon: " + ", ".join(soon) if soon else "Nothing ending this week"))
    shop = sum(1 for g in guides.values() if g["slug"] in SHOP)
    out.append(("Guides with a shop link", "green", f"{shop} of {len(guides)}"))
    import extras
    out.append(("Longer guides", "green", f"{len(extras.EXTRA)} of {len(guides)}"))
    from inbox import load
    good, bad = load()
    out.append(("Inbox from Muse", "yellow" if bad else "green",
                f"{len(good)} accepted" + "".join(f"; rejected {n} ({why})" for n, why in bad[:3])))
    from dashboard import entries
    data = entries()
    stale = (today - datetime.date.fromisoformat(data[-1]["date"])).days if data else 99
    out.append(("Weekly report from Muse", "yellow" if stale > 9 else "green",
                f"Last: {data[-1]['date']}" + (" (is Muse still running?)" if stale > 9 else "") if data else "None yet"))
    outside = muse_outside_its_folders()
    out.append(("Muse stays in its folders", "yellow" if outside else "green",
                "Changed: " + ", ".join(outside[:4]) if outside else "Yes"))
    return out


def muse_outside_its_folders():
    """Files changed by recent 'muse:' commits that Muse is not meant to touch."""
    try:
        log = subprocess.run(["git", "log", "--since=7.days", "-i", "--grep=^muse:", "--name-only", "--pretty=format:"],
                             cwd=ROOT, capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return []
    return sorted({f for f in log.split() if not f.startswith(("inbox/", "muse/substack/")) and f not in ("muse/report.md", "muse/metrics.json", "muse/crunchbase-profile.md")})


def live_checks():
    bad = []
    for path in ["/", "/guides/", "/topics/bedroom-ideas.html", "/sitemap.xml"]:
        try:
            req = urllib.request.Request(SITE + path, headers={"User-Agent": "ElegantLife self-check"})
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status != 200:
                    bad.append(f"{path} ({r.status})")
        except Exception as e:
            bad.append(f"{path} ({type(e).__name__})")
    return [("Website is online", "red" if bad else "green", "Problem: " + ", ".join(bad) if bad else "Loading fine")]


def write_status(rows):
    colours = {"green": "#2e9e5b", "yellow": "#d9a400", "red": "#c93c3c"}
    worst = "red" if any(r[1] == "red" for r in rows) else "yellow" if any(r[1] == "yellow" for r in rows) else "green"
    title = {"green": "Everything is working", "yellow": "Working, one thing to look at", "red": "Something is broken"}[worst]
    items = "".join(f'<li><i style="background:{colours[c]}"></i><b>{html.escape(n)}</b><span>{html.escape(str(d))}</span></li>' for n, c, d in rows)
    open(os.path.join(ROOT, "status.html"), "w", encoding="utf-8").write(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex, nofollow"><title>Website status</title><style>'
        'body{font:17px/1.5 system-ui,sans-serif;background:#0b0e15;color:#ede8dc;max-width:560px;margin:0 auto;padding:24px}'
        'h1{font-size:1.5rem}li{list-style:none;display:grid;grid-template-columns:22px 1fr;padding:12px 0;border-bottom:1px solid #2a2f3a}'
        'ul{padding:0}i{width:14px;height:14px;border-radius:50%;margin-top:6px}span{grid-column:2;color:#a3aab6}</style></head><body>'
        f'<h1 style="color:{colours[worst]}">{title}</h1><p>Checked {datetime.date.today():%-d %B %Y} (UTC)</p><ul>{items}</ul></body></html>')


def main():
    build, guides = build_checks()
    live = [] if "--no-live" in sys.argv else live_checks()
    rows = live + build + look_checks(guides)
    for r in rows:
        print(f"{r[1]:6} {r[0]}: {r[2]}")
    if any(r[1] == "red" for r in build):
        print("The new build is broken. Not publishing."); sys.exit(1)
    write_status(rows)
    import extras
    from dashboard import write as write_dashboard
    write_dashboard(rows, list(extras.EXTRA))
    if any(r[1] == "red" for r in live) and os.environ.get("GITHUB_ENV"):
        open(os.environ["GITHUB_ENV"], "a").write("SITE_DOWN=1\n")


if __name__ == "__main__":
    main()
