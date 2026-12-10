"""Longer guide text sent in by an assistant: one JSON file per guide in inbox/.

Only plain text for home and fashion guides is accepted. Anything else is ignored
and shown on the status page. See muse/inbox-instructions.md.
"""
import datetime, glob, hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "data/inbox.json")
BANNED = re.compile(r"https?:|www\.|<|>|@|\$|%|\b(price|cheapest|free|coupon|discount|promo|code|guarantee[ds]?|"
                    r"cure[sd]?|treats?|doctor|medical|pregnan\w*|i tested|we tested|i tried|we tried|in my experience)\b", re.I)


def _guides():
    return {g["slug"]: g for g in json.load(open(os.path.join(ROOT, "data/guides.json"), encoding="utf-8")).values()}


def _problem(slug, x, guides):
    if slug not in guides:
        return "no guide with this name"
    if guides[slug]["cat"] not in ("home", "fashion"):
        return "only home and fashion guides are accepted"
    try:
        assert set(x) == {"sections", "faq", "related"}
        assert 2 <= len(x["sections"]) <= 3 and 2 <= len(x["faq"]) <= 4 and 2 <= len(x["related"]) <= 3
        texts = []
        for heading, paragraphs in x["sections"]:
            assert 1 <= len(paragraphs) <= 3
            texts += [heading] + list(paragraphs)
        for q, a in x["faq"]:
            texts += [q, a]
        assert all(isinstance(t, str) and t.strip() for t in texts)
    except Exception:
        return "wrong file layout"
    if any(s not in guides or s == slug for s in x["related"]):
        return "a related guide does not exist"
    words = len(" ".join(texts).split())
    if not 200 <= words <= 700:
        return f"{words} words, needs 200 to 700"
    found = next((m.group(0) for t in texts for m in [BANNED.search(t)] if m), None)
    return f"not allowed: {found!r}" if found else ""


def load():
    """Returns (accepted {slug: content}, rejected [(file, reason)])."""
    guides, good, bad = _guides(), {}, []
    for path in sorted(glob.glob(os.path.join(ROOT, "inbox/*.json"))):
        name = os.path.basename(path)
        try:
            x = json.load(open(path, encoding="utf-8"))
        except ValueError:
            bad.append((name, "not valid JSON")); continue
        why = _problem(name[:-5], x, guides)
        if why:
            bad.append((name, why))
        else:
            good[name[:-5]] = x
    return good, bad


def changed():
    """True when accepted content differs from last time. Marks those guides as updated today."""
    good, _ = load()
    new = {s: hashlib.sha1(json.dumps(x, sort_keys=True).encode()).hexdigest()[:12] for s, x in good.items()}
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if new == old:
        return False
    path = os.path.join(ROOT, "data/guides.json")
    store = json.load(open(path, encoding="utf-8"))
    for g in store.values():
        if g["slug"] in new and old.get(g["slug"]) != new[g["slug"]]:
            g["updated"] = datetime.date.today().isoformat()
    json.dump(store, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(new, open(STATE, "w"), indent=1, sort_keys=True)
    return True
