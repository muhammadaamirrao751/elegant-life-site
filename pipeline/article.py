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


# calculator -> (guide, sentence): only where the guide really continues the same job
CALC_GUIDES = {
    "sleep-calculator": ("7-ways-to-style-a-bedroom-for-better-sleep", "Setting up the room too? Read how to style a bedroom for better sleep."),
    "budget-calculator": ("7-smart-swaps-to-look-expensive-on-a-budget", "Spending less on style? See smart swaps to look expensive on a budget."),
    "square-footage-calculator": ("7-living-room-mistakes-that-make-it-look-smaller", "Short on space? Avoid these living room mistakes."),
    "tile-calculator": ("6-small-bathroom-ideas-that-save-space-and-look-luxe", "Tiling a small bathroom? See small bathroom ideas."),
    "road-trip-calculator": ("7-packing-tips-for-a-week-in-europe", "Packing next? Read packing tips for a week away."),
    "time-zone-converter": ("7-things-to-do-before-an-international-trip", "Flying overseas? Check what to do before an international trip."),
}


def calc_guide(slug):
    if slug not in CALC_GUIDES:
        return ""
    guide, text = CALC_GUIDES[slug]
    return f'<p class="rule"><a href="../guides/{guide}.html">{html.escape(text)}</a></p>'


FINDER = """<p class="find"><label for="find-calc">Find a calculator</label>
<input id="find-calc" type="search" placeholder="Type mortgage, BMI, paint..." autocomplete="off"></p>
<p class="muted" id="find-note" aria-live="polite"></p>
<style>.find label{display:block;font-weight:600;margin-bottom:.3rem}.find input{width:100%;max-width:520px;min-height:52px;padding:0 1.1rem;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--ink);font:inherit}.cg[hidden]{display:none}</style>
<script>addEventListener("DOMContentLoaded",function(){var box=document.getElementById("find-calc"),note=document.getElementById("find-note");
box.addEventListener("input",function(){var q=box.value.trim().toLowerCase(),n=0;
document.querySelectorAll(".cgrid").forEach(function(grid){var shown=0;
grid.querySelectorAll(".cg").forEach(function(c){var ok=c.textContent.toLowerCase().indexOf(q)>-1;c.hidden=!ok;if(ok)shown++});
grid.hidden=!shown;if(grid.previousElementSibling)grid.previousElementSibling.hidden=!shown;n+=shown});
note.textContent=q?(n?n+(n==1?" calculator":" calculators")+" found":"Nothing found. Try another word."):""})});</script>"""
