"""Cinematic motion preview (motion.html, noindex).

Same real photos and guides as the home page, plus a motion layer: 3D gold particles that change shape
per section, letter-by-letter headlines, a camera that moves with scroll, a pinned sideways guide reel,
a pin that builds itself, and tilt/magnetic micro-interactions. Rebuilt on every pipeline run.
"""
import os, json, html
from htmlutil import heading_ids
from bodycheck import BLOCK as BODYCHECK

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = {"home": "Home", "fashion": "Fashion", "beauty": "Beauty"}
BOARDS = {"home": "elegant-home-decor-ideas", "fashion": "elegant-outfit-ideas-fashion-tips", "beauty": "elegant-beauty-skincare-tips"}
E = html.escape


def _hero(g):
    hd = f"assets/hero/{g['slug']}.webp"
    return hd if os.path.exists(os.path.join(ROOT, hd)) else g["image"]


def _srcset(src):
    """Phones get an 900px-wide copy of each hero picture (made here if missing)."""
    if not src.startswith("assets/hero/"):
        return ""
    small = src.replace("assets/hero/", "assets/hero/m-")
    if not os.path.exists(os.path.join(ROOT, small)):
        from PIL import Image
        im = Image.open(os.path.join(ROOT, src))
        im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS).save(os.path.join(ROOT, small), "WEBP", quality=72, method=6)
    return f'srcset="{small} 900w, {src} 1800w" sizes="100vw" '


def _thumb(src, sizes):
    """Phones get a 480px-wide copy of each card picture (made here if missing)."""
    if not src.startswith("assets/"):
        return ""
    small = "assets/thumb/" + os.path.splitext(os.path.basename(src))[0] + ".webp"
    full = os.path.join(ROOT, small)
    from PIL import Image
    im = Image.open(os.path.join(ROOT, src))
    if im.width <= 480:
        return ""
    if not os.path.exists(full):
        os.makedirs(os.path.dirname(full), exist_ok=True)
        im.convert("RGB").resize((480, round(im.height * 480 / im.width)), Image.LANCZOS).save(full, "WEBP", quality=72, method=6)
    return f'srcset="{small} 480w, {src} {im.width}w" sizes="{sizes}" '


def _rule(g):
    r = (g.get("rule") or "").strip()
    return (r[:1].upper() + r[1:] + ".") if r else ""


# Joined Awin shops shown on the front page: (name, advertiser id, line under the name, guide used for the picture)
ALL_SHOPS = [
    ("Sleep Zone", 79814, "Bedding", "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom"),
    ("SimpleProject", 99013, "Bathroom", "7-ways-to-make-your-bathroom-look-expensive"),
    ("King Koil", 115216, "Air beds for guests", "7-guest-bedroom-ideas-that-feel-like-a-hotel"),
    ("CozySpiritStudio", 130331, "Home", "dark-walls-cream-linen-warm-brass-light-one-elegant-home-in-three"),
    ("Ecosusi", 23275, "Bags", "7-ways-to-style-a-tote-bag-for-work"),
    ("Soul Perla", 130976, "Skincare", "7-ways-to-use-a-vitamin-c-serum"),
    ("Simpletics", 117109, "Men's hair styling", "7-hair-products-for-every-hair-type"),
    ("Simbye", 107814, "Travel eSIM", "7-packing-tips-for-a-beach-holiday"),
    ("Lunzo Slovakia", 54353, "Online shop (Slovak)", "7-smart-swaps-to-look-expensive-on-a-budget"),
    ("Lunzo Romania", 40456, "Online shop (Romanian)", "7-shoe-pairs-every-woman-needs"),
]
REL = 'target="_blank" rel="sponsored nofollow noopener"'


def _all_shops(by):
    """One picture card per joined shop; picture and name both open the shop."""
    cards = []
    for name, mid, line, slug in ALL_SHOPS:
        if slug not in by:
            continue
        url = E(f"https://www.awin1.com/cread.php?awinmid={mid}&awinaffid=3177781")
        cards.append(f'<a class="as" href="{url}" {REL}><img src="{by[slug]["image"]}" {_thumb(by[slug]["image"], "(max-width:760px) 45vw, 230px")}width="760" height="1140" alt="Shop at" loading="lazy" decoding="async">'
                     f'<b>{E(name)} →</b><small>{E(line)}</small></a>')
    return f'<div class="ag">{"".join(cards)}</div>' if cards else ""


def _shop(guides):
    """Front-page shop grid: two guides per retailer, linking straight to the shop."""
    from guides import SHOP
    by = {g["slug"]: g for g in guides}
    order = ["7-ways-to-make-your-bathroom-look-expensive", "7-ways-to-style-a-cream-sofa"] + [g["slug"] for g in guides]
    count, seen, cards = {}, set(), []
    for slug in order:
        if slug in seen or slug not in by or not SHOP.get(slug):
            continue
        text, url = SHOP[slug][0]
        shop = text.split(" at ")[-1] if " at " in text else text
        if count.get(shop, 0) >= 2:
            continue
        count[shop] = count.get(shop, 0) + 1
        seen.add(slug)
        g = by[slug]
        cards.append(f'<div class="sc"><a href="{E(url)}" aria-label="Shop the look: {E(g["title"])}" {REL}><img src="{g["image"]}" {_thumb(g["image"], "(max-width:760px) 45vw, 290px")}width="760" height="1140" alt="{E(g["title"])}" loading="lazy" decoding="async"></a>'
                     f'<a class="sb" href="{E(url)}" {REL}>{E("Shop at " + shop if " at " in text else text)} →</a></div>')
        if len(cards) == 8:
            break
    if not cards:
        return ""
    return ('<section id="shop" data-shape="1"><div class="eb">Shop the look</div><h2 class="disp">Shop <span class="scr gold">the look</span></h2>'
            '<p class="sd">Affiliate note: Elegant Life may earn a small commission if you buy through these links, at no extra cost to you.</p>'
            f'{_all_shops(by)}<div class="sg">{"".join(cards)}</div></section>')


WEBMCP_SCRIPT = r"""
<script>
/* WebMCP tools for AI agents. Guarded: does nothing where the API is absent, and any
   error is swallowed so normal browsers never see a failure. No polyfill, no external
   scripts, no visible change. */
(function () {
  try {
    if (typeof navigator === "undefined" || !navigator.modelContext || typeof navigator.modelContext.registerTool !== "function") return;
    function searchAnswers(q) {
      q = (q || "").toLowerCase();
      var ds = document.querySelectorAll("#answers details");
      for (var i = 0; i < ds.length; i++) {
        if (q && ds[i].textContent.toLowerCase().indexOf(q) !== -1) {
          ds[i].open = true; ds[i].scrollIntoView();
          return ds[i].textContent.replace(/\s+/g, " ").trim().slice(0, 500);
        }
      }
      return "No matching answer on this page. See the full list at https://elegantlifeguides.com/guides/.";
    }
    navigator.modelContext.registerTool({name: "searchFAQ", description: "Search the quick answers to common questions about Elegant Life guides", parameters: {type: "object", properties: {query: {type: "string", description: "Words to look for in the answers"}}, required: ["query"]}, execute: function (a) { return searchAnswers(a && a.query); }});
    navigator.modelContext.registerTool({name: "submitQuestion", description: "Send a question to Elegant Life (opens the contact page)", parameters: {type: "object", properties: {question: {type: "string", description: "The question to ask"}}, required: ["question"]}, execute: function () { location.href = "contact.html"; return "Opening the Elegant Life contact page."; }});
    navigator.modelContext.registerTool({name: "subscribeEmail", description: "Join the Elegant Life weekly email list", parameters: {type: "object", properties: {email: {type: "string", description: "Email address for the weekly email"}}, required: ["email"]}, execute: function () { location.href = "subscribe.html"; return "Opening the Elegant Life weekly email signup."; }});
  } catch (e) { /* WebMCP is experimental; never let it break the page. */ }
})();
</script>
"""


def _answers(guides, qa):
    import home_qa
    answers = ""
    if qa:
        import datetime
        question, answer_text = qa[0], qa[1]
        snippet_answer = qa[2] if len(qa) > 2 else answer_text
        items = "".join(f'<details><summary><h3>{E(question(g["head"]))}</h3></summary><p>{E(snippet_answer(g))} <a href="guides/{g["slug"]}.html">Read the full guide →</a></p></details>' for g in guides[:10])
        today = datetime.date.today()
        answers = (f'<section class="answers" id="answers" toolname="searchFAQ" tooldescription="Search the quick answers to common questions about Elegant Life guides"><div class="eb">Quick answers</div><h2 class="disp"><span class="r">Quick</span> <span class="scr gold">answers.</span></h2>'
                   f'<div class="qa">{items}</div>'
                   + home_qa.block() +
                   '<h3 id="key-takeaways">Key takeaways</h3><ul style="padding-left:1.2rem"><li>Each guide gives short steps you can follow.</li><li>Each guide ends with one rule to remember.</li><li>Shop links are affiliate links, at no extra cost to you.</li></ul>'
                   '<p style="margin-top:1rem">By <a href="about.html#author" rel="author" style="text-decoration:underline;text-underline-offset:3px">Muhammad Aamir Rao</a>, founder and editor of Elegant Life.</p>'
                   '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Muhammad Aamir Rao","jobTitle":"Founder and editor, Elegant Life","url":"https://elegantlifeguides.com/about.html#author"}</script>'
                   f'<p class="upd">Updated <time datetime="{today.isoformat()}">{today.strftime("%-d %B %Y")}</time></p></section>')
    return answers


def build_motion(guides, pinterest, stats, out_name="motion.html", indexable=False, extra_head="", qa=None):
    from v2 import HERO_PICKS
    import home_qa
    by = {g["slug"]: g for g in guides}
    heroes = ([by[s] for s in HERO_PICKS if s in by] or guides[:6])[:6]
    latest = guides[:8]
    feat = next((g for g in guides if g.get("steps") and _rule(g) and g["cat"] == "fashion"), None) or next(g for g in guides if g.get("steps"))

    slides = ""
    for i, g in enumerate(heroes):
        attrs = f'src="{_hero(g)}" {_srcset(_hero(g))}'
        if i:  # later slides: the script fills these in just before they are shown
            attrs = attrs.replace('src="', 'data-src="').replace('srcset="', 'data-srcset="')
        slides += (f'<figure class="sl{" on" if i == 0 else ""}"><img {attrs}alt="{E(g["title"])}" '
                   f'width="1800" height="1998" {"fetchpriority=high " if i == 0 else "loading=lazy "}decoding="async"></figure>')
    caps = json.dumps([{"t": g["title"], "u": f"guides/{g['slug']}.html", "c": CAT.get(g["cat"], "")} for g in heroes])
    reel = "".join(f'''<a class="rc tilt" href="guides/{g["slug"]}.html"><div class="ri"><img src="{g["image"]}" {_thumb(g["image"], "(max-width:760px) 70vw, 360px")}width="760" height="1140" alt="{E(g["title"])}" loading="lazy" decoding="async"></div>
<div class="rm"><small>{CAT.get(g["cat"], "")} · {len(g.get("steps", []))} steps</small><b>{E(g["title"])}</b></div><i class="glare"></i></a>''' for g in latest)
    steps = "".join(f"<li><b>{i + 1}</b>{E(s)}</li>" for i, s in enumerate(feat["steps"][:7]))
    boards = ""
    for c, label in CAT.items():
        g = next((x for x in guides if x["cat"] == c), None)
        if not g:
            continue
        boards += f'''<a class="bd tilt" href="{pinterest}{BOARDS[c]}/"><img src="{g["image"]}" {_thumb(g["image"], "(max-width:760px) 90vw, 360px")}width="760" height="1140" alt="{label} board" loading="lazy" decoding="async">
<div><small>Pinterest board</small><b>{label}</b><span>{stats.get(c, "")} pins →</span></div><i class="glare"></i></a>'''
    words = ["Timeless style", "A beautiful home", "Simple beauty", "One rule to remember", "New guides daily"]
    marq = "".join(f"<span>{w}</span><em>✦</em>" for w in words) * 2

    answers = _answers(guides, qa)
    if indexable:
        head = (f'<meta name="robots" content="index, follow, max-image-preview:large">\n<link rel="canonical" href="https://elegantlifeguides.com/">\n'
                f'<title>Elegant Life: Timeless Style, Home and Beauty Guides</title>\n'
                f'<meta name="description" content="Free step-by-step guides for timeless fashion, an elegant home and simple beauty. Each guide has one rule to remember.">\n'
                '<meta name="theme-color" content="#0b0709"><meta property="og:type" content="website"><meta property="og:title" content="Elegant Life">'
                '<meta property="og:description" content="Timeless style, a beautiful home and simple beauty — step by step.">'
                '<meta property="og:image" content="https://elegantlifeguides.com/assets/og.jpg"><meta property="og:url" content="https://elegantlifeguides.com/">'
                '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Elegant Life">'
                '<meta name="twitter:description" content="Timeless style, a beautiful home and simple beauty — step by step.">'
                '<meta name="twitter:image" content="https://elegantlifeguides.com/assets/og.jpg">'
                '<link rel="sitemap" type="application/xml" href="/sitemap.xml">\n' + extra_head)
        foot = '<a href="/about.html">About</a> · <a href="contact.html">Contact</a> · <a href="guides/">All guides</a> · <a href="topics/bedroom-ideas.html">Bedroom ideas</a> · <a href="topics/bathroom-ideas.html">Bathroom ideas</a> · <a href="topics/living-room-ideas.html">Living room ideas</a> · <a href="topics/skincare-routine.html">Skincare routine</a> · <a href="calculators/">Home calculators</a> · <a href="wellness/calorie-calculator.html">Calorie calculator</a> · <a href="subscribe.html">Join the weekly list</a>'
    else:
        head = '<meta name="robots" content="noindex, nofollow">\n<meta name="description" content="See one room in daylight, warm bulbs, candlelight or neon. Repaint the walls, add decor and save your look in the free Elegant Life Room Studio.">\n<title>Room Studio | Elegant Life</title>'
        foot = '<a href="/">Home</a> · <a href="guides/">All guides</a> · <a href="calculators/">Calculators</a> · <a href="contact.html">Contact</a>'
    page = TEMPLATE.replace("__HEAD__", head, 1).replace("__ANSWERS__", answers, 1).replace("__FOOT__", foot, 1)
    for k, v in {"__SLIDES__": slides, "__CAPS__": caps, "__REEL__": reel, "__STEPS__": steps,
                 "__FEAT_T__": E(feat["title"]), "__FEAT_IMG__": feat["image"], "__FEAT_RULE__": E(_rule(feat)),
                 "__FEAT_URL__": f"guides/{feat['slug']}.html", "__FEAT_CAT__": CAT.get(feat["cat"], ""),
                 "__BODY__": BODYCHECK, "__SHOP__": _shop(guides), "__BOARDS__": boards, "__MARQ__": marq, "__TOTAL__": str(stats.get("total", 0)),
                 "__GUIDES__": str(len(guides)), "__PIN__": pinterest}.items():
        page = page.replace(k, v)
    page = heading_ids(page)
    # sections above are drawn lazily, so a #studio link lands short: go there again as they settle
    page = page.replace("</body>", "<script>addEventListener('load',function(){var t=location.hash&&document.getElementById(location.hash.slice(1));"
                        "if(t)[0,400,1200].forEach(function(d){setTimeout(function(){t.scrollIntoView()},d)})})</script></body>", 1)
    if indexable:
        page = page.replace("</body>", WEBMCP_SCRIPT + "</body>", 1)
    open(os.path.join(ROOT, out_name), "w", encoding="utf-8").write(page)
    return page


TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
__HEAD__
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/cormorant-italic.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{font-family:'Anton';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/anton.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Cormorant Garamond';font-style:italic;font-weight:500;font-display:swap;src:url(/assets/fonts/cormorant-italic.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Inter';font-style:normal;font-weight:300 600;font-display:swap;src:url(/assets/fonts/inter.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}</style>
<script>document.documentElement.className='js';(function(d,h){function s(){h.classList.add('fonts')}setTimeout(s,1500);if(d.fonts)Promise.all(['1em Anton','italic 500 1em "Cormorant Garamond"','300 1em Inter'].map(function(f){return d.fonts.load(f)})).then(s,s);else s()})(document,document.documentElement)</script>
<style>
:root{--bg:#0b0709;--ink:#fbf1ec;--mute:#bfaea8;--gold:#e7b8a0;--gold2:#fbe2d6;--line:rgba(231,184,160,.26);--card:rgba(28,18,22,.6);--pc:#f6cdb9}
[data-theme=gold]{--bg:#08070c;--ink:#f6eedd;--mute:#b4aa97;--gold:#d4af6a;--gold2:#f3dca6;--line:rgba(212,175,106,.24);--card:rgba(20,17,28,.6);--pc:#ffe2a8}
[data-theme=amethyst]{--bg:#09060f;--ink:#f3efff;--mute:#b0a8c4;--gold:#b9a0ff;--gold2:#e6dcff;--line:rgba(185,160,255,.26);--card:rgba(22,16,36,.6);--pc:#cdbaff}
[data-theme=emerald]{--bg:#040b09;--ink:#eefaf5;--mute:#a3bab1;--gold:#6fd6b0;--gold2:#d3f7e8;--line:rgba(111,214,176,.24);--card:rgba(10,26,21,.6);--pc:#9ff0d0}
[data-theme=platinum]{--bg:#07080b;--ink:#f4f6fa;--mute:#a9aeb8;--gold:#c9d0dc;--gold2:#ffffff;--line:rgba(201,208,220,.24);--card:rgba(18,20,26,.6);--pc:#e8eef8}
body,.marq,nav.solid{transition:background-color .8s,color .8s}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--ink);font:300 16px/1.6 Inter,system-ui,sans-serif;overflow-x:hidden}
a{color:inherit;text-decoration:none}
.disp{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.01em;line-height:.9}
.scr{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;text-transform:none}
.gold{background:linear-gradient(100deg,var(--gold),var(--gold2) 30%,var(--gold) 50%,var(--gold2) 70%,var(--gold));background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shim 6s linear infinite}
@keyframes shim{to{background-position:-250% 0}}
.split.gold{background:none;color:var(--gold)}
.split.gold .ch{padding-bottom:.22em;margin-bottom:-.22em;background:linear-gradient(100deg,var(--gold),var(--gold2) 30%,var(--gold) 50%,var(--gold2) 70%,var(--gold));background-size:250% 100%;animation:shim 6s linear infinite;-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.04em}
.eb{font-size:.75rem;letter-spacing:.4em;text-transform:uppercase;color:var(--gold)}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
#stage{position:fixed;inset:0;z-index:1;pointer-events:none;opacity:0;transition:opacity 1.5s}
#stage.on{opacity:1}
#prog{position:fixed;left:0;top:0;height:2px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,var(--gold),var(--gold2));z-index:60}
#cur{position:fixed;top:0;left:0;width:36px;height:36px;border:1px solid var(--gold);border-radius:50%;pointer-events:none;z-index:99;transition:width .3s,height .3s,background .3s;display:none}
#cur.big{width:80px;height:80px;background:rgba(212,175,106,.12)}
@media (hover:hover) and (pointer:fine){#cur{display:block}}
main,footer{position:relative;z-index:2}
main>section~section,body>section~section{content-visibility:auto;contain-intrinsic-size:auto 900px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<canvas id="stage" aria-hidden="true"></canvas><div id="prog"></div><div id="cur"></div>

<style>
nav{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;justify-content:space-between;align-items:center;padding:18px 5vw;transition:background .4s,backdrop-filter .4s}
nav.solid{background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:blur(12px)}
nav .links a:not(.pill){position:relative;padding:12px 0}nav .links a:not(.pill)::after{content:"";position:absolute;left:0;bottom:6px;height:1px;width:100%;background:var(--gold);transform:scaleX(0);transform-origin:right;transition:transform .45s cubic-bezier(.7,0,.2,1)}nav .links a:not(.pill):hover::after{transform:scaleX(1);transform-origin:left}
nav .br{font-family:Anton;letter-spacing:.2em;font-size:1.05rem}
nav .links{display:flex;gap:28px;font-size:.78rem;letter-spacing:.2em;text-transform:uppercase}
nav .pill{border:1px solid var(--gold);border-radius:40px;padding:11px 20px;min-height:44px;display:inline-flex;align-items:center}
nav .shopnav{background:transparent}@media (max-width:760px){nav .links{gap:8px}nav .pill{padding:11px 12px;letter-spacing:.1em}nav .br{font-size:.9rem;letter-spacing:.1em;white-space:nowrap}}
nav .links a{display:inline-flex;align-items:center;min-height:44px;white-space:nowrap}
@media (max-width:900px){nav{flex-direction:column;align-items:flex-start;padding:10px 5vw}nav .links{flex-wrap:wrap;column-gap:14px;row-gap:0;font-size:.7rem;letter-spacing:.08em}}
.hero{height:auto!important;min-height:100svh!important;padding-top:110px!important}
@media (max-width:900px){.hero{padding-top:140px!important}}
</style>
<a class="skip" href="#main">Skip to content</a>
<style>.skip{position:absolute;left:-999px;top:0;z-index:200;background:var(--gold);color:var(--bg);padding:12px 18px}.skip:focus{left:8px;top:8px}.hero h1 .kw{display:block;font:600 .75rem/1.6 Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);margin-bottom:14px}</style>
<nav id="nav"><a class="br" href="/">ELEGANT LIFE</a><div class="links"><a href="topics/home-decor-ideas.html">Home decor</a><a href="topics/fashion-style.html">Fashion</a><a href="topics/skincare-routine.html">Beauty</a><a href="calculators/">Calculators</a><a href="motion.html#studio">Studio</a><a href="#shop">Shop</a><a href="search.html">Search</a></div></nav>

<main id="main">
<style>
.hero{position:relative;height:100svh;min-height:600px;overflow:hidden;display:flex;align-items:flex-end;padding:0 5vw 13vh;perspective:900px}
.sl{position:absolute;inset:0;opacity:0;transition:opacity 1.6s ease}
.sl.on{opacity:1}
.sl img{width:100%;height:100%;object-fit:cover;object-position:center 30%;transform:scale(1.04)}
.sl.on img{animation:kb 9s ease-out forwards}
@keyframes kb{to{transform:scale(1.16) translate(-1.5%,-1%)}}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,7,12,.55),rgba(8,7,12,.1) 35%,rgba(8,7,12,.9));z-index:1}
.hin{position:relative;z-index:3;max-width:1100px}
.hero h1{font-size:clamp(4.2rem,14vw,13rem)}
@media (min-width:761px){.hero h1{font-size:clamp(4.2rem,min(14vw,19svh),13rem)}}
@media (min-width:761px){.hero h1 .r{white-space:nowrap}}
@media (min-width:761px){.js .hin{visibility:hidden}.js.fonts .hin{visibility:visible}}
.hero h1 .r{display:block;overflow:hidden;padding-bottom:.2em;margin-bottom:-.18em}
.hero h1 .scr{font-size:.62em;display:inline-block;transform:rotate(-6deg);margin-left:.2em}
.ch{display:inline-block;transform-origin:50% 100%}
@media (min-width:761px){.js .hero .ch,.js .fade0{opacity:0}.js.ready .hero .ch,.js.ready .fade0{opacity:1}}
.hero p{max-width:460px;color:#ddd3c0;margin:22px 0 30px}
.btns{display:flex;gap:14px;flex-wrap:wrap}
.mag{position:relative;overflow:hidden;display:inline-flex;align-items:center;min-height:48px;padding:0 28px;border-radius:50px;border:1px solid var(--gold);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;z-index:0}
.mag::before{content:"";position:absolute;inset:0;background:var(--gold);transform:translateY(101%);transition:transform .5s cubic-bezier(.7,0,.2,1);z-index:-1}
.mag:hover{color:var(--bg)}.mag:hover::before{transform:none}
.mag::after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-20deg);animation:shine 4.5s ease-in-out infinite;pointer-events:none}
@keyframes shine{0%,70%{left:-60%}100%{left:130%}}
.rip{position:absolute;border-radius:50%;background:rgba(255,255,255,.45);transform:scale(0);animation:rip .7s ease-out forwards;pointer-events:none}@keyframes rip{to{transform:scale(4);opacity:0}}
.spark{position:fixed;width:6px;height:6px;border-radius:50%;background:var(--gold2);box-shadow:0 0 10px var(--gold);pointer-events:none;z-index:98;animation:spk .9s ease-out forwards}@keyframes spk{to{transform:translate(var(--dx),var(--dy)) scale(0);opacity:0}}
.cue{position:absolute;left:50%;bottom:9vh;z-index:3;width:24px;height:38px;border:1px solid var(--gold);border-radius:14px;transform:translateX(-50%)}.cue::after{content:"";position:absolute;left:50%;top:7px;width:3px;height:7px;margin-left:-1.5px;border-radius:2px;background:var(--gold);animation:wheel 1.8s ease-in-out infinite}@keyframes wheel{60%{transform:translateY(12px);opacity:0}100%{opacity:0}}
@media (max-width:760px){.cue{display:none}}
.mag.solid{background:var(--gold);color:var(--bg)}
.now{position:absolute;right:5vw;bottom:13vh;z-index:3;width:250px;padding:16px 18px;border:1px solid var(--line);border-radius:16px;background:rgba(8,7,12,.55);backdrop-filter:blur(10px)}
.now small{font-size:.7rem;letter-spacing:.3em;color:var(--gold);text-transform:uppercase}
.now b{display:block;font-weight:400;margin-top:4px;line-height:1.35}
.bars{position:absolute;left:5vw;right:5vw;bottom:5vh;z-index:3;display:flex;gap:8px}
.bar{flex:1;height:44px;background:none;border:0;cursor:pointer;display:flex;align-items:center}
.bar i{display:block;width:100%;height:2px;background:rgba(255,255,255,.25);position:relative;overflow:hidden}
.bar i::after{content:"";position:absolute;inset:0;background:var(--gold);transform:scaleX(0);transform-origin:0 50%}
.bar.on i::after{animation:fill 6s linear forwards}.bar.done i::after{transform:none}
@keyframes fill{to{transform:none}}
@media (max-width:760px){.now{display:none}}
</style>
<section class="hero" data-shape="0">
  __SLIDES__<div class="shade"></div>
  <div class="hin">
    <h1 class="disp"><span class="kw fade0">Home, fashion and beauty guides</span> <span class="r split">Live</span> <span class="r"><span class="split gold">Elegantly</span> <span class="scr gold split">daily</span></span></h1>
    <p>Quiet luxury guides for your home, wardrobe and skin. Saved from Pinterest, explained step by step.</p>
    <p class="fade0">Elegant Life is a Sydney home, fashion and beauty guides publication founded by Muhammad Aamir Rao. Start with a room, an outfit or a routine, follow the short guide, then use the calculators when you need the number behind the idea.</p>
    <p class="fade0"><a href="topics/home-decor-ideas.html">Home guides</a> · <a href="topics/fashion-style.html">Fashion guides</a> · <a href="topics/skincare-routine.html">Beauty guides</a></p>
    <div class="btns fade0"><a class="mag solid" href="calculators/">Calculators</a><a class="mag" href="#shop">Shop the look</a><a class="mag" href="#reel">Explore guides</a><a class="mag" href="__PIN__">Follow on Pinterest</a></div>
  </div>
  <a class="now" id="now" href="#"><small>Now showing</small><b id="nowt"></b></a>
  <div class="cue" aria-hidden="true"></div><div class="bars" id="bars"></div>
</section>

<style>
#shop{padding:4vh 5vw 6vh;scroll-margin-top:70px;text-align:center}
#shop h2{font-size:clamp(2.2rem,7vw,5.5rem);margin:4px 0}
#shop .sd{color:var(--mute);font-size:.85rem;max-width:52ch;margin:0 auto 16px}
.ag{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;max-width:1200px;margin:0 auto 40px}.as{display:flex;flex-direction:column}.as img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:16px;border:1px solid var(--line)}.as b{color:var(--gold);font-weight:600;font-size:.9rem;margin-top:8px}.as small{color:var(--mute);font-size:.75rem}@media (max-width:860px){.ag{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.sg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;max-width:1200px;margin:0 auto}
.sc{display:flex;flex-direction:column;gap:4px}
.sc img{display:block;width:100%;height:auto;aspect-ratio:2/3;object-fit:cover;object-position:top;border-radius:16px;border:1px solid var(--line)}
.sb{align-self:center;display:inline-flex;align-items:center;min-height:44px;color:var(--gold);font-size:.85rem;letter-spacing:.04em;text-decoration:underline;text-underline-offset:5px}
@media (max-width:860px){.sg{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin:0 -5vw;padding:0 5vw 8px}.sc{flex:0 0 82%;scroll-snap-align:center}}
</style>
__BODY__
__SHOP__

<style>
.marq{background:var(--gold);color:var(--bg);overflow:hidden;padding:18px 0}
.marq div{display:flex;gap:40px;white-space:nowrap;font-family:Anton;text-transform:uppercase;font-size:clamp(1.6rem,3.5vw,2.8rem);will-change:transform}
.marq em{font-style:normal}
</style>
<div class="marq"><div id="mq">__MARQ__</div></div>

<style>
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:4vw;padding:18vh 5vw}
.st{border-left:1px solid var(--line);padding-left:24px}
.st b{display:block;font-family:Anton;font-weight:400;font-size:clamp(3.4rem,8vw,7.5rem);line-height:1}
.st small{font-size:.75rem;letter-spacing:.3em;text-transform:uppercase;color:var(--mute)}
@media (max-width:700px){.stats{grid-template-columns:1fr;gap:44px}}
</style>
<section class="stats" data-shape="1">
  <div class="st"><b class="gold"><span class="count" data-to="__TOTAL__">__TOTAL__</span></b><small>Pins saved</small></div>
  <div class="st"><b class="gold"><span class="count" data-to="__GUIDES__">__GUIDES__</span></b><small>Step by step guides</small></div>
  <div class="st"><b class="gold"><span class="count" data-to="3">3</span></b><small>Curated boards</small></div>
</section>
<section class="signupband" style="text-align:center;padding:48px 6vw;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="eb">Free weekly email</div>
  <h2 class="disp" style="margin:12px 0 8px;font-size:clamp(1.6rem,4vw,2.4rem)">One calm idea a week.</h2>
  <p style="color:var(--mute);max-width:46ch;margin:0 auto 20px">Our best new guides for style, home and beauty in one short email. Free, unsubscribe any time.</p>
  <a class="pill" href="subscribe.html" style="border:1px solid var(--gold);border-radius:40px;padding:14px 28px;display:inline-flex;min-height:44px;align-items:center;color:var(--gold);letter-spacing:.2em;text-transform:uppercase;font-size:.8rem">Join the weekly list</a>
</section>

<style>
#reel{position:relative;overflow:hidden}
.rhead{padding:0 5vw 5vh}
.rhead h2{font-size:clamp(3rem,8vw,7rem)}
.rtrack{display:flex;gap:28px;padding:0 5vw 10vh;will-change:transform;perspective:1200px}
.rc{flex:0 0 min(72vw,340px);border-radius:22px;overflow:hidden;border:1px solid var(--line);background:var(--card);position:relative;transition:transform .4s cubic-bezier(.2,.8,.2,1),border-color .3s,box-shadow .4s}
.rc:hover,.bd:hover{box-shadow:0 24px 60px rgba(0,0,0,.55)}
.rc:hover{border-color:var(--gold)}
.ri{aspect-ratio:2/3;overflow:hidden}
.ri img{width:100%;height:100%;object-fit:cover;object-position:top;transition:transform 1s}
.rc:hover .ri img{transform:scale(1.06)}
.rm{padding:18px 20px 22px}
.rm small{font-size:.72rem;letter-spacing:.3em;text-transform:uppercase;color:var(--gold)}
.rm b{display:block;font-weight:400;margin-top:6px;line-height:1.35}
.glare{position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle at var(--gx,50%) var(--gy,50%),rgba(243,220,166,.28),transparent 50%);opacity:0;transition:opacity .3s}
.tilt:hover .glare{opacity:1}
.nojs-scroll{overflow-x:auto}
</style>
<section id="reel" data-shape="2">
  <div class="rhead"><div class="eb">Latest from the boards</div><h2 class="disp words">Fresh <span class="scr gold">guides</span></h2></div>
  <div class="rtrack" id="track">__REEL__</div>
</section>

<style>
#studio{position:relative;padding:14vh 5vw 12vh}
.rs-head{max-width:760px;margin-bottom:5vh}
.rs-head h2{font-size:clamp(3rem,8vw,7rem);margin:10px 0 18px}
.rs-head p{color:var(--mute);max-width:520px}
.rs-grid{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:36px;align-items:start}
@media (max-width:960px){.rs-grid{grid-template-columns:minmax(0,1fr);gap:16px}}
.rs-rooms{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:2px 2px 12px}
.rs-rooms::-webkit-scrollbar,.rs-scenes::-webkit-scrollbar{display:none}
.rs-room{flex:0 0 auto;display:flex;align-items:center;gap:9px;min-height:48px;padding:4px 16px 4px 4px;border-radius:40px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:400 .85rem Inter,sans-serif;cursor:pointer}
.rs-room img{width:40px;height:40px;border-radius:50%;object-fit:cover}
.rs-room[aria-pressed=true]{background:var(--gold);border-color:var(--gold);color:var(--bg);font-weight:600}
.rs-stage{position:relative;margin:0 auto;width:min(100%,calc(78svh * .9009));aspect-ratio:900/999;border-radius:22px;overflow:hidden;background:#141018;touch-action:manipulation;user-select:none;-webkit-user-select:none;box-shadow:0 40px 110px rgba(0,0,0,.6);border:1px solid var(--line)}
@media (max-width:960px){.rs-stage{width:100%}}
.rs-stage.decor{touch-action:none}
#rs-gl{position:absolute;inset:0;width:100%;height:100%;display:block}
.rs-stage.painting{cursor:crosshair}
.rs-spin{position:absolute;inset:0;display:none;place-items:center;font-size:.8rem;letter-spacing:.3em;text-transform:uppercase;color:var(--mute);background:#141018}
.rs-stage.loading .rs-spin{display:grid}
.rs-badge{position:absolute;right:14px;top:14px;z-index:5;font:600 .7rem Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;padding:7px 14px;border-radius:30px;background:rgba(8,7,12,.62);border:1px solid var(--line);backdrop-filter:blur(8px);color:var(--ink);pointer-events:none}
#studio.touring .rs-badge::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--gold);margin-right:8px;animation:rsb 1s ease-in-out infinite alternate}
@keyframes rsb{to{opacity:.2}}
.rs-hot{position:absolute;z-index:3;width:34px;height:34px;margin:-17px 0 0 -17px;border:0;padding:0;background:none;cursor:pointer;display:none}
.rs-stage.painting .rs-hot{display:block}
.rs-hot::before,.rs-hot::after{content:"";position:absolute;border-radius:50%}
.rs-hot::before{inset:11px;background:var(--gold2);box-shadow:0 0 0 2px rgba(0,0,0,.35)}
.rs-hot::after{inset:4px;border:2px solid var(--gold2);animation:rsp 1.8s ease-out infinite}
@keyframes rsp{from{transform:scale(.6);opacity:1}to{transform:scale(1.6);opacity:0}}
.rs-hot span{position:absolute;left:50%;bottom:34px;transform:translateX(-50%);white-space:nowrap;font:600 .68rem Inter,sans-serif;color:var(--ink);background:rgba(8,7,12,.8);border:1px solid var(--line);padding:3px 9px;border-radius:20px;opacity:0;transition:opacity .2s;pointer-events:none}
.rs-hot:hover span,.rs-hot:focus-visible span{opacity:1}
.rs-stks{position:absolute;inset:0;z-index:4;pointer-events:none}
.rs-stk{position:absolute;pointer-events:auto;cursor:grab;touch-action:none}
.rs-stk.sel{outline:1.5px dashed var(--gold2);outline-offset:3px}
.rs-stk button{position:absolute;width:32px;height:32px;border-radius:50%;display:none;place-items:center;border:2px solid var(--bg);background:var(--gold2);color:var(--bg);font-size:16px;line-height:1;padding:0;cursor:pointer}
.rs-stk.sel button{display:grid}.rs-stk .x{right:-18px;top:-18px}.rs-stk .h{right:-18px;bottom:-18px;cursor:nwse-resize}
.rs-split{position:absolute;top:0;bottom:0;left:0;z-index:6;width:44px;margin-left:-22px;display:none;cursor:ew-resize;touch-action:none}
.rs-stage.comparing .rs-split{display:block}
.rs-split::before{content:"";position:absolute;left:21px;top:0;bottom:0;width:2px;background:var(--gold2);box-shadow:0 0 12px rgba(0,0,0,.5)}
.rs-split i{position:absolute;left:4px;top:50%;width:36px;height:36px;margin-top:-18px;border-radius:50%;background:var(--gold2);box-shadow:0 4px 16px rgba(0,0,0,.4)}
.rs-split i::after{content:"‹ ›";position:absolute;inset:0;display:grid;place-items:center;color:var(--bg);font:600 14px Inter,sans-serif}
.rs-split span{position:absolute;right:30px;top:14px;font:600 .65rem Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;background:rgba(8,7,12,.62);padding:6px 12px;border-radius:20px;color:var(--ink);white-space:nowrap}
.rs-toast{position:absolute;left:50%;bottom:62px;z-index:7;transform:translate(-50%,16px);opacity:0;max-width:92%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;background:rgba(8,7,12,.88);border:1px solid var(--line);padding:9px 18px;border-radius:30px;font-size:.85rem;color:var(--ink);transition:.3s;pointer-events:none}
.rs-toast.on{opacity:1;transform:translate(-50%,0)}
.rs-panel{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:18px;backdrop-filter:blur(14px);position:sticky;top:90px}
@media (max-width:960px){.rs-panel{position:static;padding:14px}}
.rs-tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:4px;border-radius:40px;background:rgba(255,255,255,.05);margin-bottom:16px}
.rs-tab{min-height:44px;border:0;border-radius:40px;background:none;color:var(--mute);font:600 .8rem Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;cursor:pointer}
.rs-tab[aria-selected=true]{background:var(--ink);color:var(--bg)}
.rs-scenes{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
@media (max-width:960px){.rs-scenes{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -14px;padding:0 14px 4px}.rs-scene{flex:0 0 31%;scroll-snap-align:start}}
.rs-scene{min-height:74px;border-radius:16px;border:1px solid var(--line);background:rgba(255,255,255,.03);color:var(--ink);cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:8px 6px;font:400 .76rem/1.2 Inter,sans-serif;text-align:center;transition:border-color .2s,background .2s,transform .2s}
.rs-scene i{font-style:normal;font-size:1.25rem;line-height:1}
.rs-scene[aria-pressed=true]{border-color:var(--gold);background:color-mix(in srgb,var(--gold) 18%,transparent);transform:translateY(-2px)}
.rs-desc{margin:14px 0;font-size:.88rem;color:var(--mute);min-height:3.2em}
.rs-desc b{display:block;color:var(--ink);font-weight:600;margin-bottom:2px}
.rs-ctl{display:block;margin-top:12px;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.rs-ctl span{float:right;letter-spacing:0;text-transform:none;color:var(--ink)}
.rs-ctl input{display:block;width:100%;margin-top:8px;accent-color:var(--gold);height:32px}
#rs-k{-webkit-appearance:none;appearance:none;height:10px;border-radius:10px;margin:14px 0 10px;background:linear-gradient(90deg,#ff8a2a,#ffc77a 25%,#fff1dc 45%,#f4f6ff 65%,#b9d3ff)}
#rs-k::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;border-radius:50%;background:var(--ink);border:3px solid var(--bg);box-shadow:0 2px 8px rgba(0,0,0,.5)}
#rs-k::-moz-range-thumb{width:22px;height:22px;border-radius:50%;background:var(--ink);border:3px solid var(--bg)}
.rs-kwrap[hidden]{display:none}
.rs-lab{font-size:.75rem;letter-spacing:.2em;text-transform:uppercase;color:var(--mute);margin-bottom:10px}
.rs-sw{display:grid;grid-template-columns:repeat(6,1fr);gap:8px}
.rs-swatch{aspect-ratio:1;min-width:40px;border-radius:50%;border:2px solid rgba(255,255,255,.14);cursor:pointer;padding:0}
.rs-swatch[aria-pressed=true]{border-color:var(--gold2);box-shadow:0 0 0 3px color-mix(in srgb,var(--gold) 35%,transparent)}
.rs-cname{margin:12px 0;font-size:.95rem}
.rs-custom{display:flex;align-items:center;gap:10px;font-size:.85rem;color:var(--mute)}
.rs-custom input{width:44px;height:44px;border:0;background:none;padding:0;cursor:pointer}
.rs-tip{font-size:.82rem;color:var(--mute);margin-top:12px;border-top:1px solid var(--line);padding-top:12px}
.rs-panel,.rs-panel>div{min-width:0}
.rs-hl{position:absolute;inset:0;width:100%;height:100%;z-index:3;pointer-events:none;opacity:0;mix-blend-mode:screen}
.rs-hl.on{animation:rshl 1.6s ease-out}
@keyframes rshl{0%,30%{opacity:1}100%{opacity:0}}
.rs-split b{position:absolute;left:30px;top:14px;font:600 .65rem Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;background:rgba(8,7,12,.62);padding:6px 12px;border-radius:20px;color:var(--gold2);white-space:nowrap}
.rs-lab .rs-cname{float:right;letter-spacing:0;text-transform:none;color:var(--ink);margin:0}
.rs-objs{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}
.rs-obj{display:inline-flex;align-items:center;gap:7px;min-height:38px;padding:0 13px 0 9px;border-radius:30px;border:1px solid var(--line);background:rgba(255,255,255,.03);color:var(--ink);font:400 .8rem Inter,sans-serif;cursor:pointer}
.rs-obj i{width:14px;height:14px;border-radius:50%;border:1.5px dashed rgba(255,255,255,.35)}
.rs-obj i.on{border:1.5px solid rgba(255,255,255,.5)}
.rs-obj[aria-pressed=true]{border-color:var(--gold);background:color-mix(in srgb,var(--gold) 20%,transparent)}
.rs-sw{grid-template-columns:repeat(7,minmax(0,1fr))!important;margin-bottom:12px}
.rs-swatch{min-width:0!important;transition:transform .15s}
.rs-swatch:active{transform:scale(.9)}
.rs-orig{background:rgba(255,255,255,.06);color:var(--ink);font-size:1.1rem;display:grid;place-items:center}
.rs-pals{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;margin-bottom:4px}
.rs-pal{display:flex;align-items:center;gap:8px;min-height:40px;padding:0 10px;border-radius:12px;border:1px solid var(--line);background:rgba(255,255,255,.03);color:var(--ink);font:400 .76rem Inter,sans-serif;cursor:pointer;text-align:left}
.rs-pal span{display:flex;flex:0 0 auto}.rs-pal i{width:12px;height:22px}.rs-pal i:first-child{border-radius:6px 0 0 6px}.rs-pal i:last-child{border-radius:0 6px 6px 0}
.rs-cats{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 -2px 12px;padding:2px}
.rs-cats::-webkit-scrollbar{display:none}
.rs-cat{flex:0 0 auto;display:inline-flex;align-items:center;gap:7px;min-height:44px;padding:3px 13px 3px 3px;border-radius:30px;border:1px solid var(--line);background:rgba(255,255,255,.03);color:var(--ink);font:400 .8rem Inter,sans-serif;cursor:pointer}
.rs-cat img{width:36px;height:36px;border-radius:50%;object-fit:contain;background:#efe9e0;padding:3px}
.rs-cat[aria-pressed=true]{border-color:var(--gold);background:color-mix(in srgb,var(--gold) 20%,transparent)}
.rs-vars{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.rs-var{min-width:0;display:flex;flex-direction:column;gap:5px;padding:0;border:0;background:none;color:var(--mute);font:400 .66rem/1.2 Inter,sans-serif;cursor:pointer;text-align:center}
.rs-var .f{display:block;aspect-ratio:1;border-radius:12px;background:linear-gradient(160deg,#f6f2ec,#e6ded2);border:2px solid transparent;padding:12%;overflow:hidden;transition:border-color .2s,transform .2s}
.rs-var img{display:block;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 4px 6px rgba(0,0,0,.18))}
.rs-var .n{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rs-var:hover .f{transform:translateY(-2px)}
.rs-var[aria-pressed=true] .f{border-color:var(--gold)}
.rs-var[aria-pressed=true] .n{color:var(--ink)}
.rs-drow{display:flex;gap:8px;margin-top:12px}
 #rs-pano{position:absolute;inset:0;width:100%;height:100%;display:none;z-index:4;touch-action:none;cursor:grab}
#studio.pano #rs-pano{display:block}
#studio.pano .rs-stks,#studio.pano .rs-split,#studio.pano .rs-hl{display:none}
#studio.pano #rs-p-decor .rs-objrow,#studio.pano #rs-p-decor .rs-objlab{display:none}
.rs-360{position:absolute;left:14px;bottom:14px;z-index:6;display:inline-flex;align-items:center;gap:8px;font:600 .7rem Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:7px 14px 7px 7px;border-radius:30px;background:rgba(8,7,12,.62);border:1px solid var(--line);backdrop-filter:blur(8px);color:var(--ink);cursor:pointer}
.rs-360 span{display:grid;place-items:center;height:24px;padding:0 8px;border-radius:20px;background:var(--gold);color:#1a1418;letter-spacing:0}
.rs-360[aria-pressed=true]{background:#f6efe6;color:#1a1418}
.rs-objrow{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}
.rs-have{display:inline-flex;align-items:center;gap:7px;min-height:38px;padding:0 13px 0 7px;border-radius:30px;border:1px solid var(--line);background:rgba(255,255,255,.03);color:var(--ink);font:400 .8rem Inter,sans-serif;cursor:pointer}
.rs-have i{display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:rgba(255,255,255,.08);font-style:normal;font-size:.85rem}
.rs-have.gone{color:var(--mute);border-style:dashed}
.rs-have.gone i{background:color-mix(in srgb,var(--gold) 35%,transparent);color:var(--ink)}
.rs-rm{position:absolute;transform:translate(-50%,-50%);z-index:6;pointer-events:auto;white-space:nowrap;font:600 .78rem Inter,sans-serif;padding:10px 16px;border-radius:30px;border:0;background:#f6efe6;color:#1a1418;box-shadow:0 8px 24px rgba(0,0,0,.45);cursor:pointer;animation:rsrm .25s ease-out}
@keyframes rsrm{from{opacity:0;transform:translate(-50%,-30%)}}
@media (max-width:960px){.rs-vars{grid-template-columns:repeat(4,minmax(0,1fr))}.rs-sw{grid-template-columns:repeat(7,minmax(0,1fr))!important}}
.rs-acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px;padding-top:16px;border-top:1px solid var(--line)}
.rs-act{flex:1 1 auto;min-height:44px;padding:0 14px;border-radius:40px;border:1px solid var(--line);background:none;color:var(--ink);font:400 .8rem Inter,sans-serif;cursor:pointer}
.rs-act[aria-pressed=true]{border-color:var(--gold);color:var(--gold)}
.rs-act:disabled{opacity:.35;cursor:default}
.rs-act.go{flex-basis:100%;background:var(--gold);border-color:var(--gold);color:var(--bg);font-weight:600;letter-spacing:.18em;text-transform:uppercase}
.rs-modal{position:fixed;inset:0;z-index:120;display:grid;place-items:center;padding:16px;background:rgba(4,3,6,.86);backdrop-filter:blur(6px)}
.rs-modal[hidden]{display:none}
.rs-mbox{width:min(520px,100%);max-height:94svh;overflow:auto;background:var(--bg);border:1px solid var(--line);border-radius:22px;padding:18px;text-align:center}
.rs-mbox img{width:100%;border-radius:14px;display:block}
.rs-mbox h3{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:2rem;margin:14px 0 4px}
.rs-mbox p{color:var(--mute);font-size:.85rem;margin-bottom:14px}
.rs-mrow{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.rs-mrow a,.rs-mrow button{display:inline-flex;align-items:center;justify-content:center}
.no-gl .rs-tab[data-mode=light]{opacity:.4}
</style>
<section id="studio" data-shape="1" data-base="assets/studio/">
  <div class="rs-head"><div class="eb">New · Room Studio</div>
    <h2 class="disp words">Play with the <span class="scr gold">light</span></h2>
    <p class="fade">See one room in daylight, warm bulbs, candlelight or neon. Repaint the walls and bedding, add decor, then save your look.</p></div>
  <div class="rs-grid">
    <div>
      <div class="rs-rooms" role="group" aria-label="Choose a room"></div>
      <div class="rs-stage loading">
        <canvas id="rs-gl" width="900" height="999" role="img" aria-label="Room photo in the chosen light"></canvas>
        <canvas class="rs-hl" width="900" height="999" aria-hidden="true"></canvas><div class="rs-stks"></div>
        <canvas id="rs-pano" aria-label="360 degree view of the room, drag to look around"></canvas>
        <button type="button" class="rs-360" aria-pressed="false"><span>360°</span> Look around</button>
        <div class="rs-split" role="slider" tabindex="0" aria-label="Drag to compare with the original photo" aria-valuemin="0" aria-valuemax="100"><span>Original</span><b>Your look</b><i></i></div>
        <span class="rs-badge">As photographed</span>
        <div class="rs-spin">Loading room…</div>
        <div class="rs-toast" role="status" aria-live="polite"></div>
      </div>
    </div>
    <div class="rs-panel">
      <div class="rs-tabs" role="tablist" aria-label="Studio tools">
        <button type="button" class="rs-tab" role="tab" data-mode="light" aria-selected="true">Light</button>
        <button type="button" class="rs-tab" role="tab" data-mode="paint" aria-selected="false">Colour</button>
        <button type="button" class="rs-tab" role="tab" data-mode="decor" aria-selected="false">Decor</button>
      </div>
      <div id="rs-p-light">
        <div class="rs-scenes" role="group" aria-label="Lighting"></div>
        <p class="rs-desc" aria-live="polite"></p>
        <label class="rs-ctl rs-kwrap">Bulb colour <span class="rs-kval"></span><input type="range" id="rs-k" aria-label="Bulb colour" min="1800" max="9000" step="100" value="2700"></label>
        <label class="rs-ctl">Brightness<input type="range" id="rs-b" aria-label="Brightness" min="50" max="160" value="100"></label>
      </div>
      <div id="rs-p-paint" hidden>
        <p class="rs-lab">1 · What to recolour</p>
        <div class="rs-objs" role="group" aria-label="Surfaces"></div>
        <p class="rs-lab">2 · Tap a colour <span class="rs-cname">Sage</span></p>
        <div class="rs-sw"></div>
        <label class="rs-custom">Mix your own <input type="color" id="rs-custom" aria-label="Mix your own colour" value="#8a9a7b"></label>
        <p class="rs-lab">Or a whole scheme</p>
        <div class="rs-pals"></div>
        <p class="rs-tip">Tip: tap anything in the photo to paint it. Then try Light → Warm bulbs to see your colours at night.</p>
      </div>
      <div id="rs-p-decor" hidden>
        <p class="rs-lab rs-objlab">Already in the room · tap to take out</p>
        <div class="rs-objrow" role="group" aria-label="Items in the photo"></div>
        <p class="rs-lab">Add something new</p>
        <div class="rs-cats" role="group" aria-label="Decor type"></div>
        <div class="rs-vars"></div>
        <div class="rs-drow"><button type="button" class="rs-act" id="rs-more">+ Add another</button><button type="button" class="rs-act" id="rs-del" disabled>Remove</button></div>
        <div class="rs-drow"><button type="button" class="rs-act" id="rs-sm" disabled aria-label="Make smaller">− Smaller</button><button type="button" class="rs-act" id="rs-bg" disabled aria-label="Make bigger">+ Bigger</button></div>
        <p class="rs-tip">Each piece finds its own spot and true size. Tap another style to swap it in place; drag to move, corner to resize.</p>
      </div>
      <div class="rs-acts">
        <button type="button" class="rs-act" id="rs-compare" aria-pressed="false">Before / after</button>
        <button type="button" class="rs-act" id="rs-surprise">✦ Surprise me</button>
        <button type="button" class="rs-act" id="rs-undo" disabled>Undo</button>
        <button type="button" class="rs-act" id="rs-reset">Reset</button>
        <button type="button" class="rs-act go" id="rs-save">Save my look</button>
      </div>
    </div>
  </div>
  <div class="rs-modal" hidden role="dialog" aria-modal="true" aria-label="Your saved look">
    <div class="rs-mbox"><img id="rs-out" width="900" height="900" style="height:auto" loading="lazy" alt="Your room design">
      <h3>Your look is ready</h3><p>Download it, share it, or pin it to find it later.</p>
      <div class="rs-mrow"><a class="rs-act go" id="rs-dl" href="#" download style="flex-basis:auto">Download</a>
        <button type="button" class="rs-act" id="rs-share" hidden>Share</button>
        <a class="rs-act rs-guide" href="guides/">Read the guide</a>
        <button type="button" class="rs-act" id="rs-close">Keep designing</button></div></div>
  </div>
</section>
<script src="assets/studio/studio.js?v=5" defer></script>

<style>
#rule{display:grid;grid-template-columns:1fr 1fr;gap:6vw;align-items:center;padding:18vh 5vw}
.pin{position:relative;aspect-ratio:2/3;max-height:82vh;border-radius:22px;overflow:hidden;border:1px solid var(--line);box-shadow:0 40px 120px rgba(0,0,0,.6);display:flex;flex-direction:column;justify-content:flex-end;padding:8%}
.pin>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top;z-index:-2}
.pin::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(8,7,12,.15),rgba(8,7,12,.92) 55%)}
.pin h3{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:clamp(1.5rem,2.4vw,2.3rem);line-height:1;margin:8px 0 18px}
.pin ol{list-style:none;display:flex;flex-direction:column;gap:9px}
.pin li{display:flex;gap:12px;align-items:center;font-size:clamp(.8rem,1.05vw,.95rem)}
.pin li b{box-shadow:0 0 0 0 var(--gold);flex:0 0 26px;height:26px;border-radius:50%;background:var(--gold);color:var(--bg);display:grid;place-items:center;font-size:.75rem;font-weight:600}
.pin .rl{margin-top:16px;border-top:1px solid var(--line);padding-top:12px;font-family:"Cormorant Garamond";font-style:italic;font-size:1.15rem;color:var(--gold2)}
.rt h2{font-size:clamp(2.8rem,6vw,5.5rem);margin:14px 0 22px}
.rt p{color:var(--mute);max-width:430px;margin-bottom:30px}
@media (max-width:860px){#rule{grid-template-columns:1fr}}
</style>
<section id="rule" data-shape="3">
  <a class="pin" id="pin" href="__FEAT_URL__"><img src="__FEAT_IMG__" width="760" height="1140" alt="__FEAT_T__" loading="lazy" decoding="async">
    <div class="eb">__FEAT_CAT__ guide</div><h3>__FEAT_T__</h3><ol>__STEPS__</ol><div class="rl">The rule: __FEAT_RULE__</div></a>
  <div class="rt"><div class="eb">Every guide, one format</div><h2 class="disp words">Steps that <span class="scr gold">build</span> themselves</h2>
  <p class="fade">A headline, numbered steps, then one rule to remember. Scroll and watch this real guide assemble, then tap it to read the full page.</p>
  <a class="mag" href="__FEAT_URL__">Read this guide</a></div>
</section>

<style>
#boards{padding:12vh 5vw 16vh}
#boards h2{font-size:clamp(3rem,8vw,7rem);margin:10px 0 7vh}
.bgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;perspective:1200px}
.bd{position:relative;aspect-ratio:3/4;border-radius:22px;overflow:hidden;border:1px solid var(--line);transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s}
.bd img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top;transition:transform 1.2s}
.bd:hover img{transform:scale(1.07)}
.bd div{position:absolute;inset:auto 0 0 0;padding:26px;background:linear-gradient(transparent,rgba(8,7,12,.92))}
.bd small{font-size:.72rem;letter-spacing:.3em;text-transform:uppercase;color:var(--gold)}
.bd b{display:block;font-family:Anton;font-weight:400;font-size:2.6rem;text-transform:uppercase;line-height:1.05}
.bd span{font-size:.85rem;color:var(--mute)}
@media (max-width:860px){.bgrid{grid-template-columns:1fr}}
</style>
<section id="boards" data-shape="4">
  <div class="eb">Three boards</div><h2 class="disp words">Curated <span class="scr gold">quietly</span></h2>
  <div class="bgrid">__BOARDS__</div>
</section>

<style>
.cta{min-height:100svh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 5vw}
.cta h2{font-size:clamp(4rem,13vw,12rem)}
.cta h2 .r{display:block;overflow:hidden;padding-bottom:.2em;margin-bottom:-.12em}
.cta p{color:var(--mute);margin:26px 0 38px}
footer{padding:26px 5vw;border-top:1px solid var(--line);display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-size:.75rem;letter-spacing:.2em;color:var(--mute)}
</style>
<section class="cta" data-shape="5">
  <div class="eb">Save this for later</div>
  <h2 class="disp"><span class="r split">Save the</span><span class="r"><span class="scr gold split">elegance.</span></span></h2>
  <p class="fade">Fresh guides every day across home, fashion and beauty.</p>
  <div class="btns" style="justify-content:center"><a class="mag solid" href="guides/">Browse all guides</a><a class="mag" href="__PIN__">Pinterest</a></div>
</section>
__ANSWERS__
</main>
<style>
.answers{position:relative;z-index:2;padding:clamp(3rem,8vw,7rem) 5vw;max-width:1100px;margin:0 auto}
.answers .disp{margin:.4rem 0 2rem}.qa details{border-bottom:1px solid var(--line)}
.qa summary{cursor:pointer;list-style:none;padding:1.15rem 2.5rem 1.15rem 0;position:relative;font:500 clamp(1.15rem,2.2vw,1.5rem)/1.3 'Cormorant Garamond',serif;font-style:italic}
.qa summary::-webkit-details-marker{display:none}.qa summary:after{content:"+";position:absolute;right:.3rem;top:1rem;color:var(--gold);font:400 1.6rem/1 Inter,sans-serif;transition:transform .3s}
.qa details[open] summary:after{transform:rotate(45deg)}.qa details p{margin:0 0 1.3rem;color:var(--mute)}.qa a{color:var(--gold)}
.upd{margin-top:1.5rem;font-size:.75rem;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
footer a{color:inherit}
</style>
<style>
.themes{position:fixed;right:18px;top:86px;z-index:70;display:flex;align-items:center;gap:8px;padding:8px 12px;border:1px solid var(--line);border-radius:40px;background:color-mix(in srgb,var(--bg) 75%,transparent);backdrop-filter:blur(10px);font-size:.7rem;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
.themes button{width:26px;height:26px;border-radius:50%;border:2px solid transparent;cursor:pointer;transition:transform .3s,border-color .3s;padding:0}
.themes button:hover{transform:scale(1.2)}.themes button[aria-pressed=true]{border-color:var(--ink)}
@media (max-width:760px){.themes{top:auto;bottom:calc(14px + env(safe-area-inset-bottom));right:14px}}
@media (max-width:760px){.themes span{display:none}}
</style>
<div class="themes" role="region" aria-label="Colour theme"><span>Colour</span>
<button data-t="" aria-pressed="true" aria-label="Rose champagne" style="background:linear-gradient(135deg,#fbe2d6,#e7b8a0)"></button>
<button data-t="gold" aria-pressed="false" aria-label="Classic gold" style="background:linear-gradient(135deg,#f3dca6,#d4af6a)"></button>
<button data-t="amethyst" aria-pressed="false" aria-label="Royal amethyst" style="background:linear-gradient(135deg,#e6dcff,#b9a0ff)"></button>
<button data-t="emerald" aria-pressed="false" aria-label="Emerald" style="background:linear-gradient(135deg,#d3f7e8,#6fd6b0)"></button>
<button data-t="platinum" aria-pressed="false" aria-label="Platinum" style="background:linear-gradient(135deg,#ffffff,#c9d0dc)"></button></div>
<footer><span>© Elegant Life</span><span>__FOOT__</span><span><a href="/privacy.html" style="color:inherit">Privacy</a> · <a href="/terms.html" style="color:inherit">Terms</a> · <a href="/cookies.html" style="color:inherit">Cookies</a></span><span><a href="https://websitelaunches.com/site/elegantlifeguides.com" target="_blank" rel="noopener"><img src="https://websitelaunches.com/badge/elegantlifeguides.com.svg?theme=dark" alt="Established online - Public launch record" width="255" height="55" loading="lazy"></a></span><span><a href="https://fazier.com" target="_blank" rel="noopener"><img src="https://fazier.com/api/v1//public/badges/launch_badges.svg?badge_type=featured&amp;theme=light" alt="Featured on Fazier" width="182" height="43" loading="lazy"></a></span></footer>

<script>
(function(){
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,touch=matchMedia('(hover:none)').matches;
var mx=innerWidth/2,my=innerHeight/2;
/* split text */
document.querySelectorAll('.split').forEach(function(el){el.innerHTML=Array.from(el.textContent).map(function(c){return '<span class="ch">'+(c===' '?'&nbsp;':c)+'</span>'}).join('')});
document.querySelectorAll('.words').forEach(function(el){var o=[];el.childNodes.forEach(function(n){if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(function(t){if(t.trim())o.push('<span style="display:inline-block;overflow:hidden;vertical-align:top"><span class="wd" style="display:inline-block">'+t+'</span></span>');else if(t)o.push(' ')})}else o.push('<span style="display:inline-block;overflow:hidden;vertical-align:top;padding-right:.1em"><span class="wd '+n.className+'" style="display:inline-block">'+n.textContent+'</span></span>')});el.innerHTML=o.join('')});

/* theme switcher */
var mat3=null;function pc(){return getComputedStyle(document.documentElement).getPropertyValue('--pc').trim()||'#ffe2a8'}
function setTheme(t){if(t)document.documentElement.dataset.theme=t;else delete document.documentElement.dataset.theme;
  document.querySelectorAll('.themes button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.t===t))});
  if(mat3)mat3.color.set(pc());try{localStorage.setItem('elTheme',t)}catch(e){}}
document.querySelectorAll('.themes button').forEach(function(b){b.addEventListener('click',function(){setTheme(b.dataset.t)})});
try{var st0=localStorage.getItem('elTheme');if(st0!==null)setTheme(st0)}catch(e){}
/* ripple on click */
document.querySelectorAll('.mag').forEach(function(b){b.addEventListener('click',function(e){var r=b.getBoundingClientRect(),d=document.createElement('span'),z=Math.max(r.width,r.height);d.className='rip';d.style.cssText='width:'+z+'px;height:'+z+'px;left:'+(e.clientX-r.left-z/2)+'px;top:'+(e.clientY-r.top-z/2)+'px';b.appendChild(d);setTimeout(function(){d.remove()},700)})});
/* cursor sparkle trail (desktop) */
if(!touch&&!reduce){var lastS=0;addEventListener('pointermove',function(e){var n=performance.now();if(n-lastS<45)return;lastS=n;var s=document.createElement('i');s.className='spark';s.style.left=e.clientX+'px';s.style.top=e.clientY+'px';s.style.setProperty('--dx',(Math.random()*40-20)+'px');s.style.setProperty('--dy',(Math.random()*30+10)+'px');document.body.appendChild(s);setTimeout(function(){s.remove()},900)})}
/* hero slideshow */
var caps=__CAPS__,sl=document.querySelectorAll('.sl'),bars=document.getElementById('bars'),cur=0,tm;
caps.forEach(function(c,i){var b=document.createElement('button');b.className='bar';b.setAttribute('aria-label','Show slide '+(i+1));b.innerHTML='<i></i>';b.onclick=function(){go(i)};bars.appendChild(b)});
function fill(i){var m=sl[(i+sl.length)%sl.length].querySelector('img[data-src]');if(m){m.srcset=m.dataset.srcset||'';m.src=m.dataset.src;m.removeAttribute('data-src')}}
function go(i){sl[cur].classList.remove('on');cur=(i+sl.length)%sl.length;fill(cur);sl[cur].classList.add('on');
  bars.querySelectorAll('.bar').forEach(function(b,j){b.classList.toggle('on',j===cur);b.classList.toggle('done',j<cur)});
  document.getElementById('nowt').textContent=caps[cur].t;document.getElementById('now').href=caps[cur].u;
  clearTimeout(tm);if(!reduce)tm=setTimeout(function(){go(cur+1)},6000)}
go(0);addEventListener('load',function(){setTimeout(function(){fill(cur+1)},3000)});var tx=0;var hero=document.querySelector('.hero');
hero.addEventListener('touchstart',function(e){tx=e.touches[0].clientX},{passive:true});
hero.addEventListener('touchend',function(e){var d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)go(cur+(d<0?1:-1))});

/* nav + cursor + magnetic + tilt */
var nav=document.getElementById('nav');addEventListener('scroll',function(){nav.classList.toggle('solid',scrollY>60)},{passive:true});
var cu=document.getElementById('cur'),cx=mx,cy=my;
addEventListener('pointermove',function(e){mx=e.clientX;my=e.clientY});
if(!touch)(function l(){cx+=(mx-cx)*.16;cy+=(my-cy)*.16;cu.style.transform='translate('+(cx-cu.offsetWidth/2)+'px,'+(cy-cu.offsetHeight/2)+'px)';requestAnimationFrame(l)})();
document.querySelectorAll('a,button').forEach(function(a){a.addEventListener('pointerenter',function(){cu.classList.add('big')});a.addEventListener('pointerleave',function(){cu.classList.remove('big')})});
if(!touch&&!reduce){
document.querySelectorAll('.mag').forEach(function(b){b.addEventListener('pointermove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+(e.clientX-r.left-r.width/2)*.3+'px,'+(e.clientY-r.top-r.height/2)*.4+'px)'});b.addEventListener('pointerleave',function(){b.style.transition='transform .6s cubic-bezier(.2,1.4,.4,1)';b.style.transform='';setTimeout(function(){b.style.transition=''},600)})});
document.querySelectorAll('.tilt').forEach(function(c){c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.transform='translateY(-8px)';c.style.setProperty('--gx',x*100+'%');c.style.setProperty('--gy',y*100+'%')});c.addEventListener('pointerleave',function(){c.style.transform=''})});}

/* 3D particle stage, loaded after first paint */
var shapeIdx=0,camP=0;
function load(src){return new Promise(function(ok,no){var s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=no;document.head.appendChild(s)})}
function stage(){
  var T3=window.THREE,cv=document.getElementById('stage'),r=new T3.WebGLRenderer({canvas:cv,alpha:true,antialias:!touch});
  r.setPixelRatio(Math.min(devicePixelRatio,touch?1.5:2));
  var sc=new T3.Scene(),cam=new T3.PerspectiveCamera(45,1,.1,100);sc.fog=new T3.FogExp2(0x08070c,.06);
  var low=touch||(navigator.hardwareConcurrency||8)<=4,N=low?1800:5000,R=Math.random,TAU=Math.PI*2;
  var S=[function(i){var p=Math.acos(1-2*(i+.5)/N),t=Math.PI*(1+Math.sqrt(5))*i,s=2.6;return[Math.cos(t)*Math.sin(p)*s,Math.sin(t)*Math.sin(p)*s,Math.cos(p)*s]},
    function(){var u=R()*TAU,v=R()*TAU,a=2.4,q=.7;return[(a+q*Math.cos(v))*Math.cos(u),(a+q*Math.cos(v))*Math.sin(u),q*Math.sin(v)]},
    function(){var x=(R()*2-1)*7,z=(R()*2-1)*6;return[x,Math.sin(x*1.1)*.5*Math.cos(z*.7)-2,z]},
    function(){var t=R()*TAU*3,a=1.7+R()*.15;return[Math.cos(t)*a,t/(TAU*3)*5.5-2.75,Math.sin(t)*a]},
    function(){var s=2,f=R()*6|0,a=(R()*2-1)*s,b=(R()*2-1)*s,c=f%2?s:-s;return f<2?[c,a,b]:f<4?[a,c,b]:[a,b,c]},
    function(){var t=R()*TAU,k=2.6*Math.cos(2*t);return[k*Math.cos(t)*1.1,k*Math.sin(t)*1.1,(R()-.5)*.3]}];
  var asp=innerWidth/innerHeight,k=Math.min(1,asp*1.2);
  function logo(){var W=400,c=document.createElement('canvas');c.width=c.height=W;var x=c.getContext('2d');
    x.strokeStyle='#fff';x.fillStyle='#fff';x.lineWidth=7;x.beginPath();x.arc(200,200,180,0,TAU);x.stroke();
    x.lineWidth=2;x.beginPath();x.arc(200,200,158,0,TAU);x.stroke();
    x.font="italic 500 300px 'Cormorant Garamond', Georgia, serif";x.textAlign='center';x.textBaseline='middle';x.fillText('E',196,214);
    var d=x.getImageData(0,0,W,W).data,P=[];for(var y=0;y<W;y+=2)for(var q=0;q<W;q+=2)if(d[(y*W+q)*4+3]>128)P.push(q,y);
    var a=new Float32Array(N*3),sc=5.4*k/W,ox=asp>1?2.6:0,oy=asp>1?.2:1.4;
    for(var i=0;i<N;i++){var j=(R()*P.length/2|0)*2;a[i*3]=(P[j]-W/2)*sc+ox+(R()-.5)*.03;a[i*3+1]=-(P[j+1]-W/2)*sc+oy+(R()-.5)*.03;a[i*3+2]=(R()-.5)*.25}
    return a}
  var TG=S.map(function(fn){var a=new Float32Array(N*3);for(var i=0;i<N;i++)a.set(fn(i),i*3);return a});
  var LG=logo();TG[0]=LG;var LG2=new Float32Array(LG.length);for(var i=0;i<LG.length;i+=3){LG2[i]=LG[i]-(asp>1?2.6:0);LG2[i+1]=LG[i+1]-(asp>1?.2:1.4)+.3;LG2[i+2]=LG[i+2]}TG[5]=LG2;
  var pos=new Float32Array(N*3);for(var i=0;i<pos.length;i++)pos[i]=(R()-.5)*16;
  var g=new T3.BufferGeometry();g.setAttribute('position',new T3.BufferAttribute(pos,3));
  var c2=document.createElement('canvas');c2.width=c2.height=64;var x2=c2.getContext('2d'),gr=x2.createRadialGradient(32,32,0,32,32,32);
  gr.addColorStop(0,'rgba(255,242,210,1)');gr.addColorStop(.3,'rgba(212,175,106,.8)');gr.addColorStop(1,'rgba(212,175,106,0)');x2.fillStyle=gr;x2.fillRect(0,0,64,64);
  var mat=new T3.PointsMaterial({size:low?.09:.065,map:new T3.CanvasTexture(c2),transparent:true,depthWrite:false,blending:T3.AdditiveBlending,color:0xffffff});mat.color.set(pc());mat3=mat;var pts=new T3.Points(g,mat);
  var grp=new T3.Group();grp.add(pts);sc.add(grp);
  var ring=new T3.Mesh(new T3.TorusGeometry(3.9,.01,6,160),new T3.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.2}));ring.rotation.x=1.2;sc.add(ring);
  var ico=new T3.Mesh(new T3.IcosahedronGeometry(.5,1),new T3.MeshBasicMaterial({color:0xf3dca6,wireframe:true,transparent:true,opacity:.35}));ico.position.set(3.6,1.7,-1);sc.add(ico);
  function sz(){r.setSize(innerWidth,innerHeight,false);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix()}sz();addEventListener('resize',sz);
  var clk=new T3.Clock(),smx=0,smy=0,run=true,spin=0,amp=1;document.addEventListener('visibilitychange',function(){run=!document.hidden;if(run)loop()});
  cv.classList.add('on');
  function loop(){if(!run)return;var t=clk.getElapsedTime(),tg=TG[shapeIdx];
    for(var i=0;i<pos.length;i++)pos[i]+=(tg[i]-pos[i])*.045;g.attributes.position.needsUpdate=true;
    smx+=((mx/innerWidth-.5)-smx)*.05;smy+=((my/innerHeight-.5)-smy)*.05;
    var isL=shapeIdx===0||shapeIdx===5;if(isL){spin+=(Math.round(spin/TAU)*TAU-spin)*.04}else spin+=.0014;
    amp+=((isL?.15:1)-amp)*.04;mat.opacity+=((shapeIdx===5?.55:1)-mat.opacity)*.05;
    grp.rotation.y=spin+smx*(isL?.25:.6);grp.rotation.x=smy*(isL?.15:.4);ring.rotation.z=t*.05;ico.rotation.x=t*.4;ico.rotation.y=t*.3;ico.position.y=1.7+Math.sin(t)*.2;
    var a=camP*TAU;cam.position.set(Math.sin(a)*2.6*amp,(Math.cos(a*.5)*.8-.2)*amp,9.5-Math.sin(camP*Math.PI)*2.5);cam.lookAt(0,0,0);
    r.render(sc,cam);requestAnimationFrame(loop)}
  loop();
}

/* GSAP choreography */
function motion(){
  var G=window.gsap,ST=window.ScrollTrigger;G.registerPlugin(ST);
  G.to('#prog',{scaleX:1,ease:'none',scrollTrigger:{start:0,end:'max',scrub:.3}});
  ST.create({start:0,end:'max',onUpdate:function(s){camP=s.progress}});
  document.querySelectorAll('[data-shape]').forEach(function(s){ST.create({trigger:s,start:'top 55%',end:'bottom 45%',onToggle:function(e){if(e.isActive)shapeIdx=+s.dataset.shape}})});
  document.documentElement.classList.add('ready');if(innerWidth>760)G.fromTo('.hero .ch',{yPercent:115,rotateX:-90,opacity:0},{yPercent:0,rotateX:0,opacity:1,stagger:.05,duration:1.3,ease:'expo.out'});
  if(innerWidth>760)G.fromTo('.fade0',{y:30,opacity:0},{y:0,opacity:1,stagger:.12,duration:1,ease:'power3.out',delay:.5});
  G.to('.hin',{yPercent:-25,opacity:0,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
  G.fromTo('#mq',{xPercent:0},{xPercent:-40,ease:'none',scrollTrigger:{trigger:'.marq',start:'top bottom',end:'bottom top',scrub:true}});
  document.querySelectorAll('.words').forEach(function(h){G.from(h.querySelectorAll('.wd'),{yPercent:120,rotate:5,duration:1.1,stagger:.07,ease:'expo.out',scrollTrigger:{trigger:h,start:'top 82%'}})});
  G.utils.toArray('.fade').forEach(function(e){G.from(e,{y:40,opacity:0,duration:1,ease:'power3.out',scrollTrigger:{trigger:e,start:'top 88%'}})});
  G.from('.st',{y:60,opacity:0,stagger:.15,duration:1,ease:'power3.out',scrollTrigger:{trigger:'.stats',start:'top 80%'}});
  document.querySelectorAll('.count').forEach(function(el){var o={v:0},to=+el.dataset.to;G.to(o,{v:to,duration:2.2,ease:'power2.out',scrollTrigger:{trigger:el,start:'top 88%'},onUpdate:function(){el.textContent=Math.round(o.v)}})});
  /* The reel is swiped by hand. Pinning it made it cover Room Studio, because sections above change height as they are drawn. */
  document.getElementById('track').classList.add('nojs-scroll');
  if(window.ResizeObserver){var rt,bh=0;new ResizeObserver(function(){var h=document.body.scrollHeight;if(h===bh)return;bh=h;clearTimeout(rt);rt=setTimeout(function(){ST.refresh()},200)}).observe(document.body)}
  G.utils.toArray('.ri,.bd img').forEach(function(im){G.fromTo(im,{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0% 0 0 0)',duration:1.4,ease:'expo.out',scrollTrigger:{trigger:im,start:'top 92%'}})});
  G.from('.rc',{y:80,opacity:0,stagger:.08,duration:1.2,ease:'expo.out',scrollTrigger:{trigger:'#reel',start:'top 75%'}});
  var tl=G.timeline({scrollTrigger:{trigger:'#rule',start:'top 70%',end:'center 45%',scrub:1}});
  tl.from('#pin',{y:60,scale:.94,opacity:0,duration:1}).from('#pin h3',{y:30,opacity:0,duration:.5}).from('#pin li',{x:-40,opacity:0,stagger:.22,duration:.5}).from('#pin li b',{scale:0,rotate:-90,stagger:.22,duration:.4,ease:'back.out(3)'},'<').from('#pin .rl',{y:20,opacity:0,duration:.5});
  G.from('.bd',{y:80,opacity:0,stagger:.15,duration:1.3,ease:'expo.out',scrollTrigger:{trigger:'.bgrid',start:'top 85%'}});
  G.from('.cta .ch',{yPercent:115,rotateX:-80,opacity:0,stagger:.04,duration:1.2,ease:'expo.out',scrollTrigger:{trigger:'.cta',start:'top 60%'}});
}
setTimeout(function(){document.documentElement.classList.add('ready')},2500);
if(reduce){document.getElementById('track').classList.add('nojs-scroll');return}
var CDN='/assets/vendor/';
load(CDN+'gsap-3.12.5.min.js').then(function(){return load(CDN+'ScrollTrigger-3.12.5.min.js')}).then(motion).catch(function(){document.getElementById('track').classList.add('nojs-scroll')});
function start3d(){(window.requestIdleCallback||setTimeout)(function(){Promise.all([load(CDN+'three-r128.min.js'),document.fonts?document.fonts.load("italic 500 300px 'Cormorant Garamond'").catch(function(){}):0]).then(stage).catch(function(){})})}
if(innerWidth>760&&!touch)addEventListener('load',start3d);
else{var ev=['pointerdown','touchstart','scroll'],once=function(){ev.forEach(function(n){removeEventListener(n,once)});start3d()};ev.forEach(function(n){addEventListener(n,once,{passive:true})})}
})();
</script>
</body>
</html>
'''
