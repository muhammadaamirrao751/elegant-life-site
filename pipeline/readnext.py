"""Links inside the text of each guide to two related guides, with link words that vary.

Runs at every rebuild, so new guides get links and old ones keep them.
"""
import collections, html, math, re

SPECIAL = {"which-bedroom-colour": "three bedroom colour choices", "which-luxury-kitchen": "our luxury kitchen picks",
           "dark-walls": "a dark, warm and elegant home"}
PROPER = (("christmas", "Christmas"), ("europe", "Europe"), ("vitamin c", "vitamin C"), ("sunday", "Sunday"))
STOP = set("a an the to for of and your you with that make look like which one wins vs how ways steps ideas in on at is it as from every small style perfect details tips rules mistakes things smart better day look looks easy".split())
FIRST = ("You can also read about {}.", "For a next step, see {}.", "If this helped, have a look at {}.")
SECOND = ("Another one worth saving: {}.", "You might also like {}.", "Or try {}.")


def _low(text):
    text = text.lower()
    for a, b in PROPER:
        text = text.replace(a, b)
    return text


def anchors(slug, title):
    """A few natural ways to name one guide."""
    for key, words in SPECIAL.items():
        if slug.startswith(key):
            return [words]
    base = _low(re.split(r"\s+[—–-]\s+|\?", title)[0].strip())
    if " vs " in base:
        left, right = base.split(" vs ", 1)
        if left == "cheap" and right.startswith("expensive "):
            return [base, f"choosing a cheap or expensive {right[10:]}"]
        return [base, f"choosing between {left} and {right}"]
    m = re.match(r"\d+ (ways|steps) to (.+)", base)
    if m:
        return [f"how to {m.group(2)}", f"{m.group(1)} to {m.group(2)}", base]
    rest = re.sub(r"^\d+ ", "", base)
    short = re.split(r" that | for a | for your ", rest)[0]
    return [rest] + ([short] if short != rest and len(short.split()) >= 3 else []) + [base]


GROUPS = ("bedroom bedding bed duvet pillow sheet", "bathroom vanity shower tub", "kitchen dining", "sofa living",
          "hair curly ponytail", "skin skincare serum retinol glow glowing", "lipstick makeup foundation blush mascara brow eyes",
          "nail nails", "bag bags tote handbag clutch crossbody", "pack packing travel trip flight flights holiday")


def _groups(words):
    return {n for n, g in enumerate(GROUPS) if words & set(g.split())}


def build(guides):
    """slug -> paragraph of HTML."""
    words = {g["slug"]: set(g["slug"].split("-")) - STOP - {str(n) for n in range(20)} for g in guides}
    count = collections.Counter(w for s in words.values() for w in s)
    used, out = collections.Counter(), {}
    for i, g in enumerate(guides):
        me = g["slug"]

        def score(o):
            shared = words[me] & words[o["slug"]]
            return sum(math.log(len(guides) / count[w]) for w in shared) + (1 if o["cat"] == g["cat"] else 0) - 0.6 * used[o["slug"]] + 6 * bool(_groups(words[me]) & _groups(words[o["slug"]]))

        picks = sorted((o for o in guides if o["slug"] != me and o["cat"] == g["cat"]), key=score, reverse=True)[:2]
        parts = []
        for n, o in enumerate(picks):
            names = anchors(o["slug"], o["title"])
            words_used = names[used[o["slug"]] % len(names)]
            used[o["slug"]] += 1
            link = f'<a href="{o["slug"]}.html">{html.escape(words_used)}</a>'
            parts.append((FIRST, SECOND)[n][i % 3].format(link))
        out[me] = f'<p class="readnext">{" ".join(parts)}</p>' if parts else ""
    return out
