"""Small HTML helpers shared by the page builders (motion, guides, topics)."""
import html, re


def heading_ids(page):
    """Give every heading an id so each section can be linked to. Scripts are left alone.

    The id is a slug of the heading text, deduplicated within the page. Headings that
    already have an id keep it. Used on the homepage (motion), guide pages, topic pages,
    the library, about and contact pages, so the 6-hour rebuild reproduces the ids.
    """
    seen = set(re.findall(r'\sid="([^"]+)"', page))

    def add(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if re.search(r'\sid=', attrs):
            return m.group(0)
        base = re.sub(r"[^a-z0-9]+", "-", html.unescape(re.sub(r"<[^>]+>", "", inner)).lower()).strip("-")[:60] or "section"
        slug, n = base, 2
        while slug in seen:
            slug = f"{base}-{n}"; n += 1
        seen.add(slug)
        return f'<{tag}{attrs} id="{slug}">{inner}</{tag}>'

    parts = re.split(r"(<script\b.*?</script>)", page, flags=re.S)
    return "".join(p if p.startswith("<script") else re.sub(r"<(h[1-6])\b([^>]*)>(.*?)</\1>", add, p, flags=re.S) for p in parts)
