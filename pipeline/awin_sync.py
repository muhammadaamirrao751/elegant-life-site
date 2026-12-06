"""Fetch the joined Awin programmes and save them to data/awin_programmes.json.

Reads the token from the AWIN_API_TOKEN environment variable (a GitHub secret).
The token is never printed or written to a file. If anything fails, the
existing file and the website are left untouched.
"""
import os, sys, json, urllib.request

PUBLISHER_ID = os.environ.get("AWIN_PUBLISHER_ID", "3177781")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "awin_programmes.json")

def main():
    token = os.environ.get("AWIN_API_TOKEN", "").strip()
    if not token:
        print("AWIN_API_TOKEN not set; skipping Awin sync.")
        return 0
    url = f"https://api.awin.com/publishers/{PUBLISHER_ID}/programmes?relationship=joined"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            programmes = json.load(r)
    except Exception as e:
        print(f"Awin sync failed ({type(e).__name__}); keeping existing data.")
        return 0
    rows = []
    for p in programmes:
        mid = p.get("id")
        rows.append({
            "mid": mid,
            "name": p.get("name"),
            "site": p.get("displayUrl"),
            "link": f"https://www.awin1.com/cread.php?awinmid={mid}&awinaffid={PUBLISHER_ID}",
        })
    rows.sort(key=lambda x: (x["name"] or "").lower())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump({"publisher": PUBLISHER_ID, "programmes": rows}, f, indent=2)
    print(f"Saved {len(rows)} joined Awin programmes.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
