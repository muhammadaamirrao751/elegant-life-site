"""Tell Bing and other IndexNow search engines which pages are new or changed.

Runs before the rebuild, so it only reports pages that are already live.
The key below is public by design: it must match the file at the site root.
"""
import glob, hashlib, json, os, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = "03fc76f49e0197d39d20961b634cbc07"
SITE = "https://elegantlifeguides.com"
STATE = os.path.join(ROOT, "data/indexnow.json")
PAGES = ["index.html", "about.html", "contact.html", "guides/*.html", "topics/*.html", "calculators/index.html", "wellness/*.html"]


def main():
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}
    new = {}
    for pattern in PAGES:
        for path in sorted(glob.glob(os.path.join(ROOT, pattern))):
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            url = SITE + "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
            new[url] = hashlib.sha1(open(path, "rb").read()).hexdigest()[:12]
    changed = [u for u, h in new.items() if old.get(u) != h]
    if not changed:
        print("IndexNow: nothing new"); return
    body = json.dumps({"host": "elegantlifeguides.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": changed}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=40) as r:
        print(f"IndexNow: sent {len(changed)} pages, answer {r.status}")
    json.dump(new, open(STATE, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
