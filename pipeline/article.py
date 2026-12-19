"""Small parts of a guide page: byline, contents list and share links. No scripts, no tracking."""
import html
import os
import re
from urllib.parse import quote

from htmlutil import heading_ids

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def photo(slug):
    """Path of a real photo for this guide, from a guides/ page, or an empty string."""
    return f"../assets/hero/{slug}.webp" if os.path.exists(os.path.join(ROOT, "assets", "hero", slug + ".webp")) else ""


def byline(updated_long):
    return f'<p class="by">By <a href="../about.html#author" rel="author">Muhammad Aamir Rao</a> · Updated {updated_long}</p>'


def contents(body):
    """Give every section heading its usual id and return (body, contents list)."""
    body = heading_ids(body)
    found = [(k, re.sub(r"<[^>]+>", "", t)) for k, t in
             re.findall(r'<h2[^>]*?id="([^"]+)"[^>]*>(.*?)</h2>', body, flags=re.S)]
    if len(found) < 3:
        return body, ""
    items = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t in found)
    return body, f'<nav class="toc" aria-label="In this guide"><b>In this guide</b><ul>{items}</ul></nav>'


def share(url, title, image):
    u, t, i = (quote(x, safe="") for x in (url, title, image))
    links = (("Pinterest", f"https://www.pinterest.com/pin/create/button/?url={u}&media={i}&description={t}"),
             ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}"),
             ("WhatsApp", f"https://wa.me/?text={t}%20{u}"),
             ("Email", f"mailto:?subject={t}&body={u}"))
    out = "".join(f'<a href="{html.escape(h)}" target="_blank" rel="noopener nofollow">{n}</a>' for n, h in links)
    return f'<p class="share"><span>Share</span>{out}</p>'
