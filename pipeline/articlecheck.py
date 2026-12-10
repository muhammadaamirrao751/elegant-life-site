"""Quality check for Substack drafts in muse/substack/. Writes muse/substack-report.md."""
import datetime, glob, html, os, re, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "elegantlifeguides.com"
BANNED = ["—", "guarantee", "miracle", "clinically proven", "cure ", "i tested", "we tested", "we tried", "i tried",
          "as an expert", "in my experience", "affiliate", "$", "£"]
SHOPS = ("awin1.com", "tidd.ly", "sovrn.co", "amazon.", "amzn.", "redirectingat.com")
RUN = 12  # this many words in a row counts as copied


def words(text):
    return re.findall(r"[a-z0-9']+", html.unescape(text).lower())


def runs(text):
    w = words(text)
    return {" ".join(w[i:i + RUN]) for i in range(len(w) - RUN + 1)}


def published_text():
    seen = set()
    for f in glob.glob(os.path.join(ROOT, "guides", "*.html")) + glob.glob(os.path.join(ROOT, "topics", "*.html")):
        with open(f, encoding="utf-8") as fh:
            page = re.sub(r"<(script|style)\b.*?</\1>", " ", fh.read(), flags=re.S)
        seen |= runs(re.sub(r"<[^>]+>", " ", page))
    return seen


def status_of(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 ElegantLifeCheck"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def check(text, seen):
    fix, look = [], []
    head = dict(re.findall(r"^(Title|Subtitle|Status): *(.+)$", text, re.M))
    if not 0 < len(head.get("Title", "")) <= 70:
        fix.append("Title missing or over 70 characters")
    if not head.get("Subtitle"):
        fix.append("Subtitle missing")
    if "\n## Sources" not in text:
        fix.append("No Sources section")
    body = re.split(r"\n## Sources", text)[0]
    body = re.sub(r"^(Title|Subtitle|Status|Link):.*$", "", body, flags=re.M)
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)
    count = len(words(plain))
    if not 700 <= count <= 1400:
        fix.append(f"{count} words, needs 700 to 1400")
    low = plain.lower()
    fix += [f"Not allowed: '{b.strip()}'" for b in BANNED if b in low]
    links = set(re.findall(r"\]\((https?://[^)\s]+)\)", text))
    ours = {u for u in links if SITE in u}
    if not 1 <= len(ours) <= 3:
        fix.append(f"{len(ours)} links to our website, needs 1 to 3")
    if not links - ours:
        fix.append("No outside source")
    for url in sorted(links):
        if any(s in url for s in SHOPS):
            fix.append(f"Shop link not allowed: {url}")
            continue
        if SITE in url:
            path = url.split(SITE, 1)[1].split("#")[0].split("?")[0].lstrip("/")
            if path.endswith("/") or not path:
                path += "index.html"
            if not os.path.exists(os.path.join(ROOT, path)):
                fix.append(f"Our page does not exist: {url}")
            continue
        code = status_of(url)
        if code in (404, 410):
            fix.append(f"Broken link: {url}")
        elif code != 200:
            look.append(f"Open this link by hand (answered {code}): {url}")
    copied = runs(plain) & seen
    if copied:
        fix.append(f"Copied wording, for example: '{sorted(copied)[0]}'")
    return fix, look, count


def main():
    seen = published_text()
    lines = ["# Substack article check", "", f"Date: {datetime.date.today().isoformat()}. "
             "PASS means the basic rules are met. A person must still read it before publishing.", ""]
    for f in sorted(glob.glob(os.path.join(ROOT, "muse", "substack", "*.md"))):
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        fix, look, count = check(text, seen)
        seen |= runs(re.split(r"\n## Sources", text)[0])
        status = re.search(r"^Status: *(.+)$", text, re.M)
        lines.append(f"## {'FIX' if fix else 'PASS'}: {os.path.basename(f)} ({count} words, {status.group(1) if status else 'no status'})")
        lines += [f"- {x}" for x in fix + look] + [""]
    out = "\n".join(lines) + "\n"
    with open(os.path.join(ROOT, "muse", "substack-report.md"), "w", encoding="utf-8") as fh:
        fh.write(out)
    print(out)


if __name__ == "__main__":
    main()
