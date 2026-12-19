"""Home calculators page (/calculators/): rug, curtain, paint and wallpaper. All maths runs in the browser."""
import html, os

import guides
import toolbox

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AWIN = "https://www.awin1.com/cread.php?awinaffid=3177781&awinmid="
ART = AWIN + "130331&ued=https://cozyspiritstudio.com/collections/prints-posters"
LINEN = AWIN + "79814&ued=https://sleepzonelife.com/collections/linen-lea"
COTTON = AWIN + "79814&ued=https://sleepzonelife.com/collections/cotton-nest"

TABS = [("rug", "Rug size"), ("curtain", "Curtain size"), ("paint", "Paint"), ("wallpaper", "Wallpaper")]

# name, label, kind (len = metres/feet, small = cm/inches, num), metric default, imperial default
FIELDS = {
    "rug": [("room", "Rug is for", [("living", "Living room"), ("dining", "Under a dining table"), ("bed", "Under a bed")]),
            ("l", "Room length", "len", 4.5, 15), ("w", "Room width", "len", 3.5, 12),
            ("fl", "Table or bed length", "small", 180, 72), ("fw", "Table or bed width", "small", 100, 40)],
    "curtain": [("win", "Window width", "small", 150, 60),
                ("drop", "Rod to floor (or sill)", "small", 230, 90),
                ("ext", "Rod past window, each side", "small", 20, 8),
                ("panel", "Width of one curtain panel", "small", 140, 52),
                ("full", "Fullness", [("2", "Full (2×)"), ("1.5", "Relaxed (1.5×)"), ("2.5", "Luxurious (2.5×)")]),
                ("finish", "Hem style", [("float", "Just above the end point"), ("touch", "Touching"), ("puddle", "Soft puddle")])],
    "paint": [("l", "Room length", "len", 4, 13), ("w", "Room width", "len", 3, 10), ("h", "Wall height", "len", 2.4, 8),
              ("doors", "Doors", "num", 1, 1), ("windows", "Windows", "num", 1, 1), ("coats", "Coats", "num", 2, 2),
              ("cover", "Coverage on the tin", "cover", 12, 350),
              ("ceil", "Ceiling", [("no", "Walls only"), ("yes", "Walls and ceiling")])],
    "wallpaper": [("wall", "Total wall width to cover", "len", 4, 13), ("h", "Wall height", "len", 2.4, 8),
                  ("rw", "Roll width", "small", 53, 20.5), ("rl", "Roll length", "len", 10, 33),
                  ("rep", "Pattern repeat (0 if plain)", "small", 0, 0)],
}

SHOP = {
    "rug": ("Finish the room", [("Prints and posters", ART), ("Linen bedding", LINEN)]),
    "curtain": ("Soft layers to go with your curtains", [("Linen bedding", LINEN), ("Cotton bedding", COTTON)]),
    "paint": ("Something for the freshly painted wall", [("Prints and posters", ART)]),
    "wallpaper": ("Finish the room", [("Prints and posters", ART), ("Cotton bedding", COTTON)]),
}

EXPLAIN = [
    ("rug", "What size rug do I need?",
     ["In a living room, leave a border of bare floor of about 20 to 45 cm (8 to 18 in), and let at least the front legs of the sofa sit on the rug.",
      "Under a dining table, allow about 60 cm (24 in) past every edge, so chairs stay on the rug when pulled out.",
      "Under a bed, aim for about 45 cm (18 in) of rug on each side. A rug can start about a third of the way down the bed."]),
    ("curtain", "How wide and long should curtains be?",
     ["Hang the rod 15 to 30 cm (6 to 12 in) past each side of the window, so open curtains do not block the light.",
      "The total curtain width is usually 1.5 to 2.5 times the rod width. This is called fullness.",
      "Measure the drop from where the curtain will hang (rod or rings) to the floor or sill. Check how your curtain attaches before you order."]),
    ("paint", "How much paint do I need?",
     ["Wall area is the room perimeter times the height, minus doors and windows. This tool allows about 1.9 m² (21 sq ft) per door and 1.5 m² (15 sq ft) per window.",
      "Multiply by the number of coats, then divide by the coverage printed on your tin. A 10% spare is added for touch-ups.",
      "Bare plaster, rough surfaces and strong colour changes can need more paint or a primer."]),
    ("wallpaper", "How many rolls of wallpaper do I need?",
     ["Wallpaper is hung in full-height strips, so rolls are counted by strips, not by area.",
      "A pattern repeat makes each strip longer so the pattern lines up. This tool assumes a straight match; a drop match can need more.",
      "Doors and windows are not subtracted. Buy all rolls from the same batch, and consider one spare."]),
]

ICONS = {"rug": '<rect x="4" y="6" width="16" height="12"/><path d="M7 6V3M12 6V3M17 6V3M7 21v-3M12 21v-3M17 21v-3"/>',
         "curtain": '<path d="M3 4h18M5 4v16c4-3 5-9 5-16M19 4v16c-4-3-5-9-5-16"/>',
         "paint": '<rect x="4" y="3" width="14" height="6" rx="1"/><path d="M18 6h2v6h-8v3M10 15h4v6h-4z"/>',
         "wallpaper": '<path d="M6 4h12v16H6zM10 4v16M14 4v16"/>'}

STYLE = """<style>
.tabs{display:flex;flex-wrap:wrap;gap:.5rem;margin:1.2rem 0}.tabs button,.units button{min-height:44px;padding:.5rem 1.1rem;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--ink);font:600 .95rem Archivo,sans-serif;cursor:pointer}
.tabs button[aria-selected=true],.units button[aria-pressed=true]{background:var(--gold);border-color:var(--gold);color:#141005}
.units{display:flex;gap:.5rem}.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:1.2rem;margin-top:1rem}.panel[hidden]{display:none}
.fields{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:.9rem}.fields label{display:flex;flex-direction:column;justify-content:flex-end;gap:.3rem;font-size:.85rem;color:var(--muted)}.fields label[hidden]{display:none}
.fields input,.fields select{width:100%;min-height:46px;padding:.5rem .7rem;border-radius:10px;border:1px solid var(--line);background:#fff;color:var(--ink);font:16px Archivo,sans-serif}
.out{margin-top:1.2rem;padding:1rem 1.2rem;border-left:3px solid var(--gold);background:rgba(212,175,55,.09);border-radius:0 10px 10px 0}.out strong{display:block;font:600 1.7rem/1.25 "Cormorant Garamond",serif;color:var(--gold-hi)}
.result{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:1rem;align-items:stretch;margin-top:1.2rem}.result .out{margin:0;display:flex;flex-direction:column;justify-content:center}
.draw{margin:0;padding:.8rem;border:1px solid var(--line);border-radius:12px;background:radial-gradient(120% 100% at 50% 0,#fff,#f1ebdd);display:flex;align-items:center;justify-content:center}.draw svg{width:100%;height:auto;max-height:230px}
.draw svg *{transition:all .5s cubic-bezier(.2,.7,.2,1)}@media(max-width:700px){.result{grid-template-columns:1fr}}@media(prefers-reduced-motion:reduce){.draw svg *{transition:none}}
.copy{margin-top:.7rem;min-height:44px;padding:.4rem 1rem;border-radius:999px;border:1px solid var(--gold);background:none;color:var(--gold-hi);font:600 .85rem Archivo,sans-serif;cursor:pointer}
.panel{box-shadow:0 30px 60px -35px rgba(212,175,55,.35)}.tabs button svg{width:20px;height:20px;vertical-align:-5px;margin-right:.45rem;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
</style>"""

SCRIPT = r"""<script>(function(){
var metric=true,$=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var RUGS={m:[[120,170],[160,230],[200,290],[240,330],[300,400]],i:[[60,96],[72,108],[96,120],[108,144],[120,168]]};
function rugName(r){return metric?r[0]+" × "+r[1]+" cm":(r[0]/12)+" × "+(r[1]/12)+" ft"}
function size(v){return metric?Math.round(v)+" cm":Math.round(v)+" in"}
var CALC={
rug:function(v){
  var k=metric?100:12,L=Math.max(v.l,v.w)*k,W=Math.min(v.l,v.w)*k,list=RUGS[metric?"m":"i"];
  if(v.room=="living"){var gap=metric?20:8,fit=list.filter(function(r){return r[0]<=W-2*gap&&r[1]<=L-2*gap});
    if(!fit.length)return["Choose a small accent rug","This room is smaller than the standard sizes allow with a bare border."];
    return[rugName(fit[fit.length-1]),"The largest common size that leaves at least "+size(gap)+" of bare floor on every side.",{L:L,W:W,r:fit[fit.length-1]}]}
  var a=Math.max(v.fl,v.fw),b=Math.min(v.fl,v.fw),needW,needL;
  if(v.room=="dining"){var e=metric?60:24;needL=a+2*e;needW=b+2*e}
  else{var s=metric?45:18,x=v.fw+2*s,y=v.fl*2/3+s;needW=Math.min(x,y);needL=Math.max(x,y)}
  var pick=list.filter(function(r){return r[0]>=needW&&r[1]>=needL})[0];
  var need="You need at least "+size(needW)+" × "+size(needL)+".";
  if(!pick)return["A custom or extra-large rug",need,{L:L,W:W,r:[needW,needL],a:a,b:b,bed:v.room=="bed"}];
  var d={L:L,W:W,r:pick,a:a,b:b,bed:v.room=="bed"};
  if(pick[0]>W||pick[1]>L)return[rugName(pick),need+" Note: this is bigger than your room, so check the space or consider a custom size.",d];
  return[rugName(pick),need,d]},
curtain:function(v){
  var rod=v.win+2*v.ext,total=rod*(+v.full),n=Math.max(2,Math.ceil(total/v.panel-1e-9));if(n%2)n++;
  var adj={float:metric?-1:-0.5,touch:0,puddle:metric?10:4}[v.finish];
  return[n+" panels, "+size(v.drop+adj)+" long","Rod width about "+size(rod)+". Total curtain width needed: "+size(total)+" ("+(n/2)+" per side). If that length is not sold, buy the next size up and hem it.",{n:n,puddle:v.finish=="puddle"}]},
paint:function(v){
  var door=metric?1.9:21,win=metric?1.5:15,area=Math.max(0,2*(v.l+v.w)*v.h-v.doors*door-v.windows*win)+(v.ceil=="yes"?v.l*v.w:0);
  var q=area*v.coats/v.cover*1.1,u=metric?"litres":"gallons";
  var buy=metric?Math.ceil(q):Math.ceil(q*4)/4;
  return[buy+" "+(buy==1?u.slice(0,-1):u),"Area to paint: "+area.toFixed(1)+(metric?" m²":" sq ft")+", "+v.coats+" coat(s), including 10% spare.",{n:Math.ceil(metric?buy:buy*4),unit:metric?"1 litre tins":"quarts"}]},
wallpaper:function(v){
  var k=metric?100:12,trim=metric?10:4,drop=v.h*k+trim;if(v.rep>0)drop=Math.ceil(drop/v.rep)*v.rep;
  var per=Math.floor(v.rl*k/drop),strips=Math.ceil(v.wall*k/v.rw-1e-9);
  if(per<1)return["Roll is too short","One strip needs "+size(drop)+". Choose a longer roll."];
  var rolls=Math.ceil(strips/per);
  return[rolls+(rolls==1?" roll":" rolls"),strips+" strips of "+size(drop)+", with "+per+" strip(s) from each roll.",{strips:strips,rolls:rolls}]}
};
function box(x,y,w,h,fill,extra){return '<rect x="'+x+'" y="'+y+'" width="'+Math.max(0,w)+'" height="'+Math.max(0,h)+'" rx="3" fill="'+fill+'" '+(extra||"")+'/>'}
function label(x,y,t){return '<text x="'+x+'" y="'+y+'" fill="#23211d" font-size="12" text-anchor="middle" font-family="Archivo,sans-serif">'+t+'</text>'}
var DRAW={
rug:function(d){var s=Math.min(270/Math.max(d.L,d.r[1]),150/Math.max(d.W,d.r[0]));function mid(l,w,f,e){return box(150-l*s/2,90-w*s/2,l*s,w*s,f,e)}
  var o=mid(d.L,d.W,"none",'stroke="#6b655c"')+mid(d.r[1],d.r[0],"#8a6d1f",'stroke="#86661c" stroke-width="2"');
  if(d.a)o+=mid(d.bed?Math.max(d.a,d.b):d.a,d.bed?Math.min(d.a,d.b):d.b,"#23211d");
  return[o+label(150,192,"Gold: rug. Outline: room."),"Top view of the rug inside the room"]},
curtain:function(d){var o=box(95,40,110,100,"#1d3350",'stroke="#6b655c"')+box(149,40,2,100,"#6b655c")+box(45,24,210,5,"#86661c"),n=Math.min(d.n,12),half=n/2,w=Math.min(18,66/half),h=d.puddle?150:142;
  for(var i=0;i<half;i++){var c=i%2?"#8a6d1f":"#b8942c";o+=box(50+i*w,29,w-1,h,c)+box(250-(i+1)*w,29,w-1,h,c)}
  return[o+box(30,172,240,2,"#6b655c")+label(150,192,d.n+" panels"),"A window with "+d.n+" curtain panels"]},
paint:function(d){var n=Math.min(d.n,12),o="";for(var i=0;i<n;i++){var x=34+(i%6)*40,y=34+Math.floor(i/6)*70;o+=box(x,y,32,44,"#b8942c")+box(x,y,32,8,"#86661c")+box(x+5,y+18,22,14,"#05070c")}
  return[o+label(150,185,d.n+" × "+d.unit+(d.n>12?" (12 shown)":"")),"Paint tins: "+d.n+" "+d.unit]},
wallpaper:function(d){var n=Math.min(d.strips,24),w=260/n,o="";for(var i=0;i<n;i++)o+=box(20+i*w,20,w-1.5,140,i%2?"#8a6d1f":"#b8942c");
  return[o+label(150,185,d.strips+" strips from "+d.rolls+(d.rolls==1?" roll":" rolls")),"A wall covered in "+d.strips+" strips of wallpaper"]}
};
function run(id){var p=$("#p-"+id),v={},bad=false;
  if(id=="rug")$$("[data-furn]",p).forEach(function(l){l.hidden=$("[name=room]",p).value=="living"});
  $$("input,select",p).forEach(function(e){if(e.tagName=="SELECT"){v[e.name]=e.value;return}
    if(e.closest("label").hidden)return;var n=parseFloat(e.value);
    if(!isFinite(n)||n<0||(n===0&&["doors","windows","rep","ext"].indexOf(e.name)<0))bad=true;v[e.name]=n});
  var r=bad?["Check your numbers","Please fill every box with a number above zero."]:CALC[id](v);
  $(".out strong",p).textContent=r[0];$(".out span",p).textContent=r[1];
  var f=$(".draw",p);f.style.display=r[2]?"":"none";
  if(r[2]){var g=DRAW[id](r[2]);f.innerHTML='<svg viewBox="0 0 300 200" role="img" aria-label="'+g[1]+'">'+g[0]+'</svg>'}}
function units(m){metric=m;
  $$(".units button").forEach(function(b){b.setAttribute("aria-pressed",(b.dataset.u=="m")==m)});
  $$("input[data-m]").forEach(function(e){e.value=m?e.dataset.m:e.dataset.i});
  $$("[data-um]").forEach(function(s){s.textContent=m?s.dataset.um:s.dataset.ui});
  $$(".panel").forEach(function(p){run(p.id.slice(2))})}
function show(id){$$(".tabs button").forEach(function(b){b.setAttribute("aria-selected",b.dataset.t==id)});
  $$(".panel").forEach(function(p){p.hidden=p.id!="p-"+id})}
$$(".tabs button").forEach(function(b){b.onclick=function(){show(b.dataset.t);try{history.replaceState(null,"","#"+b.dataset.t)}catch(e){}}});
$$(".units button").forEach(function(b){b.onclick=function(){units(b.dataset.u=="m")}});
$$(".panel").forEach(function(p){p.oninput=p.onchange=function(){run(p.id.slice(2))}});
$$(".copy").forEach(function(b){b.onclick=function(){var o=$(".out",b.parentNode),t=$("strong",o).textContent+". "+$("span",o).textContent;
  function done(m){b.textContent=m;setTimeout(function(){b.textContent="Copy result"},1800)}
  if(!navigator.clipboard)return done("Copy not available");
  navigator.clipboard.writeText(t).then(function(){done("Copied")},function(){done("Copy not available")})}});
$(".tabs").onkeydown=function(e){var t=$$(".tabs button"),i=t.indexOf(document.activeElement),n={ArrowRight:i+1,ArrowLeft:i-1}[e.key];if(i<0||n===undefined)return;e.preventDefault();var b=t[(n+t.length)%t.length];b.focus();b.click()};
function fromHash(){var h=location.hash.slice(1);if(Object.prototype.hasOwnProperty.call(CALC,h))show(h)}
addEventListener("hashchange",fromHash);units(true);fromHash()})();</script>"""

UNIT = {"len": ("m", "ft"), "small": ("cm", "in"), "cover": ("m² per litre", "sq ft per gallon")}


def field(f):
    name, label = f[0], f[1]
    furn = " data-furn" if name in ("fl", "fw") else ""
    if len(f) == 3:
        opts = "".join(f'<option value="{v}">{t}</option>' for v, t in f[2])
        return f'<label>{label}<select name="{name}">{opts}</select></label>'
    kind, m, i = f[2], f[3], f[4]
    unit = f' (<span data-um="{UNIT[kind][0]}" data-ui="{UNIT[kind][1]}">{UNIT[kind][0]}</span>)' if kind in UNIT else ""
    return (f'<label{furn}><span>{label}{unit}</span><input name="{name}" type="number" inputmode="decimal" min="0" step="any" '
            f'value="{m}" data-m="{m}" data-i="{i}"/></label>')


def panel(i, tid, name):
    head, links = SHOP[tid]
    buttons = "".join(f'<a class="btn" href="{html.escape(u)}" target="_blank" rel="sponsored noopener">{t}</a>' for t, u in links)
    return (f'<section class="panel" id="p-{tid}" role="tabpanel" aria-label="{name}"{" hidden" if i else ""}>'
            f'<div class="fields">{"".join(field(f) for f in FIELDS[tid])}</div>'
            f'<div class="result"><div class="out" aria-live="polite"><strong></strong><span></span></div>'
            f'<figure class="draw"></figure></div><button type="button" class="copy">Copy result</button>'
            f'<div class="shop"><b>{head}</b>'
            f'<p class="muted">Affiliate links: we may earn a commission, at no extra cost to you.</p><div class="shop-links">{buttons}</div></div></section>')


def write(site):
    import article
    guides.SITE = guides.SITE or site
    guides.PINTEREST = guides.PINTEREST or "https://www.pinterest.com/raotraders429/"
    url = f"{site}/calculators/"
    tabs = "".join(f'<button type="button" role="tab" data-t="{t}" aria-selected="{"false" if i else "true"}" aria-controls="p-{t}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[t]}</svg>{n}</button>'
                   for i, (t, n) in enumerate(TABS))
    explain = "".join(f"<h2>{q}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for _, q, ps in EXPLAIN)
    body = (STYLE + '<p class="crumbs"><a href="../">Home</a> › Calculators</p><h1>Free Online Calculators</h1>'
            '<p>Pick any calculator below.</p>' + article.FINDER +
            '<nav class="chips" aria-label="Calculator groups"><a href="#money">Money</a> <a href="#health">Health and fitness</a> <a href="#maths">Maths</a> <a href="#everyday">Everyday</a> <a href="#diy">Home and DIY</a> <a href="#home-tools">Home (rug, curtain, paint)</a></nav>'
            + toolbox.directory(cards=True)
            + '<p>All our free calculators in one place: money, health and fitness, maths and everyday jobs. Every calculator has a full guide, FAQs and buttons to save your result as a picture, text file, CSV or PDF. Your numbers stay on your device.</p>'
            + '<h2 id="home-tools">Home calculators</h2>'
            "<p>Work out your rug size, curtain size, paint and wallpaper before you shop. Free, and your numbers stay on your device.</p>"
            '<div class="units" role="group" aria-label="Units"><button type="button" data-u="m" aria-pressed="true">Metric</button>'
            '<button type="button" data-u="i" aria-pressed="false">Feet and inches</button></div>'
            f'<div class="tabs" role="tablist">{tabs}</div>'
            "<noscript><p>Please turn on JavaScript to use the calculators.</p></noscript>"
            + "".join(panel(i, t, n) for i, (t, n) in enumerate(TABS))
            + explain
            + '<p><a href="../wellness/calorie-calculator.html">Wellness: calorie calculator</a></p>'
            + '<p class="muted">Results are estimates. Check your measurements and the product label before buying.</p>'
            + SCRIPT)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "Elegant Life Home Calculators", "url": url,
           "applicationCategory": "LifestyleApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(ps)}} for _, q, ps in EXPLAIN]}]
    doc = guides.page("Free Calculators: Home, Money, Health & Maths | Elegant Life",
                      "Free online calculators: rug, curtain and paint sizes, mortgage and loans, BMI and due dates, percentages, unit conversion and more.",
                      url, body, ld, prefix="../")
    os.makedirs(os.path.join(ROOT, "calculators"), exist_ok=True)
    open(os.path.join(ROOT, "calculators/index.html"), "w", encoding="utf-8").write(doc)
    toolbox.write(site)
