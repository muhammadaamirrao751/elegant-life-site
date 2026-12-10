"""Builds dashboard.html from the robot's own counts and the numbers Muse records in muse/metrics.json.

The page is public (anyone with the link) and hidden from search. No money figures belong here.
"""
import datetime, html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda v: html.escape(str(v))
# key, label, True when a smaller number is better
CARDS = [("google_clicks", "Google clicks", False), ("google_impressions", "Seen on Google", False),
         ("google_position", "Average position", True), ("google_indexed", "Pages on Google", False),
         ("site_visitors", "Website visitors", False), ("pinterest_impressions", "Pinterest views", False),
         ("pinterest_outbound_clicks", "Pinterest clicks to us", False)]


def _json(path, default):
    try:
        return json.load(open(os.path.join(ROOT, path), encoding="utf-8"))
    except (OSError, ValueError):
        return default


def entries():
    """Muse's weekly rows, oldest first, keeping only well formed ones."""
    out = []
    data = _json("muse/metrics.json", [])
    for row in data if isinstance(data, list) else []:
        try:
            datetime.date.fromisoformat(row["date"])
        except Exception:
            continue
        clean = {"date": row["date"]}
        for key, _, _ in CARDS:
            if isinstance(row.get(key), (int, float)) and not isinstance(row.get(key), bool):
                clean[key] = row[key]
        for key in ("improved", "needs_owner"):
            if isinstance(row.get(key), list):
                clean[key] = [str(x)[:200] for x in row[key][:6]]
        out.append(clean)
    return sorted(out, key=lambda r: r["date"])


def history(longer, guides, pins):
    """One snapshot per day of what the robot can count itself."""
    rows = _json("data/history.json", [])
    today = datetime.date.today().isoformat()
    rows = [r for r in rows if r["date"] != today] + [{"date": today, "longer": longer, "guides": guides, "pins": pins}]
    rows = rows[-180:]
    json.dump(rows, open(os.path.join(ROOT, "data/history.json"), "w"), indent=1)
    return rows


def _spark(values):
    if len(values) < 2:
        return '<div class="flat">Trend appears after the next update</div>'
    lo, hi = min(values), max(values)
    pts = [(i * 200 / (len(values) - 1), 36 - ((v - lo) / ((hi - lo) or 1)) * 32) for i, v in enumerate(values)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<svg viewBox="0 0 200 40" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,40 {line} 200,40" class="a"/>'
            f'<polyline points="{line}" class="l"/></svg>')


def _card(label, series, lower_better=False):
    if not series:
        return f'<div class="card"><h3>{E(label)}</h3><b class="none">No data yet</b></div>'
    date, value = series[-1]
    change = ""
    if len(series) > 1:
        diff = round(value - series[-2][1], 1)
        if diff:
            good = (diff < 0) == lower_better
            change = f'<em class="{"up" if good else "down"}">{"▲" if diff > 0 else "▼"} {abs(diff):g}</em>'
        else:
            change = '<em>no change</em>'
    when = datetime.date.fromisoformat(date).strftime("%-d %b")
    return f'<div class="card"><h3>{E(label)}</h3><b>{value:g}</b>{change}{_spark([v for _, v in series])}<small>as of {when}</small></div>'


def write(rows, longer_slugs):
    guides = {g["slug"]: g for g in _json("data/guides.json", {}).values()}
    pins = _json("data/stats.json", {}).get("total", 0)
    hist = history(len(longer_slugs), len(guides), pins)
    data = entries()
    cards = "".join(_card(label, [(r["date"], r[k]) for r in data if k in r], low) for k, label, low in CARDS)
    site = "".join(_card(label, [(r["date"], r[k]) for r in hist]) for k, label in
                   (("guides", "Guide pages"), ("longer", "Longer guides"), ("pins", "Pins")))
    recent = sorted((guides[s] for s in longer_slugs if s in guides), key=lambda g: g.get("updated", ""), reverse=True)[:8]
    improved = "".join(f'<li><a href="guides/{g["slug"]}.html">{E(g["title"])}</a><span>{E(g.get("updated", ""))}</span></li>' for g in recent)
    latest = lambda key: next((r[key] for r in reversed(data) if key in r), [])
    notes = "".join(f"<li>{E(x)}</li>" for x in latest("improved")) or "<li>Muse has not added a note yet.</li>"
    needs = "".join(f"<li>{E(x)}</li>" for x in (data[-1].get("needs_owner", []) if data else [])) or "<li>Nothing. Relax.</li>"
    worst = "red" if any(r[1] == "red" for r in rows) else "yellow" if any(r[1] == "yellow" for r in rows) else "green"
    banner = {"green": "Everything is working", "yellow": "Working, one thing to look at", "red": "Something is broken"}[worst]
    health = "".join(f'<li><i class="{c}"></i>{E(n)}<span>{E(d)}</span></li>' for n, c, d in rows)
    open(os.path.join(ROOT, "dashboard.html"), "w", encoding="utf-8").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Elegant Life dashboard</title><style>
:root{{--bg:#07090f;--panel:#10141e;--ink:#ede8dc;--muted:#98a0ad;--gold:#d4af37;--hi:#f3dd8f;--line:rgba(212,175,55,.2);--g:#3fbf75;--y:#e5b412;--r:#e05252}}
*{{box-sizing:border-box}}body{{margin:0;background:radial-gradient(900px 500px at 80% -10%,#2a2210,transparent),var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}}
main{{max-width:980px;margin:0 auto;padding:22px 16px 60px}}h1{{font:600 2rem Georgia,serif;color:var(--hi);margin:0}}h2{{font:600 1.25rem Georgia,serif;color:var(--hi);margin:30px 0 12px}}
.pill{{display:inline-block;margin-top:10px;padding:6px 14px;border-radius:99px;border:1px solid var(--line);font-weight:600}}
.pill.green{{color:var(--g)}}.pill.yellow{{color:var(--y)}}.pill.red{{color:var(--r)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}}
.card,.box{{background:linear-gradient(160deg,#141926,var(--panel));border:1px solid var(--line);border-radius:16px;padding:14px}}
.card h3{{margin:0;font-size:.78rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}}.card b{{display:block;font:600 2.1rem Georgia,serif;margin:4px 0}}
.card b.none{{font-size:1.05rem;color:var(--muted)}}em{{font-style:normal;color:var(--muted);font-size:.85rem}}em.up{{color:var(--g)}}em.down{{color:var(--r)}}
svg{{display:block;width:100%;height:40px;margin:6px 0}}.l{{fill:none;stroke:var(--gold);stroke-width:2;vector-effect:non-scaling-stroke}}.a{{fill:rgba(212,175,55,.14)}}
.flat{{height:40px;margin:6px 0;font-size:.75rem;color:var(--muted)}}small{{color:var(--muted)}}
ul{{list-style:none;margin:0;padding:0}}li{{padding:8px 0;border-bottom:1px solid var(--line)}}li:last-child{{border:0}}li span{{display:block;color:var(--muted);font-size:.82rem}}a{{color:var(--hi)}}
i{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:8px}}i.green{{background:var(--g)}}i.yellow{{background:var(--y)}}i.red{{background:var(--r)}}
</style></head><body><main>
<h1>Elegant Life</h1><div class="pill {worst}">● {banner}</div> <small>Updated {datetime.date.today():%-d %B %Y}</small>
<h2>Visitors and search</h2><div class="grid">{cards}</div>
<h2>Your website</h2><div class="grid">{site}</div>
<h2>Needs you</h2><div class="box"><ul>{needs}</ul></div>
<h2>What Muse did</h2><div class="box"><ul>{notes}</ul></div>
<h2>Recently improved guides</h2><div class="box"><ul>{improved}</ul></div>
<h2>System check</h2><div class="box"><ul>{health}</ul></div>
<p><small>Anyone with this link can see this page. It is hidden from Google and holds no money figures.</small></p>
</main></body></html>""")
