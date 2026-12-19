"""One question, one answer: adds the researched answers in pipeline/rich/*.json
and removes any heading or question that asks the same thing as an earlier one.
"""
import glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
STOP = set("a an and are as at be can do does for from how i in is it my of on or our should that the to what "
           "when where which who why will with without you your make get keep one ones good best really".split())
SAME = {"stay": "last", "longer": "last", "long": "last", "lasting": "last", "all": "", "day": "",
        "stop": "avoid", "prevent": "avoid", "choose": "pick", "buy": "pick", "wash": "clean", "care": "clean",
        "look": "", "need": "", "use": ""}


def words(q):
    out = set()
    for w in re.findall(r"[a-z0-9]+", q.lower()):
        if w in STOP:
            continue
        w = SAME.get(w, w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w)
        if w:
            out.add(w)
    return frozenset(out)


def same(a, b):
    if not a or not b:
        return False
    # "without" questions are different questions from the plain ones.
    return len(a & b) / len(a | b) >= 0.6


def rich():
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, "rich", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            for slug, v in json.load(fh).items():
                x = out.setdefault(slug, {})
                for k, val in v.items():
                    x[k] = x.get(k, []) + val if k in ("qa", "sec") else val
    return out


def key(q):
    return words(q) | ({"without"} if "without" in q.lower() else set())


def apply(extra):
    new = rich()
    for slug in set(extra) | set(new):
        x = extra.get(slug, {})
        seen = [key("how to " + re.sub(r"^\d+ ", "", slug.replace("-", " ")))]
        faq = []
        for q, a in [tuple(i) for i in new.get(slug, {}).get("qa", [])]:
            if not any(same(key(q), s) for s in seen):
                seen.append(key(q))
                faq.append((q, a))
        sections = []
        for h, ps in x.get("sections", []) + new.get(slug, {}).get("sec", []):
            if not any(same(key(h), s) for s in seen):
                seen.append(key(h))
                sections.append((h, ps))
        for q, a in x.get("faq", []):
            if not any(same(key(q), s) for s in seen):
                seen.append(key(q))
                faq.append((q, a))
        extra[slug] = dict(x, sections=sections, faq=faq)
