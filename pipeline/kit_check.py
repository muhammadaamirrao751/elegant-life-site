"""One-off check of the Kit API key (never prints the key or subscriber emails)."""
import os, json, urllib.request, urllib.error

KEY = os.environ.get("KIT_API_KEY", "").strip()
if not KEY:
    raise SystemExit("KIT_API_KEY not set")

def get(path):
    req = urllib.request.Request("https://api.kit.com/v4" + path, headers={"X-Kit-Api-Key": KEY, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}

s, acct = get("/account")
pl = (acct.get("account") or {}).get("plan", {}) if s == 200 else {}
print("account:", s, {"plan": pl.get("plan_type"), "subscriber_limit": pl.get("subscriber_limit")} if s == 200 else "error")
s, forms = get("/forms")
print("forms:", s, [(f.get("id"), f.get("name"), f.get("type")) for f in forms.get("forms", [])] if s == 200 else forms)
s, b = get("/broadcasts")
print("broadcasts:", s, "ok" if s == 200 else b)
s, subs = get("/subscribers?per_page=1")
print("subscribers:", s)
