"""Build the weekly Elegant Life email and create it as a Kit broadcast.

Default: creates a DRAFT in Kit (you press Send). Set KIT_AUTO_SEND=1 to schedule it
to send automatically. Set DRY_RUN=1 to only write the HTML to weekly_preview.html.
Never prints the API key or subscriber addresses.
"""
import os, sys, json, html, datetime, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guides as G

SITE = "https://elegantlifeguides.com"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DISCLOSURE = "Affiliate note: Elegant Life may earn a small commission if you buy through these links, at no extra cost to you."

def pick(n=5):
    data = json.load(open(os.path.join(ROOT, "data", "guides.json")))
    items = sorted(data.values(), key=lambda g: g.get("added", ""), reverse=True)
    cutoff = (datetime.date.today() - datetime.timedelta(days=7)).isoformat()
    recent = [g for g in items if g.get("added", "") >= cutoff]
    # Guides with a shop link first, then the rest, newest first within each group.
    recent.sort(key=lambda g: (0 if G.SHOP.get(g["slug"]) else 1))
    chosen = recent[:n]
    if len(chosen) < 3:  # quiet week: top up with the newest guides that have shop links
        extra = [g for g in items if G.SHOP.get(g["slug"]) and g not in chosen]
        chosen += extra[: 3 - len(chosen)]
    return chosen

def build(chosen):
    today = datetime.date.today().strftime("%d %B %Y")
    rows = []
    for g in chosen:
        url = f'{SITE}/guides/{g["slug"]}.html'
        shop = "".join(
            f'<a href="{html.escape(u)}" rel="sponsored nofollow noopener" style="color:#9a7b1f">{html.escape(t)} &rarr;</a><br>'
            for t, u in (G.SHOP.get(g["slug"]) or []))
        rows.append(
            f'<tr><td style="padding:14px 0;border-bottom:1px solid #eee">'
            f'<a href="{url}" style="font-size:18px;font-weight:bold;color:#222;text-decoration:none">{html.escape(g["title"])}</a><br>'
            f'<span style="color:#666;font-size:14px">{html.escape(g.get("rule",""))}</span><br>'
            f'<a href="{url}" style="color:#9a7b1f">Read the guide &rarr;</a><br>{shop}</td></tr>')
    body = (
        '<div style="max-width:560px;margin:0 auto;font-family:Georgia,serif;color:#222;line-height:1.6">'
        '<h2 style="margin:0 0 6px">The Elegant Life Weekly</h2>'
        f'<p style="color:#888;margin:0 0 16px">{today}</p>'
        '<p>Hello, here are this week\'s favourite ideas for timeless style, a calm home and easy beauty.</p>'
        f'<table width="100%" cellpadding="0" cellspacing="0">{"".join(rows)}</table>'
        f'<p style="font-size:13px;color:#888;margin-top:22px">{DISCLOSURE}</p>'
        '<p style="font-size:13px;color:#888">Elegant Life is run by Muhammad Aamir Rao, Australia. Contact: elegantlifeguides@hotmail.com</p>'
        f'<p style="font-size:13px;color:#888"><a href="{SITE}/guides/" style="color:#888">All guides</a> &middot; '
        '<a href="{{ unsubscribe_url }}" style="color:#888">Unsubscribe</a></p></div>')
    subject = "This week at Elegant Life: " + chosen[0]["title"]
    return subject, body

def main():
    chosen = pick()
    if not chosen:
        print("No guides to send."); return 0
    subject, body = build(chosen)
    if os.environ.get("DRY_RUN") == "1":
        open("weekly_preview.html", "w").write(body); print("Preview written:", subject); return 0
    key = os.environ.get("KIT_API_KEY", "").strip()
    if not key:
        print("KIT_API_KEY not set"); return 1
    payload = {"subject": subject, "content": body, "public": False,
               "description": "Weekly digest " + datetime.date.today().isoformat()}
    if os.environ.get("KIT_AUTO_SEND") == "1":
        payload["send_at"] = (datetime.datetime.utcnow() + datetime.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    req = urllib.request.Request("https://api.kit.com/v4/broadcasts", data=json.dumps(payload).encode(),
        headers={"X-Kit-Api-Key": key, "Content-Type": "application/json", "Accept": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out = json.load(r)
        b = out.get("broadcast", {})
        print("Broadcast created:", b.get("id"), "| mode:", "scheduled" if payload.get("send_at") else "draft", "|", subject)
        return 0
    except urllib.error.HTTPError as e:
        print("Kit refused the broadcast:", e.code, e.read().decode()[:300]); return 1

if __name__ == "__main__":
    sys.exit(main())
