"""Site search: search.html plus assets/search.json, built from the pages already on disk.

Everything runs in the visitor's browser; nothing typed is sent anywhere.
The search page is noindex, as Google asks for internal search results.
"""
import os, re, json, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = (("guides", "Guide"), ("topics", "Topic"), ("calculators", "Calculator"), ("wellness", "Calculator"))


def _read(path):
    if os.name == "nt":  # some file names are longer than Windows allows by default
        path = "\\\\?\\" + os.path.abspath(path)
    with open(path, encoding="utf-8") as f:
        return f.read()


def entries():
    out = []
    for folder, kind in KINDS:
        for path in sorted(glob.glob(os.path.join(ROOT, folder, "*.html"))):
            name = os.path.basename(path)
            if name == "index.html":
                continue
            h = _read(path)
            if re.search(r'<meta name="robots" content="noindex', h):
                continue
            t = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
            if not t:
                continue
            d = re.search(r'<meta name="description" content="([^"]*)"', h)
            out.append({"t": html.unescape(re.sub(r"<[^>]+>", "", t.group(1))).strip(),
                        "d": html.unescape(d.group(1)) if d else "", "u": f"/{folder}/{name}", "k": kind})
    return out


BODY = """<h1>Search Elegant Life</h1>
<p>Find a guide, topic or calculator.</p>
<form role="search" onsubmit="return false"><label for="q" class="k">Search</label>
<input id="q" type="search" autocomplete="off" placeholder="Try: white shirt, bedroom, mortgage" style="width:100%;min-height:52px;margin-top:8px;padding:0 18px;font:inherit;font-size:1.05rem;color:inherit;background:transparent;border:1px solid var(--gold);border-radius:40px"/></form>
<p id="count" aria-live="polite"></p><ul id="hits" style="list-style:none;padding:0"></ul>
<noscript><p>Search needs JavaScript. You can browse <a href="guides/">all guides</a> or <a href="calculators/">all calculators</a>.</p></noscript>
<script>(function(){var q=document.getElementById("q"),ul=document.getElementById("hits"),n=document.getElementById("count"),all=[];
function show(){var w=q.value.toLowerCase().split(/\\s+/).filter(Boolean);ul.textContent="";if(!w.length){n.textContent="";return}
var hits=all.map(function(e){var t=e.t.toLowerCase(),s=t+" "+e.d.toLowerCase(),score=0;for(var i=0;i<w.length;i++){if(s.indexOf(w[i])<0)return null;score+=t.indexOf(w[i])<0?1:3}return[score,e]}).filter(Boolean).sort(function(a,b){return b[0]-a[0]});
n.textContent=hits.length?hits.length+(hits.length==1?" result":" results"):"Nothing found. Try a shorter word.";
hits.slice(0,30).forEach(function(h){var e=h[1],li=document.createElement("li"),a=document.createElement("a"),k=document.createElement("span"),p=document.createElement("p");
li.style.margin="18px 0";k.className="k";k.textContent=e.k;a.href=e.u;a.textContent=e.t;a.style.display="block";a.style.fontSize="1.2rem";p.textContent=e.d;p.style.margin="4px 0";li.append(k,a,p);ul.append(li)})}
q.addEventListener("input",show);fetch("/assets/search.json").then(function(r){return r.json()}).then(function(j){all=j;show()}).catch(function(){n.textContent="Search could not load. Please refresh."});q.focus()})();</script>"""


def write(site):
    import guides
    with open(os.path.join(ROOT, "assets", "search.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(entries(), f, ensure_ascii=False, separators=(",", ":"))
    doc = guides.page("Search | Elegant Life", "Search Elegant Life guides, topics and calculators.",
                      f"{site}/search.html", BODY, [])
    doc = doc.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"', 1)
    with open(os.path.join(ROOT, "search.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
