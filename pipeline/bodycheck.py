"""Front-page "Calculators" section: the BMI tool, with every other calculator folded under it.

Numbers are handed to the calculator through sessionStorage, never through the web address,
so analytics does not see them.
"""
import html

import toolbox
from orb import CSS as ORB_CSS, SCRIPT as ORB_SCRIPT


def _cards():
    """Every calculator as a card, grouped. BMI points at the tool below."""
    out = []
    for key, name, items in toolbox.GROUPS:
        links = [("#bodycheck" if x[0] == "bmi-calculator" else f"calculators/{x[0]}.html", x[1]) for x in items]
        if key == "health":
            links.insert(1, ("wellness/calorie-calculator.html", "Calorie Calculator"))
        out.append((name, links))
    out.append(("Home calculators", [("calculators/#home-tools", n) for n in
                ("Rug Size Calculator", "Curtain Calculator", "Paint Calculator", "Wallpaper Calculator")]))
    return "".join(f'<h3>{html.escape(n)}</h3><div class="fc-grid">'
                   + "".join(f'<a href="{u}">{html.escape(t)}</a>' for u, t in links) + "</div>" for n, links in out)


CARDS = """<details class="fc-wrap" id="all-calculators"><summary>All calculators</summary>
<p class="lead">Money, health, maths, everyday and home. Pick one.</p>
""" + _cards() + """
</details>"""

BLOCK = ORB_CSS + """<style>
#calculators h3{font:600 1.7rem "Cormorant Garamond",Georgia,serif;color:#f6e2a4;text-align:left;margin:34px 0 12px;border-bottom:1px solid rgba(231,196,120,.28);padding-bottom:8px}
.fc-wrap{max-width:1150px;margin:34px auto 0}
.fc-wrap summary{display:inline-flex;align-items:center;gap:10px;min-height:56px;padding:0 28px;border:1px solid rgba(231,196,120,.5);border-radius:50px;color:#f6e2a4;font:600 .95rem Inter,sans-serif;cursor:pointer;list-style:none}
.fc-wrap summary::-webkit-details-marker{display:none}
.fc-wrap summary::after{content:"+";font-size:1.3rem}
.fc-wrap[open] summary::after{content:"−"}
.fc-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}
@media (max-width:520px){.fc-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.fc-grid a{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:62px;padding:10px 14px;border:1px solid rgba(231,196,120,.3);border-radius:14px;background:linear-gradient(160deg,rgba(255,255,255,.08),rgba(255,255,255,.015));color:#f8f1e2;text-decoration:none;text-align:left;font-size:.92rem;line-height:1.25;transition:border-color .2s,transform .2s}
.fc-grid a::after{content:"→";color:#e6bb55}
@media (hover:hover){.fc-grid a:hover{border-color:#e6bb55;transform:translateY(-2px)}}
.fc-grid a:focus-visible{outline:2px solid #f6e2a4;outline-offset:2px}
#calculators{scroll-margin-top:0}
#bodycheck{position:relative;padding:150px 5vw 8vh;scroll-margin-top:0;overflow:hidden;background:radial-gradient(80% 60% at 50% 34%,rgba(232,176,70,.22),transparent 70%),linear-gradient(180deg,#0a0810,#120c14 55%,#0a0810);color:#f8f1e2;text-align:center;border-bottom:1px solid var(--line)}
#bodycheck h2{font-size:clamp(2.6rem,10vw,6rem);margin:10px 0 6px}
#bodycheck .lead{color:#d9cfbc;max-width:44ch;margin:0 auto}
#bodycheck .bc-sub{border:0;text-align:center;margin:0}
.bc-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4vw;max-width:1000px;margin:3vh auto 0;align-items:center}
@media (max-width:800px){.bc-grid{grid-template-columns:minmax(0,1fr);gap:8px}}
.bc-panel{border:1px solid rgba(231,196,120,.35);border-radius:24px;padding:20px;background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.02));box-shadow:0 30px 80px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.14);text-align:left}
.bc-units{display:flex;gap:8px;margin-bottom:8px}
.bc-units button{flex:1;min-height:44px;border-radius:40px;border:1px solid rgba(231,196,120,.4);background:none;color:inherit;font:600 .8rem Inter,sans-serif;cursor:pointer}
.bc-units button[aria-pressed=true]{background:linear-gradient(100deg,#d4a847,#f6e2a4);color:#150f05}
.bc-panel label{display:flex;justify-content:space-between;font-size:.9rem;margin-top:12px}
.bc-panel label b{color:#f6e2a4;font-weight:600}
.bc-panel input[type=range]{width:100%;height:44px;accent-color:#e6bb55}
.bc-say{margin:10px 0 14px;min-height:3.2em;font-size:.95rem}
.bc-go{display:flex;justify-content:center;align-items:center;min-height:56px;border-radius:50px;background:linear-gradient(100deg,#d4a847,#fbeab0 50%,#d4a847);background-size:200% 100%;animation:shim 4s linear infinite;color:#150f05;font:600 .95rem Inter,sans-serif;text-align:center;padding:0 18px;box-shadow:0 12px 34px rgba(230,187,85,.35)}
.bc-small{font-size:.75rem;color:#b9ae9a;margin-top:10px;text-align:center}
</style>
<section id="bodycheck" data-shape="1" aria-labelledby="bc-title">
<span id="calculators"></span><div class="eb">Free · private · instant</div>
<h2 class="disp" id="bc-title">Free <span class="scr gold">Calculators</span></h2>
<h3 class="bc-sub">Check your BMI</h3>
<p class="lead">Slide your height and weight. See it move.</p>
<div class="bc-grid">
<div class="orb" id="bc-orb"><canvas aria-hidden="true"></canvas><div class="num"><span>Your BMI</span><b id="bc-bmi">23.9</b><span id="bc-cat">healthy range</span></div></div>
<div class="bc-panel">
<div class="bc-units" role="group" aria-label="Units"><button type="button" data-u="m" aria-pressed="true">cm / kg</button><button type="button" data-u="i" aria-pressed="false">feet / pounds</button></div>
<label for="bc-h">Height <b id="bc-hv"></b></label><input type="range" id="bc-h" min="140" max="210" value="165">
<label for="bc-w">Weight <b id="bc-wv"></b></label><input type="range" id="bc-w" min="40" max="160" value="65">
<p class="bc-say" id="bc-say" aria-live="polite"></p>
<a class="bc-go" href="wellness/calorie-calculator.html">Get my daily calories and protein →</a>
<p class="bc-small">Adults only. A screening number, not medical advice. Your numbers stay on your device.</p>
</div></div>
""" + CARDS + """</section>
""" + ORB_SCRIPT + r"""<script>(function(){
var $=function(i){return document.getElementById(i)},metric=true,cm=165,kg=65,orb=ELOrb($("bc-orb")),LB=.45359237;
function show(){
  var m2=cm*cm/10000,b=Math.round(kg/m2*10)/10,inch=Math.round(cm/2.54);
  $("bc-hv").textContent=metric?Math.round(cm)+" cm":Math.floor(inch/12)+" ft "+(inch%12)+" in";
  $("bc-wv").textContent=metric?Math.round(kg)+" kg":Math.round(kg/LB)+" lb";
  $("bc-bmi").textContent=b.toFixed(1);
  $("bc-cat").textContent=b<18.5?"under range":b<25?"healthy range":b<30?"over range":"obesity range";
  var lo=18.5*m2,hi=24.9*m2;
  $("bc-say").textContent="Healthy weight range for your height: "+(metric?Math.round(lo)+" to "+Math.round(hi)+" kg.":Math.round(lo/LB)+" to "+Math.round(hi/LB)+" lb.");
  orb.set((b-12)/32);
  try{sessionStorage.setItem("elBody",JSON.stringify({m:metric,cm:cm,kg:kg}))}catch(e){}
}
$("bc-h").oninput=function(){cm=metric?+this.value:this.value*2.54;show()};
$("bc-w").oninput=function(){kg=metric?+this.value:this.value*LB;show()};
[].forEach.call(document.querySelectorAll(".bc-units button"),function(btn){btn.onclick=function(){
  metric=btn.dataset.u=="m";
  [].forEach.call(document.querySelectorAll(".bc-units button"),function(x){x.setAttribute("aria-pressed",x===btn)});
  var h=$("bc-h"),w=$("bc-w");
  h.min=metric?140:55;h.max=metric?210:83;h.value=Math.round(metric?cm:cm/2.54);
  w.min=metric?40:88;w.max=metric?160:353;w.value=Math.round(metric?kg:kg/LB);show()}});
show();
})();</script>
"""
