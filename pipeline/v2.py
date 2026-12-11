"""Cinematic home page (v2): full-screen moving hero, bold editorial type, photo carousel and a tabbed library.

Built from the same guide data as the rest of the site, so it stays up to date on every run.
"""
import os, json, html, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOG = "https://elegantlifeofficial.wordpress.com/"
HERO_PICKS = ["7-ways-to-style-a-cream-sofa", "7-ways-to-style-a-camel-coat", "7-ways-to-style-a-bedroom-for-better-sleep",
              "7-ways-to-make-your-perfume-last-all-day", "7-ways-to-make-your-bathroom-look-expensive",
              "7-ways-to-make-your-hair-grow-faster", "7-ways-to-make-your-kitchen-look-expensive"]
CAT = {"home": "Home", "fashion": "Fashion", "beauty": "Beauty"}
E = html.escape


def hero_img(g):
    """HD photo crop if the updater has fetched one, else the guide picture."""
    hd = f"assets/hero/{g['slug']}.webp"
    return hd if os.path.exists(os.path.join(ROOT, hd)) else g["image"]


def rule(g):
    r = (g.get("rule") or "").strip()
    return (r[:1].upper() + r[1:] + ".") if r else ""


def build_v2(guides, site, pinterest, stats, out_name="v2.html", indexable=False, extra_head="", qa=None):
    by_slug = {g["slug"]: g for g in guides}
    heroes = [by_slug[s] for s in HERO_PICKS if s in by_slug] or guides[:5]
    heroes = heroes[:6]
    latest = guides[:10]
    rules = [rule(g) for g in guides if rule(g) and len(rule(g)) < 70][:8]

    slides = "".join(
        f'<figure class="slide{" on" if i == 0 else ""}" data-i="{i}"><img src="{hero_img(g)}" alt="{E(g["title"])}" '
        f'{"fetchpriority=high" if i == 0 else "loading=lazy"} decoding="async"/></figure>' for i, g in enumerate(heroes))
    caps = json.dumps([{"t": g["title"], "u": f"guides/{g['slug']}.html", "c": CAT.get(g["cat"], "")} for g in heroes])
    bars = "".join(f'<button class="bar" aria-label="Show slide {i + 1}" data-i="{i}"><i></i></button>' for i in range(len(heroes)))

    cards = "".join(f'''<a class="ccard" href="guides/{g["slug"]}.html">
  <div class="cimg"><img src="{g["image"]}" width="760" height="1140" alt="{E(g["title"])}" loading="lazy" decoding="async"/></div>
  <span class="ctag">{CAT.get(g["cat"], "")} · {len(g["steps"])} steps</span><b>{E(g["title"])}</b></a>''' for g in latest)

    lib = "".join(f'''<a class="lcard" data-cat="{g["cat"]}" href="guides/{g["slug"]}.html">
  <div class="limg"><img src="{g["image"]}" width="760" height="1140" alt="{E(g["title"])}" loading="lazy" decoding="async"/></div>
  <div class="lbody"><span class="ctag">{CAT.get(g["cat"], "")}</span><b>{E(g["title"])}</b>{f"<q>{E(rule(g))}</q>" if rule(g) else ""}</div></a>''' for g in guides)
    counts = {c: sum(1 for g in guides if g["cat"] == c) for c in CAT}
    tabs = f'<button class="tab" aria-pressed="true" data-f="all">All <span>{len(guides)}</span></button>' + "".join(
        f'<button class="tab" aria-pressed="false" data-f="{c}">{l} <span>{counts[c]}</span></button>' for c, l in CAT.items() if counts[c])
    rules_html = "".join(f'<p class="rq{" on" if i == 0 else ""}">{E(r)}</p>' for i, r in enumerate(rules))
    marquee = "".join(f"<span>{w}</span><em>✦</em>" for w in ["Timeless style", "A beautiful home", "Simple beauty", "One rule to remember", "New guides daily"]) * 2

    import datetime
    answers = ""
    if qa:
        question, answer_text = qa
        items = "".join(f'<details><summary>{E(question(g["head"]))}</summary><p>{E(answer_text(g))} <a href="guides/{g["slug"]}.html">Read the full guide →</a></p></details>' for g in guides[:10])
        today = datetime.date.today()
        answers = f'''<section class="answers" id="answers"><h2 class="big light"><span>Quick</span><span class="out">answers.</span></h2>
<div class="qa">{items}</div><p class="upd">Updated <time datetime="{today.isoformat()}">{today.strftime("%-d %B %Y")}</time></p></section>'''
    robots = "index, follow, max-image-preview:large" if indexable else "noindex, follow"
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"/>
<title>Elegant Life — Timeless Style, a Beautiful Home, Simple Beauty</title>
<meta name="description" content="Free step-by-step guides for timeless fashion, an elegant home and simple beauty. {len(guides)} guides, each with one rule to remember."/>
<meta name="robots" content="{robots}"/>{f'<link rel="canonical" href="{site}/"/>' if indexable else ""}<meta name="theme-color" content="#07090d"/>
<meta name="p:domain_verify" content="6f856f8da50b688f5aa8cbb4a08f1652"/>
<meta property="og:title" content="Elegant Life"/><meta property="og:description" content="Timeless style, a beautiful home and simple beauty — step by step."/>
<meta property="og:image" content="{site}/assets/og.jpg"/><meta property="og:url" content="{site}/"/><meta name="twitter:card" content="summary_large_image"/>
{extra_head}
<link rel="icon" href="assets/og.jpg"/><link rel="preload" as="image" href="{hero_img(heroes[0])}"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&display=swap" rel="stylesheet"/>
<script>document.documentElement.classList.add("js")</script><style>{CSS}</style></head>
<body>
<header class="nav" id="nav"><a class="brand" href="./">Elegant <i>Life</i></a>
<nav><a href="#taste">Latest</a><a href="#library">Library</a><a href="about.html">About</a><a href="{BLOG}" target="_blank" rel="noopener">Blog</a>
<a class="pill" href="{pinterest}" target="_blank" rel="noopener">Pinterest</a></nav></header>

<section class="hero" aria-label="Featured guides">
  <div class="slides">{slides}</div><div class="shade"></div>
  <div class="hcopy">
    <p class="kick">Home · Fashion · Beauty</p>
    <h1><span class="cond">Your daily dose</span><span class="cond out">of elegance.</span><span class="script">Elegant Life</span></h1>
    <p class="lede">Free, step-by-step guides with one simple rule each — for timeless style, a beautiful home and easy beauty.</p>
    <div class="ctas"><a class="btn gold" href="#taste">Explore the guides</a><a class="btn ghost" href="{pinterest}" target="_blank" rel="noopener">Follow on Pinterest</a></div>
  </div>
  <a class="now" id="now" href="guides/{heroes[0]['slug']}.html"><small>Now showing</small><span id="nowT">{E(heroes[0]['title'])}</span><i>→</i></a>
  <div class="bars">{bars}</div>
  <a class="scroll" href="#taste" aria-label="Scroll down"><i></i></a>
</section>

<div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>

<section class="taste" id="taste">
  <div class="thead">
    <div><p class="kick dark">Fresh from Pinterest</p><h2 class="big"><span>Timeless taste.</span><span class="out">On repeat.</span></h2></div>
    <div class="tside"><p>New guides arrive every day — each one written out in full, with every step and the one rule to remember.</p>
    <div class="arrows"><button id="prev" aria-label="Previous guides">←</button><button id="next" aria-label="Next guides">→</button></div></div>
  </div>
  <div class="carousel" id="car">{cards}</div>
</section>

<section class="ruleband"><p class="kick">The rule</p><div class="rules">{rules_html}</div></section>

<section class="library" id="library">
  <div class="lhead"><h2 class="big light"><span>The library</span></h2><div class="tabs" role="group" aria-label="Filter guides">{tabs}</div></div>
  <div class="lgrid" id="lgrid">{lib}</div>
  <p class="more"><a class="btn ghost" href="guides/">See every guide written out</a></p>
</section>

{answers}
<section class="stats">
  <div><b data-n="{stats.get('total', '')}">{stats.get('total', '')}</b><span>Pins published</span></div>
  <div><b data-n="{len(guides)}">{len(guides)}</b><span>Written guides</span></div>
  <div><b data-n="3">3</b><span>Boards</span></div>
  <div><b>Daily</b><span>New guides</span></div>
</section>

<footer class="foot">
  <h2 class="big light"><span>Save the</span><span class="script s2">elegance.</span></h2>
  <div class="ctas"><a class="btn gold" href="{pinterest}" target="_blank" rel="noopener">Follow on Pinterest</a><a class="btn ghost" href="{BLOG}" target="_blank" rel="noopener">Read the blog</a></div>
  <p class="fine">© 2026 Elegant Life · <a href="about.html">About</a> · <a href="guides/">All guides</a> · Pin imagery is AI-generated and marked as such on Pinterest.</p>
</footer>
<script>window.HERO={caps};</script>
<script>{JS}</script>
</body></html>"""
    open(os.path.join(ROOT, out_name), "w", encoding="utf-8").write(page)


CSS = r"""
:root{--bg:#07090d;--ink:#efe9dc;--muted:#a7adb8;--gold:#d4af37;--hi:#f3dd8f;--ivory:#f3eee4;--dark:#16130d;--line:rgba(212,175,55,.25);
--cond:Anton,Impact,sans-serif;--serif:"Cormorant Garamond",Georgia,serif;--sans:Archivo,system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}img{display:block;max-width:100%}
:focus-visible{outline:2px solid var(--hi);outline-offset:3px;border-radius:6px}
.kick{font:600 .78rem/1 var(--sans);letter-spacing:.32em;text-transform:uppercase;color:var(--hi);margin:0 0 1.1rem}.kick.dark{color:#8a6a12}
/* nav */
.nav{position:fixed;inset:0 0 auto;z-index:50;display:flex;justify-content:space-between;align-items:center;padding:1rem clamp(1rem,4vw,3rem);transition:background .4s,backdrop-filter .4s,padding .4s}
.nav.solid{background:rgba(7,9,13,.78);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);padding-block:.6rem;border-bottom:1px solid var(--line)}
.brand{font:600 1.5rem/1 var(--serif);text-decoration:none;letter-spacing:.02em}.brand i{color:var(--hi)}
.nav nav{display:flex;gap:.3rem;align-items:center}.nav nav a{font:500 .82rem/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;text-decoration:none;padding:.9rem .7rem;opacity:.85}
.nav nav a:hover{opacity:1;color:var(--hi)}.nav .pill{background:var(--gold);color:#140f04;border-radius:999px;padding:.75rem 1.1rem;opacity:1;font-weight:600}
.nav .pill:hover{background:var(--hi);color:#140f04}
@media(max-width:760px){.nav nav a:not(.pill){display:none}}
/* hero */
.hero{position:relative;height:100svh;min-height:620px;overflow:hidden;isolation:isolate}
.slides,.slide{position:absolute;inset:0;margin:0}
.slide{opacity:0;transition:opacity 1.4s ease}.slide.on{opacity:1}
.slide img{width:100%;height:100%;object-fit:cover;object-position:50% 32%;transform:scale(1.14);transform-origin:50% 40%}
.slide.on img{animation:kb 9s ease-out forwards}
@keyframes kb{from{transform:scale(1.14) translate3d(1.5%,1%,0)}to{transform:scale(1.02) translate3d(-1%,-1%,0)}}
.shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,9,13,.88) 0%,rgba(7,9,13,.55) 45%,rgba(7,9,13,.15) 75%),linear-gradient(0deg,rgba(7,9,13,.95) 0%,rgba(7,9,13,0) 45%),radial-gradient(120% 80% at 50% 0%,rgba(7,9,13,.0),rgba(7,9,13,.35))}
.hcopy{position:absolute;left:clamp(1.1rem,5vw,4.5rem);right:1.1rem;bottom:clamp(5.5rem,13vh,8.5rem);max-width:880px;z-index:2}
h1{margin:0;position:relative;line-height:.9}
.cond{display:block;font:400 clamp(3.1rem,10.5vw,8.6rem)/.9 var(--cond);text-transform:uppercase;letter-spacing:.005em;color:#fff}
.cond.out{color:transparent;-webkit-text-stroke:1.5px var(--hi);background:linear-gradient(100deg,var(--hi),#fff6d0 40%,var(--gold));-webkit-background-clip:text;background-clip:text;-webkit-text-stroke:0}
.script{position:absolute;right:-.2em;top:-.55em;font:italic 500 clamp(2.6rem,7.5vw,6.4rem)/1 var(--serif);color:var(--hi);text-shadow:0 6px 40px rgba(0,0,0,.55);transform:rotate(-6deg);pointer-events:none}
.lede{max-width:520px;color:#d9d3c5;font-size:clamp(1rem,1.6vw,1.12rem);margin:1.4rem 0 1.6rem}
.ctas{display:flex;flex-wrap:wrap;gap:.8rem}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 1.4rem;border-radius:999px;font:600 .85rem/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;text-decoration:none;transition:transform .25s,background .25s,color .25s,border-color .25s}
.btn.gold{background:var(--gold);color:#140f04}.btn.gold:hover{background:var(--hi);transform:translateY(-2px)}
.btn.ghost{border:1px solid rgba(243,221,143,.55);color:var(--ink);backdrop-filter:blur(6px)}.btn.ghost:hover{border-color:var(--hi);color:var(--hi);transform:translateY(-2px)}
.now{position:absolute;right:clamp(1rem,4vw,3rem);bottom:4.6rem;z-index:3;display:flex;align-items:center;gap:.8rem;text-decoration:none;background:rgba(7,9,13,.55);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1px solid var(--line);border-radius:14px;padding:.8rem 1rem;max-width:340px}
.now small{display:block;font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:var(--hi);white-space:nowrap}.now span{font:600 1.05rem/1.2 var(--serif)}.now i{font-style:normal;color:var(--hi);transition:transform .3s}.now:hover i{transform:translateX(4px)}
.now{flex-wrap:wrap}.now small{flex-basis:100%;margin-bottom:-.4rem}
.bars{position:absolute;left:clamp(1.1rem,5vw,4.5rem);right:clamp(1rem,4vw,3rem);bottom:2rem;z-index:3;display:flex;gap:.5rem}
.bar{flex:1;height:44px;background:none;border:0;padding:0;cursor:pointer;display:flex;align-items:center}
.bar i{display:block;width:100%;height:2px;background:rgba(255,255,255,.22);position:relative;overflow:hidden;border-radius:2px}
.bar i:after{content:"";position:absolute;inset:0;background:var(--hi);transform:scaleX(0);transform-origin:left}
.bar.done i:after{transform:scaleX(1)}.bar.run i:after{animation:fill var(--dur,7s) linear forwards}
@keyframes fill{to{transform:scaleX(1)}}
.scroll{display:none}
@media(max-width:760px){.hcopy .kick{display:none}.slide img{object-position:50% 50%}.now{left:1.1rem;right:auto;bottom:4.2rem;max-width:calc(100% - 2.2rem)}.hcopy{bottom:10.5rem}.script{top:-.9em;right:0}.lede{display:none}}
/* marquee */
.marquee{background:var(--gold);color:#140f04;overflow:hidden;border-block:1px solid #b8932a}
.track{display:flex;gap:1.6rem;width:max-content;padding:.95rem 0;animation:mq 38s linear infinite;font:400 1.35rem/1 var(--cond);text-transform:uppercase;letter-spacing:.04em}
.track em{font-style:normal;opacity:.6}@keyframes mq{to{transform:translateX(-50%)}}
/* light section */
.taste{background:var(--ivory);color:var(--dark);padding:clamp(4rem,9vw,7.5rem) 0 clamp(3.5rem,7vw,6rem)}
.thead{display:flex;justify-content:space-between;align-items:flex-end;gap:2rem;flex-wrap:wrap;padding:0 clamp(1.1rem,5vw,4.5rem) 2.4rem}
.big{margin:0;font:400 clamp(3rem,9vw,7.2rem)/.88 var(--cond);text-transform:uppercase}
.big span{display:block}.big .out{color:transparent;-webkit-text-stroke:1.5px var(--dark)}
.big.light{color:#fff}.big.light .out{-webkit-text-stroke-color:var(--hi)}
.tside{max-width:380px}.tside p{margin:0 0 1.2rem;color:#4b4436}
.arrows{display:flex;gap:.6rem}.arrows button{width:52px;height:52px;border-radius:50%;border:1px solid #1d1a14;background:transparent;font-size:1.2rem;cursor:pointer;color:var(--dark);transition:background .25s,color .25s}
.arrows button:hover{background:var(--dark);color:var(--ivory)}
.carousel{display:flex;gap:1.2rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 clamp(1.1rem,5vw,4.5rem) 1rem;scrollbar-width:none;scroll-padding-inline:clamp(1.1rem,5vw,4.5rem)}
.carousel::-webkit-scrollbar{display:none}
.ccard{flex:0 0 clamp(240px,27vw,360px);scroll-snap-align:start;text-decoration:none;color:var(--dark)}
.cimg{aspect-ratio:1/1.05;border-radius:18px;overflow:hidden;background:#ddd5c4;box-shadow:0 18px 40px -22px rgba(40,30,10,.55)}
.cimg img,.limg img{width:100%;height:100%;object-fit:cover;object-position:50% 0;transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.ccard:hover .cimg img,.lcard:hover .limg img{transform:scale(1.06)}
.ctag{display:block;margin:.95rem 0 .3rem;font:600 .75rem/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:#8a6a12}
.ccard b{font:600 1.35rem/1.2 var(--serif)}
/* rule band */
.ruleband{padding:clamp(4rem,9vw,7rem) clamp(1.1rem,5vw,4.5rem);text-align:center;background:radial-gradient(70% 90% at 50% 50%,#15120b,var(--bg))}
.rules{display:grid;min-height:2.3em;font:italic 500 clamp(2rem,5.2vw,4rem)/1.12 var(--serif);color:var(--hi)}
.rq{grid-area:1/1;margin:0 auto;max-width:900px;opacity:0;transform:translateY(14px);transition:opacity .9s,transform .9s}.rq.on{opacity:1;transform:none}
/* library */
.library{padding:clamp(4rem,9vw,7rem) clamp(1.1rem,5vw,4.5rem)}
.lhead{display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:1.4rem;margin-bottom:2.2rem}
.tabs{display:flex;gap:.5rem;flex-wrap:wrap;position:sticky;top:70px}
.tab{min-height:46px;padding:0 1.1rem;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);font:600 .8rem/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;cursor:pointer;transition:background .25s,color .25s}
.tab span{opacity:.6;margin-left:.3rem}.tab[aria-pressed=true]{background:var(--gold);color:#140f04;border-color:var(--gold)}
.lgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1.3rem}
.lcard{display:flex;flex-direction:column;background:#0e1118;border:1px solid rgba(255,255,255,.06);border-radius:18px;overflow:hidden;text-decoration:none;transition:border-color .3s,transform .3s}
.lcard:hover{border-color:var(--line);transform:translateY(-4px)}.lcard.hide{display:none}
.limg{aspect-ratio:4/3.6;overflow:hidden}.lbody{padding:.2rem 1.1rem 1.3rem}.lbody .ctag{color:var(--gold)}
.lbody b{display:block;font:600 1.3rem/1.2 var(--serif)}.lbody q{display:block;margin-top:.6rem;color:var(--muted);font-size:.92rem;quotes:"“" "”"}
.more{text-align:center;margin:2.6rem 0 0}
@media(max-width:560px){.lgrid{grid-template-columns:1fr 1fr;gap:.8rem}.lbody{padding:.1rem .8rem 1rem}.lbody b{font-size:1.05rem}.lbody q{display:none}.limg{aspect-ratio:1/1.05}}
/* quick answers */
.answers{padding:clamp(3rem,7vw,6rem) clamp(1.1rem,5vw,4.5rem);max-width:1100px;margin:0 auto}
.answers .big{margin-bottom:2rem}.qa details{border-bottom:1px solid var(--line)}
.qa summary{cursor:pointer;list-style:none;padding:1.15rem 2.5rem 1.15rem 0;position:relative;font:600 clamp(1.15rem,2.2vw,1.45rem)/1.3 var(--serif)}
.qa summary::-webkit-details-marker{display:none}.qa summary:after{content:"+";position:absolute;right:.3rem;top:1rem;color:var(--hi);font:400 1.6rem/1 var(--sans);transition:transform .3s}
.qa details[open] summary:after{transform:rotate(45deg)}.qa details p{margin:0 0 1.3rem;color:#c9c3b5}.qa a{color:var(--hi)}
.upd{color:#8a91a0;font-size:.82rem;margin-top:1.4rem}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,1fr);border-block:1px solid var(--line)}
.stats div{padding:2.2rem 1rem;text-align:center;border-right:1px solid var(--line)}.stats div:last-child{border:0}
.stats b{display:block;font:400 clamp(2.4rem,5vw,3.8rem)/1 var(--cond);color:var(--hi)}.stats span{font-size:.78rem;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
@media(max-width:640px){.stats{grid-template-columns:1fr 1fr}.stats div:nth-child(2){border-right:0}.stats div:nth-child(-n+2){border-bottom:1px solid var(--line)}}
/* footer */
.foot{padding:clamp(5rem,11vw,9rem) clamp(1.1rem,5vw,4.5rem) 2.5rem;text-align:center;background:radial-gradient(80% 70% at 50% 100%,rgba(212,175,55,.16),transparent 70%)}
.foot .big{position:relative;display:inline-block;margin-bottom:2.2rem}.foot .s2{position:static;display:block;transform:rotate(-4deg);margin-top:-.15em;font-size:clamp(3rem,9vw,7rem)}
.foot .ctas{justify-content:center}.fine{margin-top:3.5rem;color:#8a91a0;font-size:.82rem}.fine a{color:#c9cfd9}
/* reveal */
.js .rv{opacity:0;transform:translateY(28px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}.js .rv.in{opacity:1;transform:none}
.js .hcopy>*{opacity:0;transform:translateY(24px);animation:up 1s cubic-bezier(.2,.7,.2,1) forwards}.js .hcopy>*:nth-child(2){animation-delay:.15s}.js .hcopy>*:nth-child(3){animation-delay:.3s}.js .hcopy>*:nth-child(4){animation-delay:.45s}
.js .script{opacity:0;animation:ink 1.4s .7s ease forwards}
@keyframes up{to{opacity:1;transform:none}}@keyframes ink{from{opacity:0;clip-path:inset(0 100% 0 0)}to{opacity:1;clip-path:inset(0 0 0 0)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.js .rv,.js .hcopy>*,.js .script{opacity:1;transform:none}.slide img{transform:none}}
"""

JS = r"""(function(){
document.documentElement.classList.add('js');
var nav=document.getElementById('nav');addEventListener('scroll',function(){nav.classList.toggle('solid',scrollY>40)},{passive:true});
// hero slideshow
var S=[].slice.call(document.querySelectorAll('.slide')),B=[].slice.call(document.querySelectorAll('.bar')),i=0,T,DUR=7000,now=document.getElementById('now'),nowT=document.getElementById('nowT');
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(n){S[i].classList.remove('on');i=(n+S.length)%S.length;S[i].classList.add('on');
 S[i].querySelector('img').loading='eager';var nx=S[(i+1)%S.length].querySelector('img');nx.loading='eager';
 B.forEach(function(b,k){b.classList.toggle('done',k<i);b.classList.remove('run')});void B[i].offsetWidth;B[i].style.setProperty('--dur',DUR+'ms');B[i].classList.add('run');
 now.href=HERO[i].u;nowT.textContent=HERO[i].t;clearTimeout(T);if(!still)T=setTimeout(function(){go(i+1)},DUR)}
B.forEach(function(b,k){b.addEventListener('click',function(){go(k)})});
var x0=null,h=document.querySelector('.hero');h.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
h.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)go(i+(dx<0?1:-1));x0=null});
document.addEventListener('visibilitychange',function(){if(document.hidden)clearTimeout(T);else go(i)});
go(0);
// carousel arrows
var car=document.getElementById('car');function step(d){var c=car.querySelector('.ccard');car.scrollBy({left:d*(c.offsetWidth+19)*(innerWidth>760?2:1),behavior:'smooth'})}
document.getElementById('prev').onclick=function(){step(-1)};document.getElementById('next').onclick=function(){step(1)};
// rotating rules
var R=[].slice.call(document.querySelectorAll('.rq')),r=0;if(R.length>1&&!still)setInterval(function(){R[r].classList.remove('on');r=(r+1)%R.length;R[r].classList.add('on')},4200);
// library tabs
var tabs=[].slice.call(document.querySelectorAll('.tab')),cards=[].slice.call(document.querySelectorAll('.lcard'));
tabs.forEach(function(t){t.addEventListener('click',function(){tabs.forEach(function(x){x.setAttribute('aria-pressed',x===t)});var f=t.dataset.f;
 cards.forEach(function(c){c.classList.toggle('hide',f!=='all'&&c.dataset.cat!==f)})})});
// reveal on scroll
var els=document.querySelectorAll('.thead,.ccard,.lcard,.ruleband .kick,.stats div,.foot .big,.foot .ctas,.lhead');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
 [].forEach.call(els,function(el,k){el.classList.add('rv');el.style.setProperty('--d',(k%4)*0.08+'s');io.observe(el)})}
})();"""
