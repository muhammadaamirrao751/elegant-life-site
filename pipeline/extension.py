"""Builds the Chrome extension "Elegant Life Room Calculator" from the website calculators.

Run: python pipeline/extension.py OUTPUT_FOLDER
No permissions, no tracking, works offline.
"""
import os, re, sys

import calculators as c

CSS = """:root{--bg:#07090f;--panel:#0e111b;--ink:#ede8dc;--muted:#a3aab6;--line:#2a2f3d;--gold:#d4af37;--gold-hi:#f3dd8f}
body{width:420px;margin:0;padding:14px 16px;background:var(--bg);color:var(--ink);font:14px/1.45 Archivo,Arial,sans-serif}
h1{font:600 22px Georgia,serif;color:var(--gold-hi);margin:0 0 8px}a{color:var(--gold-hi)}footer{margin-top:12px;color:var(--muted);font-size:12px}"""
EXTRA = """<style>.tabs{margin:10px 0;gap:6px;flex-wrap:nowrap}.tabs button{padding:6px 9px;font-size:12px}.tabs button svg{display:none}
.units button{min-height:32px;font-size:12px}.panel{box-shadow:none;padding:12px}.fields{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.fields input,.fields select{box-sizing:border-box;min-width:0}.result{grid-template-columns:1fr}.draw svg{max-height:150px}</style>"""


def panel(i, tid, name):
    return (f'<section class="panel" id="p-{tid}" role="tabpanel" aria-label="{name}"{" hidden" if i else ""}>'
            f'<div class="fields">{"".join(c.field(f) for f in c.FIELDS[tid])}</div>'
            '<div class="result"><div class="out" aria-live="polite"><strong></strong><span></span></div>'
            '<figure class="draw"></figure></div><button type="button" class="copy">Copy result</button></section>')


def main(out):
    os.makedirs(os.path.join(out, "icons"), exist_ok=True)
    tabs = "".join(f'<button type="button" role="tab" data-t="{t}" aria-selected="{"false" if i else "true"}">{n}</button>'
                   for i, (t, n) in enumerate(c.TABS))
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Elegant Life Room Calculator</title>'
            f'<style>{CSS}</style>{c.STYLE}{EXTRA}</head><body><h1>Room Calculator</h1>'
            '<div class="units" role="group" aria-label="Units"><button type="button" data-u="m" aria-pressed="true">Metric</button>'
            '<button type="button" data-u="i" aria-pressed="false">Feet and inches</button></div>'
            f'<div class="tabs" role="tablist">{tabs}</div>' + "".join(panel(i, t, n) for i, (t, n) in enumerate(c.TABS))
            + '<footer>Estimates only. Check measurements before buying.<br>'
              '<a href="https://elegantlifeguides.com/calculators/" target="_blank" rel="noopener">How these are worked out</a></footer>'
              '<script src="popup.js"></script></body></html>')
    page = page.replace("Just above the end point", "Just above")  # fits the narrow popup
    script = re.sub(r"^<script>|</script>$", "", c.SCRIPT.strip())
    manifest = """{
  "manifest_version": 3,
  "name": "Elegant Life Room Calculator",
  "version": "1.0.0",
  "description": "Work out rug size, curtain size, paint and wallpaper while you shop. Metric or feet. Works offline.",
  "homepage_url": "https://elegantlifeguides.com/calculators/",
  "action": {"default_popup": "popup.html", "default_title": "Room Calculator"},
  "icons": {"16": "icons/16.png", "48": "icons/48.png", "128": "icons/128.png"}
}
"""
    for name, text in (("popup.html", page), ("popup.js", script), ("manifest.json", manifest)):
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(text)
    from PIL import Image, ImageDraw
    big = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle((0, 0, 511, 511), 110, fill=(7, 9, 15, 255))
    d.rounded_rectangle((96, 140, 416, 372), 18, outline=(243, 221, 143, 255), width=30)
    for x in (176, 256, 336):
        d.line((x, 155, x, 225), fill=(212, 175, 55, 255), width=24)
    for n in (16, 48, 128):
        big.resize((n, n), Image.LANCZOS).save(os.path.join(out, "icons", f"{n}.png"))


if __name__ == "__main__":
    main(sys.argv[1])
