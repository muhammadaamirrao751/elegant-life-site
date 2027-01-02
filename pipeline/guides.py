"""Turn every pin's text into a readable guide page (for Google and AI search engines).

Each guide gets its own page with the full steps, the rule, the picture and a link to the pin,
plus structured data (HowTo / ItemList / FAQ) so search and AI answers can quote it accurately.
"""
import os, re, json, html, datetime
from htmlutil import heading_ids

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT_LABEL = {"home": "Home", "fashion": "Fashion", "beauty": "Beauty"}

def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:70].rstrip("-") or "guide"

def parse_other(raw):
    """Comparison pins ("A vs B — which one wins? X: a. Verdict: ...") and dash lists ("7 ways to X — a, b, c.")."""
    raw = re.sub(r"\s*Save this[^.]*\.?\s*$", "", raw).strip()
    m = re.match(r"(.+?\bvs\b.+?\?)\s+(.*)", raw, re.I)
    if m:
        head, body = m.group(1), m.group(2)
        verdict = ""
        v = re.search(r"Verdict:\s*([^.]+)\.?", body)
        if v: verdict, body = v.group(1).strip().rstrip("."), body[:v.start()]
        steps = [x.strip().rstrip(".") for x in re.split(r"(?<=\.)\s+", body) if ":" in x]
        if len(steps) >= 3: return {"head": head.rstrip("?"), "steps": steps, "rule": verdict}
    m = re.match(r"(\d+\s+[^—–]+?)\s+[—–]\s+(.+?)\.\s*(?:The rule:\s*(.+))?$", raw)
    if m:
        steps = [x.strip() for x in m.group(2).split(",") if x.strip()]
        if len(steps) >= 3:
            return {"head": m.group(1).strip(), "steps": [x[:1].upper() + x[1:] for x in steps], "rule": (m.group(3) or "").strip().rstrip(".")}
    return None

def parse(raw):
    raw = re.sub(r"\(AI[- ]generated[^)]*\)", "", raw or "", flags=re.I)
    raw = re.sub(r"\s+", " ", raw).strip()
    m = re.match(r"(.*?)[.!?]\s+(?=1\s)", raw)
    if not m: return parse_other(raw)
    head = m.group(1).strip()
    body = raw[m.end():]
    steps = []
    for n in range(1, 21):
        mm = re.match(r"%d\s+(.+?)(?:\.\s+|\.$|$)(?=%d\s|The rule|Save this|$)" % (n, n + 1), body)
        if not mm: break
        steps.append(mm.group(1).strip().rstrip(".")); body = body[mm.end():].lstrip()
    if len(steps) < 3: return None
    rule = re.search(r"The rule:\s*([^.]+)\.?", body)
    return {"head": head, "steps": steps, "rule": rule.group(1).strip() if rule else ""}

NOT_BEST = re.compile(r"\b(mistakes|myths|reasons)\b", re.I)

def question(head):
    h = head.rstrip("?.")
    m = re.match(r"\d+\s+ways\s+to\s+(.+)", h, re.I)
    if m: return f"How to {m.group(1)}?"
    m = re.match(r"\d+\s+steps\s+to\s+(.+)", h, re.I)
    if m: return f"How to {m.group(1)}?"
    m = re.match(r"\d+\s+(.+)", h)
    if m: return f"What are the {'' if NOT_BEST.search(m.group(1)) else 'best '}{m.group(1)}?"
    return h + "?"

import research
from priority import META, TITLES
from detail import DETAIL

def meta_for(g):
    """Search-result title (<=60 chars) and description (<=155 chars, whole sentences)."""
    cat = CAT_LABEL.get(g["cat"], g["cat"].title())
    t = g["title"]
    for cand in (f"{t} | Elegant Life", f"{t} | {cat} Guide", t):
        if len(cand) <= 60: title = cand; break
    else:
        title = t[:57].rsplit(" ", 1)[0] + "…"
    n = len(g["steps"])
    head = g["head"].rstrip(".")
    rule = (g["rule"][:1].upper() + g["rule"][1:] + ".") if g["rule"] else ""
    low = lambda x: x if (len(x) > 1 and x.split()[0][1:2].isupper()) or (len(x.split()) > 1 and x.split()[1][:1].isupper()) else x[:1].lower() + x[1:]
    m = re.match(r"\d+\s+ways\s+to\s+(.+)", head, re.I)
    options = []
    if m:
        what = m.group(1)
        first = lambda k: ", ".join(low(x) for x in g["steps"][:k])
        for k in (3, 2, 1):
            options += [f"Learn how to {what} in {n} simple steps: {first(k)} and more. {rule}".strip(),
                        f"How to {what}: {first(k)} and more. {rule}".strip(),
                        f"Learn how to {what} in {n} simple steps: {first(k)} and more."]
    else:
        what = re.sub(r"^\d+\s+", "", head)
        # "Salmon, omega 3 ..." is shortened to "Salmon"; "Do use soft, warm lighting" is one phrase and stays whole
        cut = sum("," in x for x in g["steps"]) > len(g["steps"]) / 2
        names = [low(x.split(",")[0].strip() if cut else x) for x in g["steps"]]
        best = "" if NOT_BEST.search(what) else "best "
        for k in (4, 3, 2):
            options += [f"The {n} {best}{what}: {', '.join(names[:k])} and more, with who each suits. {rule}".strip(),
                        f"The {n} {best}{what}: {', '.join(names[:k])} and more. {rule}".strip()]
    options += [f"{head}: a free {n}-step {cat.lower()} guide with one simple rule. {rule}".strip(), f"{head}: a free {n}-step {cat.lower()} guide."]
    desc = next((o for o in options if 110 <= len(o) <= 155), None) or next((o for o in options if len(o) <= 155), options[-1][:155])
    return title, desc

def answer_text(g):
    s = "; ".join(x[:1].lower() + x[1:] for x in g["steps"])
    a = f"{s[:1].upper() + s[1:]}."
    if g["rule"]: a += f" The rule: {g['rule']}."
    return a


_KEEP = {"French", "Belgian", "Egyptian", "Turkish", "Persian", "Moroccan", "Italian", "Japanese", "Scandinavian", "Retinol", "Christmas"}

_NOT_QUOTED = {"6-reasons-bamboo-sheets-feel-so-soft": ("every wash", "wash after wash")}

def _low(s):
    """Lower the first letter, unless the first word is a name or an abbreviation."""
    first = s.split()[0] if s.split() else ""
    if first in _KEEP or first[1:].lower() != first[1:] or s.startswith(("Vitamin C", "Hyaluronic Acid")):
        return s
    return s[:1].lower() + s[1:]


def quick_answer(g):
    """The answer at the top of a guide: names the subject, gives the real steps, then the rule.

    It must make sense on its own, because search engines and AI assistants quote it alone.
    The same words go in the FAQ data, so the data always matches the page. Nothing is added
    that the guide does not say."""
    if g["slug"] in research.GUIDES:
        return research.GUIDES[g["slug"]]["quick"]
    head = re.split(r"\s+[\u2014\u2013-]\s+", g["head"].rstrip("?."))[0]
    rule = (g["rule"] or "").strip().rstrip(".")
    rule = rule[:1].upper() + rule[1:] + "." if rule else ""
    steps = [s.rstrip(".") for s in g["steps"]]
    head = head.replace("christmas", "Christmas")
    total = len(steps)
    if g["slug"] in _NOT_QUOTED:   # claims we cannot back up are not put in the quoted answer
        steps = [s for s in steps if not any(w in s for w in _NOT_QUOTED[g["slug"]])]
    if re.search(r"\bvs\b", head, re.I):
        points = ". ".join(s[:1].upper() + s[1:] for s in steps)
        return f"{head}: {rule[:1].lower() + rule[1:]} {points}." if rule else f"{head}: {points}."
    if sum(len(s.split()) for s in steps) > 55:   # long steps: keep the part before the first comma
        steps = [s.split(",")[0] for s in steps]
    shown, words = [], 0
    for s in steps:
        if shown and words + len(s.split()) > 58: break
        shown.append(s); words += len(s.split())
    listed = "; ".join(_low(s) for s in shown)
    if len(shown) < total: listed += f"; and {total - len(shown)} more below"
    m = re.match(r"\d+\s+(?:easy\s+|simple\s+)?(?:ways|steps)\s+to\s+(.+)", head, re.I)
    if m: text = f"To {m.group(1)}: {listed}."
    elif re.match(r"\d+\s", head): text = f"The {head[:1].lower() + head[1:]}: {listed}."
    else: text = f"{head}: {listed}."
    return f"{text} {rule}".strip()


def snippet_answer(g):
    """A 40-60 word version of the quick answer, built only from the guide's own steps and rule.

    Shown under each question on the homepage, where 40-60 words is the ideal length for a
    featured-snippet paragraph. Steps are taken in order until the budget is used up, then
    the rule is added if it still fits. Guides with very short steps stay shorter; nothing
    is invented to pad them. The homepage adds "Read the full guide" (4 words) after it,
    so the snippet itself is capped at 56 words."""
    rule = (g["rule"] or "").strip()
    rule_words = len(rule.split()) + 3 if rule else 0  # "The rule: ..." plus full stop
    chosen, total = [], 0
    for s in g["steps"]:
        w = len(s.split())
        if chosen and total + w + rule_words > 56:
            break
        chosen.append(s); total += w
    if not chosen:
        chosen = g["steps"][:1]; total = len(chosen[0].split())
    text = "; ".join(x[:1].lower() + x[1:] for x in chosen)
    text = text[:1].upper() + text[1:] + "."
    if rule and total + rule_words <= 60:
        text += f" The rule: {rule}."
    return text

# Titles that promised a result we cannot back up. The page address stays the same.
CLAIM_FIXES = {"7-ways-to-make-your-hair-grow-faster": {"title": "7 Ways to Care for Hair as It Grows", "head": "7 ways to care for hair as it grows"},
    "dark-walls-cream-linen-warm-brass-light-one-elegant-home-in-three": {"title": "Dark Walls, Cream Linen and Warm Brass: One Elegant Home"}}

# Owner's decision, 13 December 2026: no new guide pages for now, so work goes into the existing ones.
# Set to False to start again (every pin saved in data/library.json since the pause gets a guide at once).
NEW_GUIDES_PAUSED = True

def collect(featured, archive, store_path):
    store = json.load(open(store_path)) if os.path.exists(store_path) else {}
    today = datetime.date.today().isoformat()
    for p in archive + featured:
        raw = p.get("raw")
        g = parse(raw) if raw else None
        if not g: continue
        key = p["id"]
        if key not in store:
            twin = next((k for k, v in store.items() if v["slug"] == slugify(p["title"])), None)
            if twin:   # same guide seen under another pin id: keep one page, prefer the real /pin/<number>/ link
                if re.search(r"/pin/\d+/", p["href"]): store[twin]["pin"] = p["href"]
                continue
            if NEW_GUIDES_PAUSED:
                continue
        old = store.get(key, {})
        slug = old.get("slug") or slugify(p["title"])
        taken = {v["slug"] for k, v in store.items() if k != key}
        base, n = slug, 2
        while slug in taken: slug = f"{base}-{n}"; n += 1
        store[key] = {"slug": slug, "title": old.get("title") or p["title"], "cat": p["cat"], "pin": p["href"], "image": p["image"],
                      # keep hand-edited text once a guide exists (the parser can shorten rules)
                      "head": old.get("head") or g["head"], "steps": old.get("steps") or g["steps"],
                      "rule": old.get("rule") or g["rule"],
                      "added": old.get("added", today),
                      # GEO refresh date: kept once set, so a rebuild never drops it
                      "updated": old.get("updated") or today, "tag": p.get("tag", "")}
    for v in store.values():
        v.update(CLAIM_FIXES.get(v["slug"], {}))
    json.dump(store, open(store_path, "w"), indent=1, ensure_ascii=False)
    return sorted(store.values(), key=lambda g: g["added"], reverse=True)

# Fonts are kept on this site and loaded first. "optional" means a late font never moves the page.
FONTS = "".join(f'<link rel="preload" href="/assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin/>' for f in ("archivo-400", "archivo-600", "cormorant-600"))

CSS = """
@font-face{font-family:Archivo;font-weight:400;font-display:optional;src:url(/assets/fonts/archivo-400.woff2) format("woff2")}
@font-face{font-family:Archivo;font-weight:600;font-display:optional;src:url(/assets/fonts/archivo-600.woff2) format("woff2")}
@font-face{font-family:"Cormorant Garamond";font-weight:600;font-display:optional;src:url(/assets/fonts/cormorant-600.woff2) format("woff2")}
:root{--bg:#faf7f0;--panel:#fff;--ink:#23211d;--muted:#605a50;--gold:#86661c;--gold-hi:#6b5014;--line:rgba(60,48,20,.16)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Archivo,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--gold-hi)}.skip{position:absolute;left:-999px;top:0;z-index:200;background:var(--gold);color:#fff;padding:12px 18px}.skip:focus{left:8px;top:8px}:focus-visible{outline:2px solid var(--gold-hi);outline-offset:3px;border-radius:6px}.top a{display:inline-flex;align-items:center;min-height:44px;padding:0 .3rem;white-space:nowrap}.top span{display:flex;gap:.6rem}@media(max-width:560px){body .top{letter-spacing:.1em;font-size:.75rem;gap:.4rem}.top span{gap:0}.top a{padding:0 .2rem}.top{flex-wrap:wrap}}.crumbs a{display:inline-flex;align-items:center;min-height:44px}.wrap{max-width:1040px;margin:0 auto;padding:1.4rem 1.1rem 4rem}
.top{display:flex;justify-content:space-between;align-items:center;gap:1rem;font:600 .8rem/1 Archivo,sans-serif;letter-spacing:.28em;text-transform:uppercase}
.top a{color:var(--ink);text-decoration:none}.crumbs{margin:2.2rem 0 .6rem;font-size:.8rem;color:var(--muted)}.crumbs a{color:var(--muted)}
.k{color:var(--gold);letter-spacing:.3em;text-transform:uppercase;font-size:.78rem}
h1{font:600 clamp(2rem,5vw,3.2rem)/1.1 "Cormorant Garamond",Georgia,serif;margin:.4rem 0 1rem;color:var(--ink)}
h3{font:600 1.25rem/1.3 "Cormorant Garamond",Georgia,serif;color:var(--ink);margin:1.4rem 0 .3rem}
h2{font:600 1.7rem/1.2 "Cormorant Garamond",Georgia,serif;color:var(--ink);margin:2.4rem 0 .8rem}
.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:2.2rem;align-items:start}
@media(max-width:760px){.grid{grid-template-columns:1fr}}
.pic img{width:100%;height:auto;border-radius:14px;border:1px solid var(--line);display:block}
ol.steps{counter-reset:s;list-style:none;padding:0;margin:0}ol.steps li{counter-increment:s;position:relative;padding:.7rem 0 .7rem 3rem;border-bottom:1px solid var(--line)}
ol.steps li:before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:.62rem;color:var(--gold);font:600 1.15rem "Cormorant Garamond",serif}
.rule{margin:1.4rem 0;padding:1rem 1.2rem;border-left:3px solid var(--gold);background:rgba(212,175,55,.07);border-radius:0 10px 10px 0}
.btn{display:inline-block;margin-top:.6rem;padding:.8rem 1.3rem;border-radius:999px;background:var(--ink);color:#fff;font-weight:600;text-decoration:none}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:1.1rem}
.card{display:block;text-decoration:none;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.card img{width:100%;aspect-ratio:2/3;object-fit:cover;display:block}.card div{padding:.8rem .9rem 1rem}.card b{display:block;font:600 1.15rem/1.25 "Cormorant Garamond",serif;color:var(--ink)}
.art{max-width:760px;margin:0 auto}.by{margin:-.4rem 0 1.2rem;font-size:.85rem;color:var(--muted)}.lead-photo{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;border-radius:16px;margin:0 0 1.4rem}.art .pic{max-width:420px;margin:1.6rem auto 0}.toc{margin:1.4rem 0;padding:1rem 1.2rem;background:var(--panel);border:1px solid var(--line);border-radius:14px}.toc ul{margin:.3rem 0 0;padding-left:1.1rem}.toc a{display:inline-flex;align-items:center;min-height:36px;color:var(--ink)}h2{scroll-margin-top:14px}.share{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem;margin:1.4rem 0}.share a{display:inline-flex;align-items:center;min-height:44px;padding:0 1rem;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--ink);text-decoration:none}
.card span{font-size:.8rem;color:var(--muted)}.muted{color:var(--muted)}footer{margin-top:3.5rem;color:var(--muted);font-size:.85rem}

/* motion polish */
.bar{position:fixed;top:0;left:0;right:0;height:2px;z-index:50;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,#8a6d1f,var(--gold-hi),var(--gold));box-shadow:0 0 10px rgba(243,221,143,.6);pointer-events:none}
.js .rv{opacity:0;transform:translateY(22px);transition:opacity .8s ease var(--d,0s),transform .9s cubic-bezier(.2,.75,.15,1) var(--d,0s)}
.js .rv.in{opacity:1;transform:none}
.js h1.rv{transform:translateY(28px);filter:blur(6px);transition:opacity .9s ease,transform 1s cubic-bezier(.2,.75,.15,1),filter .9s ease}
.js h1.rv.in{filter:none}
.pic{overflow:hidden;border-radius:14px}.js .pic img{transform:scale(1.08);transition:transform 1.6s cubic-bezier(.2,.75,.15,1)}.js .pic.in img{transform:scale(1)}
ol.steps li{transition:padding-left .35s cubic-bezier(.2,.7,.2,1),background .35s}
ol.steps li:hover{padding-left:3.35rem;background:linear-gradient(90deg,rgba(212,175,55,.08),transparent 70%)}
ol.steps li:before{transition:transform .35s cubic-bezier(.2,.7,.2,1)}ol.steps li:hover:before{transform:translateX(4px)}
.rule{position:relative;overflow:hidden}.rule:after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 35%,rgba(243,221,143,.16) 50%,transparent 65%);transform:translateX(-100%)}
.js .rule.in:after{animation:sheen 1.6s .4s cubic-bezier(.2,.75,.15,1) forwards}@keyframes sheen{to{transform:translateX(100%)}}
.btn{transition:transform .25s cubic-bezier(.2,.7,.2,1),box-shadow .3s,background .3s}.btn:hover{background:var(--gold-hi);color:#fff;transform:translateY(-2px);box-shadow:0 12px 30px -10px rgba(212,175,55,.6)}
.card{transition:transform .5s cubic-bezier(.2,.7,.2,1),border-color .3s,box-shadow .5s}.card img{transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.card:hover,.card:focus-visible{transform:translateY(-5px);border-color:var(--gold);box-shadow:0 22px 40px -24px rgba(60,45,10,.35)}.card:hover img{transform:scale(1.05)}
.shop{margin:16px 0 22px;padding:16px 18px;border:1px solid rgba(212,175,55,.45);border-radius:14px;background:rgba(212,175,55,.07)}#shop,#deals{scroll-margin-top:16px}.shop-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}.shop-links .btn{margin:0}#shop p{margin:10px 0 6px}
.top a{transition:color .3s}.top a:hover{color:var(--gold-hi)}
.top{flex-wrap:wrap;row-gap:0}.top nav{display:flex;flex-wrap:wrap;column-gap:1.1rem}.top .brand{font-weight:600}@media(max-width:700px){body .top{display:block;letter-spacing:.02em}body .top nav{column-gap:.8rem;font-size:.65rem;letter-spacing:0}body .top nav a{padding:0 .1rem}}
@media (prefers-reduced-motion: reduce){.bar{display:none}.js .rv,.js .pic img,.js h1.rv{opacity:1!important;transform:none!important;filter:none!important;transition:none}.rule:after{display:none}ol.steps li,.card,.card img,.btn{transition:none}}
"""

def page(title, desc, canonical, body, ld, image=None, prefix=""):
    ld_html = "".join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>" for d in ld)
    og_img = image or f"{SITE}/assets/og.jpg"
    shop_nav = '<a href="#shop">Shop</a>' if 'id="shop"' in body else ""
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"/>
<meta name="robots" content="index, follow, max-image-preview:large"/><link rel="canonical" href="{canonical}"/>
<meta property="og:site_name" content="Elegant Life"/><meta property="og:type" content="article"/><meta property="og:title" content="{html.escape(title)}"/>
<meta property="og:description" content="{html.escape(desc)}"/><meta property="og:url" content="{canonical}"/><meta property="og:image" content="{og_img}"/>
<meta name="twitter:card" content="summary_large_image"/><meta name="theme-color" content="#faf7f0"/>
<link rel="icon" href="{prefix}assets/og.jpg"/><link rel="alternate" type="text/plain" title="llms.txt" href="{prefix}llms.txt"/><link rel="alternate" type="application/rss+xml" title="Elegant Life guides" href="/feed.xml"/>
{FONTS}
<style>{CSS}</style>
{ld_html}
</head><body><a class="skip" href="#main">Skip to content</a><div class="wrap">
<header class="top"><a class="brand" href="{prefix}./">Elegant Life</a><nav aria-label="Main"><a href="{prefix}topics/home-decor-ideas.html">Home decor</a><a href="{prefix}topics/fashion-style.html">Fashion</a><a href="{prefix}topics/skincare-routine.html">Beauty</a><a href="{prefix}calculators/">Calculators</a><a href="{prefix}motion.html#studio">Studio</a>{shop_nav}<a href="{prefix}search.html">Search</a></nav></header>
<main id="main">{body}</main>
<footer>© Elegant Life · Home, fashion &amp; beauty guides · <a href="{prefix}guides/">All guides</a> · <a href="{prefix}calculators/">Calculators</a> · <a href="https://elegantlifeofficial.wordpress.com/" target="_blank" rel="noopener">Blog</a> · <a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest</a> · <a href="{prefix}./">Home</a> · <a href="{prefix}privacy.html">Privacy</a> · <a href="{prefix}terms.html">Terms</a> · <a href="{prefix}cookies.html">Cookies</a> · <a href="{prefix}contact.html">Contact</a></footer>
</div><script>(function(){{var d=document.documentElement;d.classList.add("js");var rm=matchMedia("(prefers-reduced-motion: reduce)").matches;
function go(){{var sel="h1,.tldr,h2,ol.steps li,.rule,.pic,.card,.btn,.crumbs,.k,details";var els=[].slice.call(document.querySelectorAll(sel));
var n={{}};els.forEach(function(e){{e.classList.add("rv");var p=e.parentNode;n[p]=(n[p]||0);if(e.matches("ol.steps li,.card")){{e.style.setProperty("--d",(Math.min(n[p]++,8)*0.07)+"s")}}}});
if(rm||!("IntersectionObserver" in window)){{els.forEach(function(e){{e.classList.add("in")}});return}}
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}})}},{{rootMargin:"0px 0px -8% 0px",threshold:.08}});
els.forEach(function(e){{io.observe(e)}});
var b=document.createElement("div");b.className="bar";document.body.appendChild(b);var t=0;
addEventListener("scroll",function(){{if(t)return;t=requestAnimationFrame(function(){{t=0;var h=d.scrollHeight-innerHeight;b.style.transform="scaleX("+(h>0?scrollY/h:0)+")"}})}},{{passive:true}})}}
if(document.readyState!="loading")go();else document.addEventListener("DOMContentLoaded",go)}})();</script></body></html>"""
    return heading_ids(doc)

# Defaults, so a page built on its own (not through generate.py) never gets empty links.
SITE = "https://elegantlifeguides.com"
PINTEREST = "https://www.pinterest.com/raotraders429/"
# One trusted source per guide where it counts (checked 10 Dec 2026). Each note says only what that page says.
_AAD = "American Academy of Dermatology"
_SF = "Sleep Foundation"
_AAD_URL = "https://www.aad.org/public/"
_SUN = (_AAD, "Five unsafe skin care trends to avoid", "https://www.aad.org/news/5-unsafe-skin-care-trends-to-avoid",
        "Use a broad-spectrum, water-resistant sunscreen of SPF 30 or higher on skin not covered by clothing, and reapply every two hours or after swimming or sweating.")
_TIPS = (_AAD, "10 skin care secrets for healthier-looking skin", _AAD_URL + "everyday-care/skin-care-secrets/routine/healthier-looking-skin",
         "Wash gently with warm water, a mild cleanser and your fingertips, then pat dry. Do not scrub. Outdoors, use broad-spectrum, water-resistant sunscreen of SPF 30 or higher.")
_BED = (_SF, "Bedroom environment", "https://www.sleepfoundation.org/bedroom-environment",
        "Around 18.3\u00b0C (65\u00b0F) is generally considered ideal for sleep. Keep light low, block noise, and keep screens, including a TV, out of the bedroom.")
_HAIR = (_AAD, "Tips for healthy hair", _AAD_URL + "everyday-care/hair-scalp-care/hair/healthy-hair-tips",
    "Wash your hair based on how often it gets dirty or oily, and apply shampoo to the scalp rather than the whole length.")
_FACE = (_AAD, "Face washing 101", _AAD_URL + "everyday-care/skin-care-basics/care/face-washing-101",
    "Wash your face in the morning, at night and after heavy sweating, using your fingertips rather than a cloth or sponge.")
_PATCH = (_AAD, "How to test skin care products", _AAD_URL + "everyday-care/skin-care-secrets/prevent-skin-problems/test-skin-care-products",
    "Test a new product on a small spot twice a day for seven to 10 days. Stop using it if the skin turns red, itchy or swollen.")
SOURCES = {
    "7-drugstore-beauty-finds-that-look-luxe": ("US Food and Drug Administration", "Cosmetic ingredient names", "https://www.fda.gov/cosmetics/cosmetics-labeling/cosmetic-ingredient-names",
        "Cosmetic ingredients must be listed by their common names, generally in descending order of predominance."),
    "6-sheet-fabrics-to-know-for-better-sleep": ("Sleep Foundation", "Sateen vs percale", "https://www.sleepfoundation.org/bedding-information/sateen-vs-percale",
        "Percale has a one-over, one-under weave, a crisp smooth feel and is highly breathable. Sateen is silky-smooth and more prone to hold heat."),
    "6-reasons-bamboo-sheets-feel-so-soft": ("US Federal Trade Commission", "How to avoid bamboozling your customers", "https://www.ftc.gov/system/files/documents/plain-language/alt172-how-avoid-bamboozling-your-customers.pdf",
        "Most bamboo textiles are rayon, and rayon made from bamboo should be labelled as rayon, for example rayon made from bamboo."),
    "7-ways-to-make-your-bed-look-like-a-hotel-bed": ("Sleep Foundation", "Sateen vs percale", "https://www.sleepfoundation.org/bedding-information/sateen-vs-percale",
        "Percale has a one-over, one-under weave, a crisp smooth feel and is highly breathable. Sateen is silky-smooth and more prone to hold heat."),
    "7-hair-washing-mistakes-that-damage-your-hair": (_AAD, "10 hair care habits that can damage your hair",
        _AAD_URL + "everyday-care/hair-scalp-care/hair/habits-that-damage-hair",
        "Massage shampoo into the scalp, condition after every shampoo, and wrap hair in a towel instead of rubbing it."),
    "7-skincare-mistakes-that-cause-breakouts": (_AAD, "10 skin care habits that can worsen acne",
        _AAD_URL + "diseases/acne/skin-care/habits-stop",
        "Wash twice a day and after sweating, do not scrub or squeeze, and give an acne treatment 6 to 8 weeks before judging it."),
    "7-foods-that-give-you-clear-skin": (_AAD, "Can the right diet get rid of acne?",
        _AAD_URL + "diseases/acne/causes/diet",
        "The evidence on food and acne is limited. A low-glycemic diet may help some people, and diet does not replace skin care or treatment."),
    "vitamin-c-vs-retinol-which-one-wins": (_AAD, "Retinoid or retinol?",
        _AAD_URL + "everyday-care/skin-care-secrets/anti-aging/retinoid-retinol",
        "Use retinol at night, start with a low strength every other night, and protect skin from the sun by day. Do not use retinoids during pregnancy."),
    "7-summer-skincare-tips-for-healthy-glowing-skin": _SUN,
    "5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each": _SUN,
    "7-skincare-rules-for-healthy-skin": _TIPS,
    "7-skincare-mistakes-that-dry-out-your-skin": _TIPS,
    "7-ways-to-sleep-cooler-on-hot-nights": (_SF, "Bedroom environment", "https://www.sleepfoundation.org/bedroom-environment",
        "Around 18.3\u00b0C (65\u00b0F) is generally considered ideal for sleep. If you are too warm, remove a layer of bedding or wear lighter sleepwear."),
    "7-ways-to-style-a-bedroom-for-better-sleep": _BED,
    "5-bedroom-mistakes-that-ruin-your-sleep-space": _BED,
    "7-hair-products-for-every-hair-type": _HAIR,
    "7-hair-rules-for-healthy-hair": _HAIR,
    "7-ways-to-make-your-hair-grow-faster": _HAIR,
    "7-ways-to-style-curly-hair": (_AAD, "6 curly hair care tips from dermatologists",
        _AAD_URL + "everyday-care/hair-scalp-care/hair/curly-hair-care",
        "Wash curly hair only when needed, at least every 2 to 3 weeks, and apply a thick conditioner after washing."),
    "6-hair-color-ideas-for-brunettes": ("NHS", "Hair dye reactions", "https://www.nhs.uk/conditions/hair-dye-reactions/",
        "Test the dye on a strand of hair at least 48 hours before you use it, follow the packet instructions, and do not use it if you react."),
    "7-steps-for-a-night-skincare-routine": _FACE,
    "7-steps-for-the-perfect-night-skincare-routine": _FACE,
    "7-steps-for-a-relaxing-sunday-skincare-reset": (_AAD, "How to safely exfoliate at home",
        _AAD_URL + "everyday-care/skin-care-secrets/routine/safely-exfoliate-at-home",
        "Be gentle, moisturise straight after exfoliating, and exfoliate less often the stronger the method is."),
    "6-travel-skincare-tips-for-long-flights": (_AAD, "Dermatologists' top tips for relieving dry skin",
        _AAD_URL + "everyday-care/skin-care-basics/dry/dermatologists-tips-relieve-dry-skin",
        "Use a gentle cleanser, and put moisturiser on while skin is still damp and whenever it feels dry."),
    "7-ways-to-get-glowing-skin-without-makeup": _TIPS,
    "7-affordable-swaps-for-glowing-skin": _PATCH,
    "7-ingredients-for-glowing-skin": _PATCH,
    "6-serum-ingredients-that-matter": _PATCH,
    "7-ways-to-use-a-vitamin-c-serum": _PATCH,
}


import evidence
SOURCES.update({k: v for k, v in evidence.SOURCES.items() if k not in SOURCES})


# The owner's own Pinterest pictures shown inside a guide. They are made with AI tools, so the caption always says so.
PICTURES = {
    "7-ways-to-make-your-bed-look-like-a-hotel-bed": (
        "assets/guides/hotel-bed-example.webp",
        "White hotel style bed with four plump pillows, a folded cream throw across the foot and a bench at the end",
        "The finished look: flat white layers, four pillows and one folded throw. Illustration made with AI tools, from our Pinterest."),
}


def picture_html(slug):
    if slug not in PICTURES:
        return ""
    src, alt, note = PICTURES[slug]
    return (f'<figure style="margin:1.5rem 0;max-width:420px"><img src="../{src}" width="760" height="1140" alt="{html.escape(alt)}" loading="lazy" style="width:100%;height:auto;border-radius:12px"/>'
            f'<figcaption class="muted"><small>{html.escape(note)}</small></figcaption></figure>')


def source_html(slug):
    if slug not in SOURCES:
        return ""
    org, title, url, note = SOURCES[slug]
    return (f'<p class="rule"><b>What the experts say:</b> {html.escape(note)}<br><span class="muted">Source: '
            f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(org)}: {html.escape(title)}</a> (read {evidence.CHECKED})</span></p>')

PERSON = {"@type": "Person", "name": "Muhammad Aamir Rao", "url": "https://elegantlifeguides.com/about.html#author", "jobTitle": "Founder and editor, Elegant Life"}
BOARDS = ["elegant-home-decor-ideas", "elegant-outfit-ideas-fashion-tips", "elegant-beauty-skincare-tips"]

# Affiliate "shop the look" links (Sovrn Commerce), keyed by guide slug.
SHOP = {
    "7-ways-to-style-a-cream-sofa": [
        ("Shop soft throw blankets", "https://sovrn.co/kq7pq9i"),
    ],
    # Awin: SimpleProject (Shenzhen Cangyu Technology), advertiser 99013. Never use coupon/promo-code wording.
    "7-ways-to-make-your-bathroom-look-expensive": [
        ("Shop stylish bathroom remodel ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781"),
    ],
    # SimpleProject product links (bathroom board)
    "7-ways-a-floating-vanity-makes-a-small-bathroom-feel-bigger": [("Shop floating vanities at SimpleProject", "https://tidd.ly/491fqNA")],
    "7-farmhouse-and-rattan-vanity-ideas-for-a-warm-elegant-bathroom": [
        ("Shop farmhouse vanities at SimpleProject", "https://tidd.ly/4tCOUUd"),
        ("Shop rattan vanities at SimpleProject", "https://tidd.ly/3VwlaeP")],
    "7-smart-ways-to-add-a-basement-bathroom-anywhere": [("Shop basement bathroom essentials at SimpleProject", "https://tidd.ly/4kPMq2n")],
    "6-curbless-walk-in-shower-looks-with-frameless-glass": [("Shop shower doors and bathroom ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "7-lighted-mirror-cabinet-ideas-for-a-luxe-bathroom": [("Shop mirror cabinets and bathroom ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    # Sleep Zone (bedding board)
    "7-ways-to-sleep-cooler-on-hot-nights": [("Shop cooling bedding at Sleep Zone", "https://tidd.ly/49ytqyq")],
    "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom": [("Shop linen bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "6-reasons-bamboo-sheets-feel-so-soft": [("Shop bamboo sheets at Sleep Zone", "https://tidd.ly/4B9ZODd")],
    "7-steps-to-style-a-duvet-cover-like-a-luxury-hotel": [("Shop duvet covers at Sleep Zone", "https://tidd.ly/3XMOI8Q")],
    "7-ways-to-layer-your-bedding": [("Shop comforter sets at Sleep Zone", "https://tidd.ly/3XfNZNn")],
    # Awin: Simbye travel eSIMs (30-day cookie). No paid search, no prices or "free" claims, only Simbye-issued codes.
    "7-ways-to-pack-for-a-chic-city-break": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    # Pin batch 6 Dec 2026: links wait here until each guide's pin is live.
    "7-ways-to-layer-your-bedding-for-a-cozy-bedroom": [("Shop comforter sets at Sleep Zone", "https://tidd.ly/3XfNZNn")],
    "7-ways-to-make-a-small-bathroom-feel-like-a-hotel": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "6-double-vanity-ideas-for-a-shared-bathroom": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "7-bathroom-storage-ideas-that-hide-clutter": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "6-black-fixture-ideas-for-a-modern-bathroom": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "7-ways-to-update-a-rental-bathroom-without-renovating": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "6-freestanding-tub-ideas-for-a-spa-feel": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "7-bathroom-lighting-tips-for-a-flattering-glow": [("Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781")],
    "7-ways-to-make-your-bed-look-like-a-hotel-bed": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "6-sheet-fabrics-to-know-for-better-sleep": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "7-neutral-bedding-ideas-for-a-calm-bedroom": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "6-ways-to-make-a-cozy-winter-bed": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "7-ways-to-keep-white-bedding-bright": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "6-pillow-arrangements-for-a-styled-bed": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "7-guest-bedroom-ideas-that-feel-like-a-hotel": [("Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP")],
    "7-bags-every-elegant-wardrobe-needs": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "6-ways-to-style-a-crossbody-bag": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "7-evening-clutch-ideas-for-holiday-parties": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "6-winter-bag-colours-that-go-with-everything": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "7-ways-to-keep-your-handbag-looking-new": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "6-tote-bag-outfits-for-everyday-errands": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "7-holiday-party-outfits-that-look-expensive": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "6-ways-to-style-a-long-skirt-in-winter": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "7-old-money-outfit-ideas-for-everyday": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "6-ways-to-style-a-knit-sweater-elegantly": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "7-neutral-outfit-formulas-that-always-work": [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")],
    "7-airport-outfits-that-look-effortless": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "7-carry-on-essentials-for-stress-free-flights": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "6-ways-to-stay-connected-when-you-travel-abroad": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "7-packing-tips-for-a-week-in-europe": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "6-travel-skincare-tips-for-long-flights": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "7-hotel-room-hacks-for-a-better-stay": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "6-ways-to-pack-light-for-a-winter-trip": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    "7-things-to-do-before-an-international-trip": [("Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb")],
    # Added 2026-12-07: remaining supplier-topic guides (Awin links).
    **{s: [(t, u)] for s, t, u in (
        ("6-small-bathroom-ideas-that-save-space-and-look-luxe", "Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781"),
        ("6-ways-to-add-warmth-to-a-white-bathroom", "Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781"),
        ("7-bathroom-mirror-ideas-that-make-a-statement", "Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781"),
        ("7-calm-touches-for-a-spa-bathroom-at-home", "Shop bathroom vanities and ideas at SimpleProject", "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781"),
        ("5-bedroom-mistakes-that-ruin-your-sleep-space", "Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP"),
        ("6-bedding-colours-that-make-a-bedroom-feel-calm", "Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP"),
        ("7-bedroom-rules-for-a-calm-room", "Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP"),
        ("7-ways-to-style-a-bedroom-for-better-sleep", "Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP"),
        ("7-ways-to-style-a-small-bedroom", "Shop bedding at Sleep Zone", "https://tidd.ly/4fzrxoP"),
        ("6-small-bag-outfits-for-a-night-out", "Shop elegant bags and accessories at Ecosusi", "https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781"),
        ("7-elegant-work-totes-for-the-office", "Shop elegant bags and accessories at Ecosusi", "https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781"),
        ("7-ways-to-style-a-tote-bag-for-work", "Shop elegant bags and accessories at Ecosusi", "https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781"),
        ("cheap-vs-expensive-handbag-which-look-wins", "Shop elegant bags and accessories at Ecosusi", "https://www.awin1.com/cread.php?awinmid=23275&awinaffid=3177781"),
        ("7-packing-tips-for-a-beach-holiday", "Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb"),
        ("7-tips-for-your-first-solo-trip-abroad", "Get a travel eSIM for your trip at Simbye", "https://tidd.ly/4AoUtbb"),
    )},
    # Awin: Ecosusi Fashion (US) — bags and accessories for every fashion guide.
    **{s: [("Shop elegant bags and accessories at Ecosusi", "https://tidd.ly/493MW5H")] for s in (
        "7-ways-to-style-wide-leg-trousers", "7-ways-to-style-a-camel-coat",
        "white-shirt-vs-black-shirt-which-one-wins", "5-fashion-myths-that-make-you-look-older-and-the-truth",
        "6-bow-bag-outfits-for-cute-everyday-looks", "6-dark-academia-outfits-finished-with-the-right-bag",
        "7-easy-straw-bag-looks-for-spring", "7-vintage-style-vegan-leather-bags-that-look-timeless")},
}


# Official advertiser codes from Awin "Offers" (text, code, link, last day ISO or "").
# Awin terms: never write "<brand> coupon/promo/discount code" wording; expired deals hide automatically.
SP = "https://www.awin1.com/cread.php?awinmid=99013&awinaffid=3177781"
DEALS = {
    # Simbye reader code, issued to us on Awin: 15% off eSIMs, not valid on phone numbers or wallet top-ups, not combinable.
    "7-airport-outfits-that-look-effortless": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "7-carry-on-essentials-for-stress-free-flights": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "6-ways-to-stay-connected-when-you-travel-abroad": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "7-packing-tips-for-a-week-in-europe": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "6-travel-skincare-tips-for-long-flights": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "7-hotel-room-hacks-for-a-better-stay": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "6-ways-to-pack-light-for-a-winter-trip": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "7-things-to-do-before-an-international-trip": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "7-ways-to-pack-for-a-chic-city-break": [("Reader offer: 15% off eSIMs", "ELEGANTLIFE15", "https://tidd.ly/4AoUtbb", "")],
    "7-ways-to-make-your-bathroom-look-expensive": [
        ("Winter sale: 10% off sitewide", "COZY10", SP, "2026-12-14"),
        ("Up to 46% off new bathroom arrivals", "TRYME", SP, ""),
        ("First order: save up to $522", "HELLO", SP, ""),
    ],
}


def deals_html(slug):
    today = datetime.date.today().isoformat()
    items = [d for d in DEALS.get(slug, []) if not d[3] or d[3] >= today]
    if not items:
        return ""
    import cards
    label = " - affiliate link" if slug in cards.CARDS else ""
    lis = "".join(f'<li><a href="{html.escape(u)}" target="_blank" rel="sponsored nofollow noopener">{html.escape(t)}{label}</a> with code <b>{html.escape(c)}</b>'
                  + (f' <span class="muted">(ends {datetime.date.fromisoformat(e).strftime("%-d %b")})</span>' if e else "") + "</li>"
                  for t, c, u, e in items)
    return (f'<div class="shop" id="deals"><b>Current deals:</b><ul>{lis}</ul>'
            '<p class="muted"><small>Affiliate links: we may earn a small commission, at no extra cost to you.</small></p></div>')


SIGNUP_CTA = (
    '<div class="signup" style="margin:30px 0;padding:20px 22px;border:1px solid rgba(212,175,55,.35);border-radius:14px;background:rgba(212,175,55,.06)">'
    '<b style="font-size:19px">Get one calm idea a week</b>'
    '<p class="muted" style="margin:6px 0 12px">Our best new guides for style, home and beauty, in one short email. Free, and you can unsubscribe any time.</p>'
    '<a class="btn" href="{prefix}subscribe.html">Join the weekly list</a></div>')

def shop_html(slug):
    """Shop box shown at the top of a guide, with the disclosure next to the links."""
    items = SHOP.get(slug)
    more = '<a href="#deals">See current deals ↓</a>' if deals_html(slug) else ""
    import cards
    if slug in cards.CARDS:
        return f'<div class="shop" id="shop">{cards.box(slug, items or ())}{more}</div>'
    if not items:
        return ""
    links = "".join(f'<a class="btn" href="{html.escape(u)}" target="_blank" rel="sponsored nofollow noopener">{html.escape(t)} →</a>' for t, u in items)
    return (f'<div class="shop" id="shop"><b>Shop the look</b><div class="shop-links">{links}</div>'
            '<p class="muted"><small>Affiliate note: Elegant Life may earn a small commission if you buy through these links, at no extra cost to you.</small></p>'
            f'{more}</div>')


def shop_again(slug):
    """The same shop links once more, below a long guide. Product cards show once, at the top."""
    import cards
    if slug in cards.CARDS:
        return ""
    return shop_html(slug).replace(' id="shop"', "").replace('<a href="#deals">See current deals ↓</a>', "")


def blog_html(slug):
    """A button to the blog post that tells the same story, when there is one."""
    from build_wp_mapping import BLOG, DECISIONS
    post = next((wp for wp, gs, _ in DECISIONS if gs == slug), None)
    return f'<a class="btn" href="{BLOG}/{post}/" target="_blank" rel="noopener">Read more on the blog</a> ' if post else ""

def write_all(guides, site, pinterest):
    global SITE, PINTEREST
    SITE, PINTEREST = site, pinterest
    out = os.path.join(ROOT, "guides"); os.makedirs(out, exist_ok=True)
    keep = set()
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "Elegant Life", "url": SITE + "/",
           "logo": SITE + "/assets/og.jpg", "sameAs": [PINTEREST, "https://elegantlifeofficial.wordpress.com/"] + [PINTEREST + b + "/" for b in BOARDS]}
    from topics import back_link, write as write_topics
    import extras
    import article
    import musepages
    by_slug = {x["slug"]: x for x in guides}
    write_topics(guides, SITE)
    import readnext
    next_links = readnext.build(guides)
    for i, g in enumerate(guides):
        if g["slug"] in TITLES: g["title"] = TITLES[g["slug"]]  # guides that competed for the same search
        url = f"{SITE}/guides/{g['slug']}.html"; img = f"{SITE}/{g['image']}"
        q = question(g["head"]); cat = CAT_LABEL.get(g["cat"], g["cat"].title())
        better = research.GUIDES.get(g["slug"], {})
        upd = max(g.get("updated") or g["added"], better.get("updated", ""))
        upd_long = datetime.date.fromisoformat(upd).strftime("%-d %B %Y")
        meta_title, desc = better.get("meta") or META.get(g["slug"]) or meta_for(g)
        # the next 9 in the same category (wrapping round), so every guide gets links from 9 others
        same = [r for r in guides if r["cat"] == g["cat"]]
        k = next(n for n, r in enumerate(same) if r is g)
        related = [same[(k + n) % len(same)] for n in range(1, min(10, len(same)))] or [r for r in guides if r is not g][:6]
        d = DETAIL.get(g["slug"], {})
        why = d.get("steps", [])
        if len(why) != len(g["steps"]): why = []  # the pin changed: never pair text with the wrong step
        ld = [
            {"@context": "https://schema.org", "@type": "HowTo", "name": g["title"], "description": desc,
             "image": img, "url": url, "datePublished": g["added"], "dateModified": upd, "author": PERSON, "publisher": org,
             "mainEntityOfPage": url, "inLanguage": "en", "about": cat,
             "step": [{"@type": "HowToStep", "position": n + 1, "name": s, "text": f"{s}. {why[n]}" if why else s} for n, s in enumerate(g["steps"])]},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "text": q, "dateCreated": g["added"],
                 "acceptedAnswer": {"@type": "Answer", "text": quick_answer(g)}}]
                + [{"@type": "Question", "name": a, "text": a, "dateCreated": g["added"],
                    "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in extras.faq(g["slug"])]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Elegant Life", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]},
        ]
        if g["slug"] in SOURCES:
            ld[0]["citation"] = SOURCES[g["slug"]][2]
        steps = "".join(f"<li><strong>{html.escape(s)}</strong><p>{html.escape(why[n])}</p></li>" if why else f"<li>{html.escape(s)}</li>"
                        for n, s in enumerate(g["steps"]))
        intro = "".join(f"<p>{html.escape(x)}</p>" for x in d.get("intro", []))
        rule = html.escape(g["rule"][:1].upper() + g["rule"][1:])
        # A full answer, not a slogan: this is the part search engines and AI assistants quote.
        quick = f'<p class="tldr"><b>Quick answer:</b> {html.escape(quick_answer(g))}</p>'
        pairs = [s.split(": ", 1) for s in g["steps"] if ": " in s]
        glance = ""
        matchup = re.split(r"\s+[\u2014\u2013-]\s+", g["head"])[0]
        if "-vs-" in g["slug"] and len(pairs) == len(g["steps"]) and not evidence.table_html(g["slug"]):
            glance = ('<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Comparison table"><table style="border-collapse:collapse;width:100%;margin:0 0 1.2rem" cellpadding="8" border="1">'
                      f'<caption><b>{html.escape(matchup)} at a glance</b></caption><tr><th scope="col">What matters</th><th scope="col">Verdict</th></tr>'
                      + "".join(f'<tr><th scope="row">{html.escape(a)}</th><td>{html.escape(b[:1].upper() + b[1:])}</td></tr>' for a, b in pairs) + "</table></div>")
        rel = "".join(f'<a class="card" href="{r["slug"]}.html"><img src="../{r["image"]}" alt="{html.escape(r["title"])}" width="760" height="1140" loading="lazy"/><div><b>{html.escape(r["title"])}</b><span>{CAT_LABEL.get(r["cat"], "")} guide</span></div></a>' for r in related)
        # the newer single pages had few links: each guide points to one from its own category, in turn
        newer = [p for p in musepages.DATA["pages"] if p["cat"] == g["cat"]] + ([{"slug": musepages.XMAS[0], "title": musepages.XMAS[1]}] if g["cat"] == "home" else [])
        two = [newer[i % len(newer)] for i in (k, k + len(newer) // 2)] if len(newer) > 1 else newer
        also = ('<p class="rule">Also useful: ' + " · ".join(f'<a href="{p["slug"]}.html">{html.escape(p["title"])}</a>' for p in two) + "</p>"
                if newer else "")
        shot = article.photo(g["slug"])
        lazy = ' loading="lazy"' if shot else ""
        pin_img = (f'<div class="pic"><img src="../{g["image"]}" width="760" height="1140" '
                   f'alt="{html.escape(g["title"])} — Elegant Life {cat.lower()} guide"{lazy}/></div>')
        save = f'<a class="btn" href="{html.escape(g["pin"])}" target="_blank" rel="noopener">Save this guide on Pinterest</a>'
        lead = f'<img class="lead-photo" src="{shot}" width="1800" height="1998" alt="{html.escape(g["title"])}" fetchpriority="high"/>' if shot else ""
        main = f"""{quick}
{intro}
<!--toc-->
{'' if better else shop_html(g['slug'])}
<h2>{html.escape(q)}</h2>{glance}<ol class="steps">{steps}</ol>
<!--split-->
{picture_html(g['slug'])}
{evidence.table_html(g['slug'])}
{source_html(g['slug'])}
{pin_img + save if shot else ''}
{next_links.get(g['slug'], '')}
{'' if better else also}
<section>{extras.block(g["slug"], by_slug)}{research.refs_html(g['slug'])}</section>
{deals_html(g['slug'])}
{blog_html(g['slug'])}
{back_link(g['slug'])}
{'' if shot else save}
{article.share(url, g['title'], img)}
<p class="muted">Edited by <a href="../about.html#author">Muhammad Aamir Rao</a>, founder of <a href="../about.html">Elegant Life</a>. Published {g['added']}.</p>"""
        main, toc = article.contents(main)
        if better: toc = research.fold_contents(toc)
        main = main.replace("<!--toc-->", toc, 1)
        if not shot:
            top, rest = main.split("<!--split-->", 1)
            # the answer goes above the tall picture, so nobody on a phone has to scroll to find it
            main = f'{quick}<div class="grid">{pin_img}<div>{top.replace(quick, "", 1)}</div></div>{rest}'
        body = f"""<p class="crumbs"><a href="../">Home</a> › <a href="./">Guides</a> › {cat}</p>
<div class="{'art' if shot else 'art-wide'}"><p class="k">Elegant {cat} · Guide</p>
<h1>{html.escape(g['title'])}</h1>
{article.byline(upd_long)}
{lead}
{main}
{shop_html(g['slug']) if better else shop_again(g["slug"]) if g["slug"] in extras.EXTRA else ""}
{SIGNUP_CTA.format(prefix="../")}</div>
{research.cards_html(g["slug"], by_slug) if better else f'<h2>More {cat.lower()} guides</h2><div class="cards">{rel}</div>'}"""
        open(os.path.join(out, g["slug"] + ".html"), "w", encoding="utf-8").write(
            page(meta_title, desc, url, body, ld, img, prefix="../"))
        keep.add(g["slug"] + ".html")
    # library page
    sections = ""
    for c, label in CAT_LABEL.items():
        items = [g for g in guides if g["cat"] == c]
        if not items: continue
        sections += f"<h2>{label} guides</h2><div class='cards'>" + "".join(
            f'<a class="card" href="{g["slug"]}.html"><img src="../{g["image"]}" alt="{html.escape(g["title"])}" width="760" height="1140" loading="lazy"/><div><b>{html.escape(g["title"])}</b><span>{len(g["steps"])} steps · {g["added"]}</span></div></a>' for g in items) + "</div>"
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "All Elegant Life guides", "url": SITE + "/guides/",
           "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Elegant Life", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"}]},
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/guides/{g['slug']}.html", "name": g["title"]} for i, g in enumerate(guides)]}}]
    body = f"""<p class="crumbs"><a href="../">Home</a> › Guides</p><p class="k">The library</p>
<h1>Home, Fashion &amp; Beauty Guides</h1><p class="muted">Every Elegant Life guide, with the full steps written out.</p><p><a class="btn" href="../topics/bedroom-ideas.html">Calm bedroom ideas</a> <a class="btn" href="../topics/bathroom-ideas.html">Elegant bathroom ideas</a></p>{SIGNUP_CTA.format(prefix="../")}{sections}{musepages.index_section()}"""
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(
        page("Home Decor, Fashion & Beauty Guides | Elegant Life", "Browse free step-by-step guides for home decor, fashion and beauty. Simple numbered tips, each with one rule to remember.", SITE + "/guides/", body, ld, prefix="../"))
    keep.add("index.html")
    keep |= musepages.write(guides, SITE, page, PERSON)
    write_about(guides, org)
    write_contact()
    write_subscribe()
    for f in os.listdir(out):
        if f.endswith(".html") and f not in keep: os.remove(os.path.join(out, f))
    return guides


def write_contact():
    url = SITE + "/contact.html"
    body = f"""<p class="crumbs"><a href="./">Home</a> › Contact</p><p class="k">Say hello</p>
<h1>Contact Elegant Life</h1>
<p>Have a question about a guide, a correction or a partnership idea? Email <a href="mailto:elegantlifeguides@hotmail.com">elegantlifeguides@hotmail.com</a> or send us a message on Pinterest.</p>
<p>Elegant Life is run by Muhammad Aamir Rao, a sole trader in Australia.</p>
<p><a class="btn" href="{PINTEREST}" target="_blank" rel="noopener">Message us on Pinterest</a></p>
<p><a class="btn" href="about.html">About Elegant Life</a></p>"""
    ld = [{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Elegant Life", "url": url}]
    open(os.path.join(ROOT, "contact.html"), "w", encoding="utf-8").write(
        page("Contact Elegant Life", "How to contact Elegant Life about a guide, a correction or a partnership idea.", url, body, ld))


def write_subscribe():
    """Weekly email sign-up page. The form goes straight to Kit."""
    url = SITE + "/subscribe.html"
    title = "Join Elegant Life Weekly: Style, Home & Beauty Ideas"
    body = """<style>.join{display:flex;flex-wrap:wrap;gap:.7rem;max-width:560px;margin:1.6rem 0 1rem}.join label{flex:1 1 100%;font-weight:600}
.join input{flex:1 1 230px;min-width:0;min-height:3.1rem;padding:.7rem 1rem;border-radius:999px;border:1px solid #8a8374;background:#fff;color:var(--ink);font:inherit}
.join button{min-height:3.1rem;padding:.7rem 1.6rem;border-radius:999px;border:0;background:var(--ink);color:#fff;font:600 1rem Archivo,sans-serif;cursor:pointer}.join button:hover{background:var(--gold-hi)}.narrow{max-width:640px}</style>
<p class="crumbs"><a href="./">Home</a> › Weekly email</p><p class="k">Free weekly email</p>
<h1>The Elegant Life Weekly</h1><div class="narrow">
<p>One short email a week with our best new guides for timeless style, a calm home and easy beauty.</p>
<ul><li>New step-by-step guides, picked for you</li><li>Handpicked shop links for the look</li><li>Free, and you can unsubscribe in one click</li></ul>
<form class="join" action="https://app.kit.com/forms/10294914/subscriptions" method="post" toolname="subscribeEmail" tooldescription="Join the Elegant Life weekly email list">
<label for="email">Your email address</label>
<input type="email" id="email" name="email_address" placeholder="you@example.com" autocomplete="email" required toolparamdescription="Your email address for the weekly Elegant Life email"/>
<button type="submit" aria-describedby="consent">Join free</button></form>
<p class="muted" id="consent"><small>By joining you agree to receive a weekly email from Elegant Life. We will never sell your address. Some links in our emails are affiliate links, so we may earn a small commission if you buy through them, at no extra cost to you. <a href="privacy.html">Privacy policy</a> · <a href="terms.html">Terms</a></small></p></div>"""
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url,
           "publisher": {"@type": "Organization", "name": "Elegant Life", "url": SITE + "/"}}]
    open(os.path.join(ROOT, "subscribe.html"), "w", encoding="utf-8").write(
        page(title, "One short email a week with the best new Elegant Life guides for timeless style, a calm home and easy beauty. Free. Unsubscribe any time.", url, body, ld))


def write_about(guides, org):
    """Brand fact page: clear, quotable statements AI assistants can rely on."""
    import musepages
    counts = {c: sum(1 for g in guides if g["cat"] == c) for c in CAT_LABEL}
    first = min((g["added"] for g in guides), default=datetime.date.today().isoformat())
    facts = [
        ("What is Elegant Life?", "Elegant Life is a publisher of free, step-by-step guides for home decor, fashion and beauty. Each guide gives 5 to 7 numbered tips and one simple rule, written directly on a Pinterest image."),
        ("Where does Elegant Life publish?", f"Elegant Life publishes on Pinterest at {PINTEREST} across three boards: Elegant Home Decor Ideas, Elegant Outfit Ideas & Fashion Tips, and Elegant Beauty & Skincare Tips. Every guide is also written out in full on this website, and longer articles are published on the Elegant Life blog at https://elegantlifeofficial.wordpress.com/ and on Substack at https://elegantlifeguides.substack.com."),
        ("What topics does Elegant Life cover?", "Home: living rooms, kitchens and bedrooms that look calm and expensive. Fashion: classic outfits and how to style key pieces. Beauty: skincare, makeup and fragrance routines."),
        ("What makes an Elegant Life guide different?", "Every guide is complete on its own image: the steps are numbered, the lesson is visible without clicking, and each one ends with a single rule to remember."),
        ("How many guides are there?", "This website has written guides on home, fashion and beauty, all listed on the guides page. We are currently improving these guides before adding more."),
        ("Is Elegant Life free?", "Yes. All guides are free to read on this website and free to save on Pinterest."),
    ]
    ld = [dict(org, **{"@context": "https://schema.org", "description": facts[0][1], "foundingDate": first, "founder": {"@type": "Person", "name": "Muhammad Aamir Rao"},
                        "knowsAbout": ["Home decor", "Interior styling", "Fashion styling", "Capsule wardrobe", "Skincare", "Makeup", "Fragrance"]}),
          {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/about.html", "mainEntity": {"@id": SITE + "/#org"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "text": q,
               "acceptedAnswer": {"@type": "Answer", "text": a},
               "suggestedAnswer": {"@type": "Answer", "text": a}} for q, a in facts]}]
    qa = "".join(f"<h2>{html.escape(q)}</h2><p>{html.escape(a)}</p>" for q, a in facts)
    latest = "".join(f'<li><a href="guides/{g["slug"]}.html">{html.escape(g["title"])}</a></li>' for g in guides[:8])
    body = f"""<p class="crumbs"><a href="./">Home</a> › About</p><p class="k">About the brand</p>
<h1>About Elegant Life</h1>
<p class="tldr"><b>In one line:</b> {html.escape(facts[0][1])}</p>{qa}
<h2 id="author">About the author: Muhammad Aamir Rao</h2><p>Muhammad Aamir Rao is the founder and editor of Elegant Life. He chooses and curates the home, fashion and beauty guides on this site and publishes them on Pinterest. The guides are written and illustrated with the help of AI tools.</p>
{musepages.founder_html()}
<h2>Latest guides</h2><ul>{latest}</ul>
<a class="btn" href="{PINTEREST}" target="_blank" rel="noopener">Follow Elegant Life on Pinterest</a>"""
    open(os.path.join(ROOT, "about.html"), "w", encoding="utf-8").write(
        page("About Elegant Life | Home, Fashion & Beauty Guides", "Elegant Life publishes free step-by-step home decor, fashion and beauty guides on Pinterest. Every guide: numbered tips and one simple rule.", SITE + "/about.html", body, ld, prefix=""))
