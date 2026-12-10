"""Elegant Life Wellness: calorie calculator page (/wellness/calorie-calculator.html). All maths runs in the browser."""
import os

import guides
from calculators import STYLE
from orb import CSS as ORB_CSS, SCRIPT as ORB_SCRIPT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = "wellness/calorie-calculator.html"

EXPLAIN = [
    ("How many calories do I need a day?",
     ["This calculator first estimates the energy your body uses at rest (BMR) with the Mifflin-St Jeor equation, using your sex, age, height and weight.",
      "It then multiplies that by an activity level to estimate your total daily energy use, often called TDEE or maintenance calories.",
      "It is an estimate. Your real needs can be higher or lower."]),
    ("What is a calorie deficit?",
     ["A calorie deficit means eating less energy than you use. A gentle deficit of about 250 calories a day, or a steady one of about 500, is shown here.",
      "Weight change is not exact or even, so treat any weekly figure as a rough guide.",
      "This tool will not suggest a loss target below 1200 calories a day for women or 1500 for men, or if your BMI is under 18.5."]),
    ("How much protein do I need?",
     ["A common baseline for a sedentary adult is 0.8 grams per kilogram of body weight a day. Active people often aim for about 1.2 to 2 grams per kilogram.",
      "For a BMI over 30, this tool bases protein on the weight at BMI 30, so the figure does not become very high.",
      "If you have kidney disease or another medical condition, ask your doctor before changing your protein intake."]),
    ("What does BMI mean?",
     ["BMI is your weight in kilograms divided by your height in metres squared. For adults, under 18.5 is called underweight, 18.5 to 24.9 healthy weight, 25 to 29.9 overweight and 30 or more obesity.",
      "BMI is a screening number. It does not measure body fat directly and can mislead for muscular people, older people and some ethnic groups."]),
]

SOURCES = [("National Library of Medicine: Mifflin-St Jeor equation", "https://www.ncbi.nlm.nih.gov/books/NBK278991/table/diet-treatment-obes.table12est/"),
           ("California State University: estimating protein needs", "https://pressbooks.calstate.edu/nutritionandfitness/chapter/7-5-estimating-protein-needs/"),
           ("CDC: adult BMI categories", "https://www.cdc.gov/bmi/adult-calculator/")]

EXTRA = """<style>
.kicker{color:var(--gold);letter-spacing:.2em;text-transform:uppercase;font:600 .75rem Archivo,sans-serif;margin:0}
.check{display:flex;gap:.6rem;align-items:center;min-height:44px;margin-top:.8rem;font-size:.9rem;color:var(--muted)}.check input{width:22px;height:22px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:.7rem;margin-top:1rem}
.cards div{border:1px solid var(--line);border-radius:12px;padding:.8rem;background:#07090f;font-size:.85rem;color:var(--muted)}.cards b{display:block;color:var(--gold-hi);font:600 1.5rem/1.2 "Cormorant Garamond",serif}
.bar3{display:flex;height:16px;border-radius:999px;overflow:hidden;margin:1rem 0 .4rem;background:#07090f}.bar3 i{display:block;transition:width .4s}
table.plan{width:100%;border-collapse:collapse;margin-top:1rem;font-size:.92rem}table.plan th,table.plan td{text-align:left;padding:.55rem .4rem;border-bottom:1px solid var(--line)}
#extra[hidden],#cm[hidden],.ft[hidden]{display:none}
.stage{margin:1rem 0;padding:1rem .5rem 1.2rem;border-radius:24px;border:1px solid var(--line);text-align:center;background:radial-gradient(70% 55% at 50% 42%,rgba(232,176,70,.24),transparent 72%),#07060c;}
.stage .orb{width:min(100%,300px)}.stage p{margin:.2rem auto 0;max-width:40ch;font-size:.9rem}
.save{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 1.6rem;margin-top:.8rem;border:0;border-radius:50px;background:linear-gradient(100deg,#d4a847,#fbeab0,#d4a847);color:#150f05;font:600 .95rem Archivo,sans-serif;cursor:pointer}
.save[hidden]{display:none}
</style>"""

STAGE = """<div class="stage"><div class="orb" id="orb"><canvas aria-hidden="true"></canvas><div class="num"><span id="orbtop">Daily</span><b id="orbnum"></b><span id="orbsub">calories</span></div></div>
<p>Change any number below and watch it move.</p><button type="button" class="save" id="save">Save my result card</button></div>"""

FORM = """<div class="units" role="group" aria-label="Units"><button type="button" data-u="m" aria-pressed="true">Metric</button><button type="button" data-u="i" aria-pressed="false">Pounds and feet</button></div>
<section class="panel" id="calc" aria-label="Calorie calculator">
<div class="fields">
<label>Sex (used by the formula)<select id="sex"><option value="f">Female</option><option value="m">Male</option></select></label>
<label>Age (18 to 80)<input id="age" type="number" inputmode="numeric" value="30"/></label>
<label id="cm">Height (cm)<input id="hcm" type="number" inputmode="decimal" value="165"/></label>
<label class="ft" hidden>Height (feet)<input id="hft" type="number" inputmode="numeric" value="5"/></label>
<label class="ft" hidden>Height (inches)<input id="hin" type="number" inputmode="decimal" value="5"/></label>
<label><span>Weight (<span id="wu">kg</span>)</span><input id="wt" type="number" inputmode="decimal" value="65"/></label>
<label>How active are you?<select id="act"><option value="0">Mostly sitting</option><option value="1">Light: exercise 1 to 3 days a week</option><option value="2" selected>Moderate: 3 to 5 days a week</option><option value="3">Very active: 6 to 7 days a week</option><option value="4">Hard physical job or twice-a-day training</option></select></label>
<label>Goal<select id="goal"><option value="0">Keep my weight</option><option value="-250">Lose gently</option><option value="-500">Lose steadily</option><option value="250">Gain slowly</option></select></label>
</div>
<label class="check"><input type="checkbox" id="preg"/> I am pregnant or breastfeeding</label>
<div class="out" aria-live="polite" style="margin-top:1rem"><strong id="big"></strong><span id="note"></span></div>
<div id="extra">
<div class="cards"><div><b id="tdee"></b>Maintenance (TDEE)</div><div><b id="bmr"></b>At rest (BMR)</div><div><b id="bmi"></b><span id="bmicat"></span></div><div><b id="range"></b>Weight range for BMI 18.5 to 24.9</div></div>
<div class="bar3" role="img" id="bar" aria-label="Macro split"><i style="background:#f3dd8f"></i><i style="background:#8a6d1f"></i><i style="background:#3f6191"></i></div>
<div class="cards"><div><b id="protein"></b>Protein a day (pale gold)</div><div><b id="fat"></b>Fat a day (dark gold)</div><div><b id="carbs"></b>Carbs a day (blue)</div></div>
<table class="plan"><thead><tr><th>Goal</th><th>Calories a day</th><th>Rough weekly change</th></tr></thead><tbody id="plan"></tbody></table>
</div>
<button type="button" class="copy" id="copy">Copy result</button>
</section>"""

SCRIPT = r"""<script>(function(){
var metric=true,$=function(i){return document.getElementById(i)},LB=0.45359237,ACT=[1.2,1.375,1.55,1.725,1.9],PRO=[[0.8,1.0],[1.0,1.2],[1.2,1.5],[1.4,1.8],[1.6,2.0]];
function num(i){return parseFloat($(i).value)}
function cal(v){return Math.round(v/10)*10}
function fmt(v){return cal(v).toLocaleString("en")+" kcal"}
function wt(kg){return metric?Math.round(kg):Math.round(kg/LB)}
var orb=ELOrb($("orb")),shown=0,goalN=0,anim=0,card=null;
function count(){shown+=(goalN-shown)*.14;if(Math.abs(goalN-shown)<4)shown=goalN;$("orbnum").textContent=Math.round(shown).toLocaleString("en");anim=shown===goalN?0:requestAnimationFrame(count)}
function stop(a,b){$("big").textContent=a;$("note").textContent=b;$("extra").hidden=true;card=null;$("save").hidden=true;cancelAnimationFrame(anim);anim=0;shown=goalN=0;$("orbnum").textContent="–";orb.set(.12)}
function run(){
  var age=num("age"),h=metric?num("hcm"):(num("hft")*12+num("hin"))*2.54,w=metric?num("wt"):num("wt")*LB,male=$("sex").value=="m",a=+$("act").value,g=+$("goal").value;
  if(age<18)return stop("For adults only","This calculator is for people aged 18 and over. Please ask a doctor about a young person's needs.");
  if(!(age<=80&&h>=120&&h<=230&&w>=35&&w<=300))return stop("Check your numbers","Use age 18 to 80, height 120 to 230 cm (3 ft 11 in to 7 ft 6 in) and weight 35 to 300 kg (78 to 660 lb).");
  if($("preg").checked)return stop("Please ask your doctor or midwife","Energy needs change in pregnancy and breastfeeding, so this tool does not give targets for them.");
  var bmr=9.99*w+6.25*h-4.92*age+(male?5:-161),tdee=bmr*ACT[a],m2=h*h/10000,bmi=w/m2,floor=male?1500:1200;
  function allowed(d){return d>=0||(bmi>=18.5&&cal(tdee+d)>=floor)}
  var d=allowed(g)?g:0,target=tdee+d;
  $("extra").hidden=false;
  $("big").textContent=fmt(target)+" a day";
  $("note").textContent=d!==g?(bmi<18.5?"A weight-loss target is not shown because your BMI is under 18.5. This is your maintenance estimate. Please talk to a health professional.":"That loss target would be very low, so this shows your maintenance estimate instead. Please talk to a dietitian or doctor."):(d===0?"Estimated calories to keep your current weight.":d<0?"Estimated calories to lose weight at this pace.":"Estimated calories to gain weight slowly.");
  goalN=cal(target);if(!anim)count();orb.set((target-800)/3200);$("save").hidden=false;
  $("tdee").textContent=fmt(tdee);$("bmr").textContent=fmt(bmr);
  var b=Math.round(bmi*10)/10;$("bmi").textContent=b.toFixed(1);
  $("bmicat").textContent="BMI: "+(b<18.5?"underweight range":b<25?"healthy weight range":b<30?"overweight range":"obesity range");
  $("range").textContent=wt(18.5*m2)+" to "+wt(24.9*m2)+(metric?" kg":" lb");
  var pw=Math.min(w,30*m2),lo=PRO[a][0],hi=PRO[a][1];if(d<0){lo=Math.max(lo,1.2);hi=Math.max(hi,1.6)}
  var p=pw*(lo+hi)/2,f=target*0.3/9,c=Math.max(0,(target-p*4-f*9)/4);
  $("protein").textContent=Math.round(pw*lo)+" to "+Math.round(pw*hi)+" g";$("fat").textContent="about "+Math.round(f)+" g";$("carbs").textContent="about "+Math.round(c)+" g";
  card={kcal:cal(target).toLocaleString("en"),rows:[["Maintenance",fmt(tdee)],["Protein",$("protein").textContent],["Fat",$("fat").textContent],["Carbs",$("carbs").textContent]]};
  var bars=$("bar").children,parts=[p*4,f*9,c*4],sum=parts[0]+parts[1]+parts[2];
  parts.forEach(function(x,i){bars[i].style.width=(x/sum*100)+"%"});
  var rows=[["Keep weight",0,"none"],["Lose gently",-250,metric?"about 0.25 kg":"about 0.5 lb"],["Lose steadily",-500,metric?"about 0.5 kg":"about 1 lb"],["Gain slowly",250,metric?"about +0.25 kg":"about +0.5 lb"]];
  $("plan").innerHTML=rows.map(function(r){var ok=allowed(r[1]);return"<tr><td>"+r[0]+"</td><td>"+(ok?fmt(tdee+r[1]):"not suggested")+"</td><td>"+(ok?r[2]:"")+"</td></tr>"}).join("");
}
[].forEach.call(document.querySelectorAll(".units button"),function(btn){btn.onclick=function(){
  var m=btn.dataset.u=="m";if(m==metric)return;
  var w=num("wt");
  if(m){var cm=(num("hft")*12+num("hin"))*2.54;if(cm)$("hcm").value=Math.round(cm);if(w)$("wt").value=Math.round(w*LB)}
  else{var inch=Math.round(num("hcm")/2.54);if(inch){$("hft").value=Math.floor(inch/12);$("hin").value=inch%12}if(w)$("wt").value=Math.round(w/LB)}
  metric=m;
  [].forEach.call(document.querySelectorAll(".units button"),function(x){x.setAttribute("aria-pressed",(x.dataset.u=="m")==m)});
  $("cm").hidden=!m;[].forEach.call(document.querySelectorAll(".ft"),function(x){x.hidden=m});$("wu").textContent=m?"kg":"lb";run()}});
$("calc").oninput=$("calc").onchange=run;
$("copy").onclick=function(){var b=$("copy"),t=$("big").textContent+". "+$("note").textContent;
  function done(m){b.textContent=m;setTimeout(function(){b.textContent="Copy result"},1800)}
  if(!navigator.clipboard)return done("Copy not available");
  navigator.clipboard.writeText(t).then(function(){done("Copied")},function(){done("Copy not available")})};
$("save").onclick=function(){
  if(!card)return;if(orb.draw)orb.draw();
  var k=document.createElement("canvas"),x=k.getContext("2d");k.width=1000;k.height=1500;
  var g=x.createRadialGradient(500,520,60,500,520,900);g.addColorStop(0,"#3a2a10");g.addColorStop(.6,"#0d0a12");g.addColorStop(1,"#06050a");x.fillStyle=g;x.fillRect(0,0,1000,1500);
  x.textAlign="center";x.fillStyle="#f3dd8f";x.font="600 34px sans-serif";x.fillText("MY DAILY CALORIES (ESTIMATE)",500,130);
  if(orb.draw)x.drawImage(orb.canvas,130,170,740,740);
  x.shadowColor="#000";x.shadowBlur=24;x.fillStyle="#fff";x.font="600 170px Georgia,serif";x.fillText(card.kcal,500,590);x.font="600 36px sans-serif";x.fillText("KCAL A DAY",500,660);x.shadowBlur=0;
  card.rows.forEach(function(r,i){var y=990+i*90;x.font="32px sans-serif";x.textAlign="left";x.fillStyle="#bdb3a0";x.fillText(r[0],130,y);x.textAlign="right";x.fillStyle="#fff";x.fillText(r[1],870,y);x.fillStyle="rgba(243,221,143,.25)";x.fillRect(130,y+28,740,2)});
  x.textAlign="center";x.fillStyle="#f3dd8f";x.font="600 36px sans-serif";x.fillText("elegantlifeguides.com",500,1400);x.fillStyle="#8d8576";x.font="24px sans-serif";x.fillText("A general estimate, not medical advice",500,1445);
  var a=document.createElement("a");a.download="my-calorie-card.png";a.href=k.toDataURL("image/png");document.body.appendChild(a);a.click();a.remove()};
try{var s=JSON.parse(sessionStorage.getItem("elBody"));if(s&&s.cm>=120&&s.cm<=230&&s.kg>=35&&s.kg<=300){$("hcm").value=Math.round(s.cm);$("wt").value=Math.round(s.kg);if(s.m===false)document.querySelector('.units button[data-u="i"]').click()}}catch(e){}
run()})();</script>"""


def write(site):
    guides.SITE = guides.SITE or site
    guides.PINTEREST = guides.PINTEREST or "https://www.pinterest.com/raotraders429/"
    url = f"{site}/{PATH}"
    explain = "".join(f"<h2>{q}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for q, ps in EXPLAIN)
    sources = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in SOURCES)
    body = (STYLE + ORB_CSS + EXTRA + '<p class="crumbs"><a href="../">Home</a> › Wellness</p><p class="kicker">Elegant Life Wellness</p>'
            "<h1>Calorie Calculator</h1>"
            "<p>Daily calories, calorie deficit, TDEE, protein, macros and BMI in one place. Free, for adults, and your numbers stay on your device.</p>"
            "<noscript><p>Please turn on JavaScript to use the calculator.</p></noscript>"
            + STAGE + FORM + explain
            + "<h2>Please read</h2><p>This is a general guide for healthy adults, not medical or diet advice. It was made with AI help and has not been reviewed by a doctor or dietitian. "
              "Talk to a health professional before changing your diet, especially if you have a medical condition.</p>"
              "<p>If food, weight or body image is worrying you, support is available. In Australia, call the Butterfly National Helpline on "
              '<a href="tel:1800334673">1800 33 4673</a>.</p>'
            + f"<h2>Sources</h2><ul>{sources}</ul>"
            + '<p><a href="../calculators/">Home calculators: rug, curtain, paint and wallpaper</a></p>'
            + ORB_SCRIPT + SCRIPT)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "Elegant Life Calorie Calculator", "url": url,
           "applicationCategory": "HealthApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(ps)}} for q, ps in EXPLAIN]}]
    doc = guides.page("Calorie Calculator: Deficit, TDEE, Protein & BMI | Elegant Life",
                      "Free calorie calculator for adults: daily calories, calorie deficit, TDEE, protein, macros and BMI. Metric or pounds and feet.",
                      url, body, ld, prefix="../")
    os.makedirs(os.path.join(ROOT, "wellness"), exist_ok=True)
    open(os.path.join(ROOT, PATH), "w", encoding="utf-8").write(doc)
