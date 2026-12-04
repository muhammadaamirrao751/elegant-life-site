"""Build index.html from template/index.template.html + data/pins.json."""
import json, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = [("beauty", "Beauty"), ("fashion", "Fashion"), ("home", "Home")]

def guide_html(p):
    return f'''          <a class="guide fadein" data-cat="{p["cat"]}" href="{html.escape(p["href"])}" target="_blank" rel="noopener">
            <div class="gimg"><img src="{p["image"]}" alt="{html.escape(p["alt"])}" loading="lazy" /><span class="glare" aria-hidden="true"></span><span class="live">Live pin</span><span class="view" aria-hidden="true">View full size</span></div>
            <div class="gbody">
              <span class="gtag">{html.escape(p["tag"])}</span>
              <h3>{html.escape(p["title"])}</h3>
              <p class="gmeta">{p["meta_html"]}</p>
            </div>
          </a>'''

def build():
    t = open(os.path.join(ROOT, "template/index.template.html"), encoding="utf-8").read()
    pins = json.load(open(os.path.join(ROOT, "data/pins.json")))["featured"]
    chips = ['          <button class="chip" data-f="all" aria-pressed="true">All<span>%d</span></button>' % len(pins)]
    for key, label in CATS:
        n = sum(1 for p in pins if p["cat"] == key)
        if n: chips.append(f'          <button class="chip" data-f="{key}" aria-pressed="false">{label}<span>{n}</span></button>')
    block = ('        <div class="chips" role="group" aria-label="Filter guides">\n' + "\n".join(chips) + "\n        </div>\n"
             '        <div class="guides">\n' + "\n".join(guide_html(p) for p in pins) + "\n        </div>")
    out = t.replace("<!--GUIDES-->", block, 1)
    out = out.replace("__ITEMS__", json.dumps([p["items"] for p in pins]), 1)
    out = out.replace("__PLATES__", json.dumps([p["plate"] for p in pins]), 1)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
    return out

if __name__ == "__main__":
    print(len(build()) // 1024, "KB")
