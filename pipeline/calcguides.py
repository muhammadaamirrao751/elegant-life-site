"""Guides for every calculator: keywords, how-to, how to read the result, a worked example, mistakes, FAQ.

Content lives in calcguides_*.py (one list `G` each). Worked examples are NOT typed by hand: calcexamples.py runs
the page's own calculator code on the inputs given in `ex` and saves the answers in calcexamples.json.
"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.join(HERE, "calcexamples.json")


def g(slug, title, desc, kws, intro, steps, read, mistakes, faq, related, ex=None, ex_note="", source=None):
    return dict(slug=slug, title=title, desc=desc, kws=kws, intro=intro, steps=steps, read=read, mistakes=mistakes,
                faq=faq, related=related, ex=ex, ex_note=ex_note, source=source)


def load():
    import calcguides_money, calcguides_health, calcguides_maths, calcguides_everyday
    out = {}
    for mod in (calcguides_money, calcguides_health, calcguides_maths, calcguides_everyday):
        for x in mod.G:
            out[x["slug"]] = x
    return out


def _examples():
    try:
        return json.load(open(EXAMPLES, encoding="utf-8"))
    except OSError:
        return {}


def _p(texts):
    return "".join(f"<p>{t}</p>" for t in texts)


def render(x, names, name, note):
    """Return (guide html, FAQPage json-ld) for one calculator. Text may contain simple inline HTML written by us."""
    e = html.escape
    kw = x["kws"][0]
    h = [f'<section class="guide"><h2>What is a {e(name.lower())}?</h2>{_p(x["intro"])}']
    h.append(f'<h2>How to use the {e(name.lower())}</h2><ol class="how">' + "".join(f"<li>{t}</li>" for t in x["steps"]) + "</ol>")
    h.append(f"<h2>How to read your result</h2>{_p(x['read'])}")
    ex = _examples().get(x["slug"])
    if ex:
        rows = "".join(f"<tr><th scope='row'>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in ex["ins"])
        res = "".join(f"<tr><th scope='row'>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in ex["outs"])
        h.append(f'<h2>Worked example</h2><p>{x["ex_note"]}</p><div class="exwrap"><table class="ex"><caption>You enter</caption>{rows}</table>'
                 f'<table class="ex"><caption>You get</caption>{res}</table></div>'
                 '<p class="muted">These answers were produced by this same calculator, so you can type the numbers in and check.</p>')
    h.append("<h2>Common mistakes to avoid</h2><ul>" + "".join(f"<li>{t}</li>" for t in x["mistakes"]) + "</ul>")
    h.append("<h2>Frequently asked questions</h2>" + "".join(f"<h3>{e(q)}</h3><p>{a}</p>" for q, a in x["faq"]))
    rel = "".join(f'<li><a href="{'../#bodycheck' if r == 'bmi-calculator' else r + '.html'}">{e(names[r])}</a></li>' for r in x["related"] if r in names)
    extra = "".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in x.get("links", []))
    h.append(f'<h2>Related calculators</h2><ul class="list">{rel}{extra}</ul>')
    if x["source"]:
        t, u = x["source"]
        h.append(f'<p class="muted">Further reading: <a href="{u}" target="_blank" rel="noopener">{e(t)}</a></p>')
    h.append(f'<p class="muted">Also searched as: {e(", ".join(x["kws"][1:]))}. Last updated December 2026.</p></section>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in x["faq"]]}
    return "".join(h), ld


def _strip(t):
    import re
    return re.sub(r"<[^>]+>", "", t)
