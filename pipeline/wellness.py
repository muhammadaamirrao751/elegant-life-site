"""Elegant Life Wellness: calorie calculator page (/wellness/calorie-calculator.html). All maths runs in the browser."""
import re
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
    ("Calorie calculator for women",
     ["Choose Female in your details. The Mifflin-St Jeor equation works out women's and men's resting energy a little differently.",
      "Pick Keep my weight to see your estimated maintenance calories, or Lose gently or Lose steadily for a weight loss estimate.",
      "If you are pregnant or breastfeeding, this tool does not give you calorie targets. Please ask your doctor or midwife."]),
    ("Calorie calculator for weight loss",
     ["Your body uses energy even at rest. This is your BMR. Add daily movement and exercise and you get your TDEE, also called maintenance calories.",
      "To lose weight, you eat less than your TDEE. Enter your details, then choose Lose gently (about 250 calories a day less) or Lose steadily (about 500 less).",
      "This calculator is free to use and its figures are estimates. For a plan with a goal date, adults can try the Body Weight Planner from the US National Institutes of Health, linked under Sources."]),
    ("Calorie calculator to gain weight",
     ["Choose Gain slowly in the Goal box. It adds about 250 calories a day to your estimated maintenance, a rough gain of about 0.25 kg or half a pound a week.",
      "Pair it with strength training if your aim is muscle. If you have lost weight without trying or have a medical condition, see a doctor first."]),
    ("How many kilojoules is a calorie?",
     ["One food calorie (kcal) is about 4.184 kilojoules (kJ). Your daily result is shown in both, so you can use whichever your food labels show."]),
    ("What is a calorie deficit?",
     ["A calorie deficit means eating less energy than you use. A gentle deficit of about 250 calories a day, or a steady one of about 500, is shown here.",
      "Weight change is not exact or even, so treat any weekly figure as a rough guide.",
      "This tool will not suggest a loss target below 1200 calories a day for women or 1500 for men, or if your BMI is under 18.5."]),
    ("How do I calculate macros for beginners?",
     ["Macros are protein, carbohydrate and fat. Protein and carbohydrate give about 4 calories a gram, and fat about 9.",
      "Start with your daily calories. Set protein, then fat, and give the rest to carbohydrate. The My calories tab sets fat at about 30 per cent of calories, and the gym chart at about 25.",
      "Australia's reference ranges for adults are 15 to 25 per cent of energy from protein, 20 to 35 from fat and 45 to 65 from carbohydrate. A result from this tool can fall outside these ranges."]),
    ("How much protein do I need?",
     ["A common baseline for a sedentary adult is 0.8 grams per kilogram of body weight a day. Active people often aim for about 1.2 to 2 grams per kilogram.",
      "In Australia, the recommended dietary intake for adults aged 19 to 70 is 0.75 grams per kilogram for women and 0.84 for men. It is higher after 70.",
      "For a BMI over 30, this tool bases protein on the weight at BMI 30, so the figure does not become very high.",
      "If you have kidney disease or another medical condition, ask your doctor before changing your protein intake."]),
    ("How many calories do I need to build muscle?",
     ["Muscle building usually pairs strength training with a small calorie surplus. The gym chart tab adds about 250 calories a day above your estimated maintenance.",
      "A 2019 research review on bodybuilders suggests beginner and intermediate lifters aim to gain about 0.25 to 0.5 per cent of body weight a week, and experienced lifters go slower."]),
    ("How do I make a gym calorie chart?",
     ["Start with your maintenance calories (TDEE). To lose fat, eat below it. To build muscle, eat a little above it, about 250 calories a day. To keep your weight, eat about the same.",
      "Set protein next. Sports nutrition guidance says 1.4 to 2 grams per kilogram a day is enough for most people who exercise. Then set fat, and give the rest to carbs.",
      "Split the day into 3 to 6 meals. The gym chart tab can also move a few more calories to training days while your weekly average stays the same.",
      "Check your progress over two to three weeks and adjust slowly."]),
    ("What does BMI mean?",
     ["BMI is your weight in kilograms divided by your height in metres squared. For adults, under 18.5 is called underweight, 18.5 to 24.9 healthy weight, 25 to 29.9 overweight and 30 or more obesity.",
      "BMI is a screening number. It does not measure body fat directly and can mislead for muscular people, older people and some ethnic groups."]),
]

SOURCES = [("National Library of Medicine: Mifflin-St Jeor equation", "https://www.ncbi.nlm.nih.gov/books/NBK278991/table/diet-treatment-obes.table12est/"),
           ("California State University: estimating protein needs", "https://pressbooks.calstate.edu/nutritionandfitness/chapter/7-5-estimating-protein-needs/"),
           ("International Society of Sports Nutrition: protein and exercise", "https://pubmed.ncbi.nlm.nih.gov/28642676/"),
           ("CDC: adult BMI categories", "https://www.cdc.gov/bmi/adult-calculator/"),
           ("National Institutes of Health (NIDDK): Body Weight Planner", "https://www.niddk.nih.gov/bwp"),
           ("Australian Government and NHMRC: protein reference values", "https://www.eatforhealth.gov.au/nutrient-reference-values/nutrients/protein"),
           ("Iraki and others, 2019: nutrition for bodybuilders in the off-season", "https://pubmed.ncbi.nlm.nih.gov/31247944/"),
           ("Australian Government and NHMRC: macronutrient ranges", "https://www.eatforhealth.gov.au/nutrient-reference-values/chronic-disease/summary")]

EXTRA = """<style>
.kicker{color:var(--gold);letter-spacing:.2em;text-transform:uppercase;font:600 .75rem Archivo,sans-serif;margin:0}
.check{display:flex;gap:.6rem;align-items:center;min-height:44px;margin-top:.8rem;font-size:.9rem;color:var(--muted)}.check input{width:22px;height:22px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:.7rem;margin-top:1rem}
.cards div{border:1px solid var(--line);border-radius:12px;padding:.8rem;background:#07090f;font-size:.85rem;color:var(--muted)}.cards b{display:block;color:var(--gold-hi);font:600 1.5rem/1.2 "Cormorant Garamond",serif}
.bar3{display:flex;height:16px;border-radius:999px;overflow:hidden;margin:1rem 0 .4rem;background:#07090f}.bar3 i{display:block;transition:width .4s}
table.plan{width:100%;border-collapse:collapse;margin-top:1rem;font-size:.92rem}table.plan th,table.plan td{text-align:left;padding:.55rem .4rem;border-bottom:1px solid var(--line)}
#extra[hidden],#cm[hidden],.ft[hidden]{display:none}
#kj{display:block;margin-bottom:.4rem;font-weight:600}
.stage{margin:1rem 0;padding:1rem .5rem 1.2rem;border-radius:24px;border:1px solid var(--line);text-align:center;background:radial-gradient(70% 55% at 50% 42%,rgba(232,176,70,.24),transparent 72%),#07060c;}
.stage .orb{width:min(100%,260px)}.stage p{margin:.2rem auto 0;max-width:40ch;font-size:.9rem}
.save{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 1.6rem;margin-top:.8rem;border:0;border-radius:50px;background:linear-gradient(100deg,#d4a847,#fbeab0,#d4a847);color:#150f05;font:600 .95rem Archivo,sans-serif;cursor:pointer}
.save[hidden],#gym[hidden],#tab-cal[hidden]{display:none}
.tabs{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px;margin:1rem 0;border:1px solid var(--line);border-radius:50px;background:#0b0d15}
.tabs button{min-height:48px;border:0;border-radius:50px;background:none;color:var(--muted);font:600 .95rem Archivo,sans-serif;cursor:pointer}
.tabs button[aria-selected=true]{background:linear-gradient(100deg,#d4a847,#fbeab0,#d4a847);color:#150f05}
.step{display:flex;align-items:center;gap:.6rem;margin:1.4rem 0 .6rem;font:600 1rem Archivo,sans-serif;color:#f3dd8f}
.step i{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;border:1px solid #d4a847;font-style:normal}
#calc .fields{grid-template-columns:1fr 1fr}#calc .wide{grid-column:1/-1}
.quick{display:grid;grid-template-columns:repeat(3,1fr);gap:.5rem;margin:.8rem 0}
.quick div{border:1px solid var(--line);border-radius:14px;padding:.6rem .2rem;font-size:.75rem;color:var(--muted)}.quick b{display:block;color:#fff;font-size:1.05rem}
.pick{margin:.9rem 0}.pick span{display:block;font-size:.85rem;color:var(--muted);margin-bottom:.35rem}
.pick div{display:flex;gap:6px}.pick button{flex:1;min-height:48px;padding:0 .3rem;border-radius:14px;border:1px solid var(--line);background:#07090f;color:inherit;font:600 .9rem Archivo,sans-serif;cursor:pointer}
.pick button[aria-pressed=true]{border-color:#f3dd8f;background:rgba(212,168,71,.22);color:#fbeab0}
.days{display:grid;grid-template-columns:1fr 1fr;gap:.6rem;margin:1rem 0}@media (max-width:340px){.days{grid-template-columns:1fr}}
.day{border:1px solid var(--line);border-radius:18px;padding:.9rem .8rem;background:linear-gradient(170deg,rgba(212,168,71,.2),#07090f 55%)}
.day h3{margin:0;font:600 .8rem Archivo,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#f3dd8f}
.day strong{display:block;font:600 2.3rem/1.1 "Cormorant Garamond",Georgia,serif;font-variant-numeric:lining-nums;color:#fff}.day small{color:var(--muted)}
.day dl{margin:.7rem 0 0}.day dl div{display:flex;justify-content:space-between;border-top:1px solid var(--line);padding:.35rem 0;font-size:.9rem}.day dt{color:var(--muted)}.day dd{margin:0}
.meal{margin:.6rem 0 0;padding:.6rem;border-radius:12px;background:rgba(255,255,255,.06);font-size:.85rem}
#gym{margin-top:1.2rem}#gym h2{margin-top:0}.gymwrap{overflow-x:auto}#gym table.plan{font-size:.85rem}
</style>"""

TABS = """<div class="tabs" role="tablist" aria-label="Choose a tool"><button type="button" role="tab" id="t-cal" aria-selected="true">My calories</button><button type="button" role="tab" id="t-gym" aria-selected="false">Gym chart</button></div>"""

STAGE = """<div class="stage"><div class="orb" id="orb"><canvas aria-hidden="true"></canvas><div class="num"><span id="orbtop">Daily</span><b id="orbnum"></b><span id="orbsub">calories</span></div></div>
<div class="quick"><div><b id="qp">–</b>Protein</div><div><b id="qc">–</b>Carbs</div><div><b id="qf">–</b>Fat</div></div><div class="pick" id="psize"><span>Poster size</span><div role="group" aria-label="Poster size"><button type="button" data-v="phone" aria-pressed="true">Phone</button><button type="button" data-v="laptop" aria-pressed="false">Laptop</button><button type="button" data-v="square" aria-pressed="false">Square</button></div></div><button type="button" class="save" id="save">Save my poster</button></div>"""

GYM = """<section class="panel" id="gym" aria-labelledby="gym-title" hidden>
<h2 id="gym-title">Gym calorie chart</h2>
<p>Tap three buttons. It uses your details from the Calories tab.</p>
<div class="pick" id="ggoal"><span>1. Your goal</span><div role="group" aria-label="1. Your goal"><button type="button" data-v="cut" aria-pressed="false">Lose fat</button><button type="button" data-v="keep" aria-pressed="false">Stay fit</button><button type="button" data-v="build" aria-pressed="true">Build muscle</button></div></div>
<div class="pick" id="gdays"><span>2. Gym days a week</span><div role="group" aria-label="2. Gym days a week"><button type="button" data-v="2" aria-pressed="false">2</button><button type="button" data-v="3" aria-pressed="false">3</button><button type="button" data-v="4" aria-pressed="true">4</button><button type="button" data-v="5" aria-pressed="false">5</button><button type="button" data-v="6" aria-pressed="false">6</button></div></div>
<div class="pick" id="gmeals"><span>3. Meals a day</span><div role="group" aria-label="3. Meals a day"><button type="button" data-v="3" aria-pressed="false">3</button><button type="button" data-v="4" aria-pressed="true">4</button><button type="button" data-v="5" aria-pressed="false">5</button><button type="button" data-v="6" aria-pressed="false">6</button></div></div>
<p id="gnote" aria-live="polite"></p>
<div class="days" id="gdaycards"></div>
<button type="button" class="save" id="gsave">Save my gym chart</button>
</section>"""

FORM = """<p class="step"><i>1</i> Enter your details</p>
<div class="units" role="group" aria-label="Units"><button type="button" data-u="m" aria-pressed="true">Metric</button><button type="button" data-u="i" aria-pressed="false">Pounds and feet</button></div>
<section class="panel" id="calc" aria-label="Calorie calculator">
<div class="fields">
<label>Sex (used by the formula)<select id="sex"><option value="f">Female</option><option value="m">Male</option></select></label>
<label>Age (18 to 80)<input id="age" type="number" inputmode="numeric" value="30"/></label>
<label id="cm">Height (cm)<input id="hcm" type="number" inputmode="decimal" value="165"/></label>
<label class="ft" hidden>Height (feet)<input id="hft" type="number" inputmode="numeric" value="5"/></label>
<label class="ft" hidden>Height (inches)<input id="hin" type="number" inputmode="decimal" value="5"/></label>
<label><span>Weight (<span id="wu">kg</span>)</span><input id="wt" type="number" inputmode="decimal" value="65"/></label>
<label class="wide">How active are you?<select id="act"><option value="0">Mostly sitting</option><option value="1">Light: exercise 1 to 3 days a week</option><option value="2" selected>Moderate: 3 to 5 days a week</option><option value="3">Very active: 6 to 7 days a week</option><option value="4">Hard physical job or twice-a-day training</option></select></label>
<label class="wide">Goal<select id="goal"><option value="0">Keep my weight</option><option value="-250">Lose gently</option><option value="-500">Lose steadily</option><option value="250">Gain slowly</option></select></label>
</div>
<label class="check"><input type="checkbox" id="preg"/> I am pregnant or breastfeeding</label>
<p class="step"><i>2</i> Your result</p>
<div class="out" aria-live="polite"><strong id="big"></strong><span id="kj"></span><span id="note"></span></div>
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
function kj(v){return(Math.round(cal(v)*4.184/10)*10).toLocaleString("en")}
function wt(kg){return metric?Math.round(kg):Math.round(kg/LB)}
var G=null,orb=ELOrb($("orb")),shown=0,goalN=0,anim=0,card=null;
function count(){shown+=(goalN-shown)*.14;if(Math.abs(goalN-shown)<4)shown=goalN;$("orbnum").textContent=Math.round(shown).toLocaleString("en");anim=shown===goalN?0:requestAnimationFrame(count)}
function stop(a,b){G=null;chart=null;$("gdaycards").innerHTML="";$("gsave").hidden=true;$("gnote").textContent=a+". "+b;$("qp").textContent=$("qc").textContent=$("qf").textContent="–";$("big").textContent=a;$("kj").textContent="";$("note").textContent=b;$("extra").hidden=true;card=null;$("save").hidden=true;cancelAnimationFrame(anim);anim=0;shown=goalN=0;$("orbnum").textContent="–";orb.set(.12)}
function run(){
  var age=num("age"),h=metric?num("hcm"):(num("hft")*12+num("hin"))*2.54,w=metric?num("wt"):num("wt")*LB,male=$("sex").value=="m",a=+$("act").value,g=+$("goal").value;
  if(age<18)return stop("For adults only","This calculator is for people aged 18 and over. Please ask a doctor about a young person's needs.");
  if(!(age<=80&&h>=120&&h<=230&&w>=35&&w<=300))return stop("Check your numbers","Use age 18 to 80, height 120 to 230 cm (3 ft 11 in to 7 ft 6 in) and weight 35 to 300 kg (78 to 660 lb).");
  if($("preg").checked)return stop("Please ask your doctor or midwife","Energy needs change in pregnancy and breastfeeding, so this tool does not give targets for them.");
  var bmr=9.99*w+6.25*h-4.92*age+(male?5:-161),tdee=bmr*ACT[a],m2=h*h/10000,bmi=w/m2,floor=male?1500:1200;
  function allowed(d){return d>=0||(bmi>=18.5&&cal(tdee+d)>=floor)}
  var d=allowed(g)?g:0,target=tdee+d;
  $("extra").hidden=false;
  $("big").textContent=fmt(target)+" a day";$("kj").textContent="About "+kj(target)+" kJ a day";
  $("note").textContent=d!==g?(bmi<18.5?"A weight-loss target is not shown because your BMI is under 18.5. This is your maintenance estimate. Please talk to a health professional.":"That loss target would be very low, so this shows your maintenance estimate instead. Please talk to a dietitian or doctor."):(d===0?"Estimated calories to keep your current weight.":d<0?"Estimated calories to lose weight at this pace.":"Estimated calories to gain weight slowly.");
  goalN=cal(target);if(!anim)count();orb.set((target-800)/3200);$("save").hidden=false;
  $("tdee").textContent=fmt(tdee);$("bmr").textContent=fmt(bmr);
  var b=Math.round(bmi*10)/10;$("bmi").textContent=b.toFixed(1);
  $("bmicat").textContent="BMI: "+(b<18.5?"underweight range":b<25?"healthy weight range":b<30?"overweight range":"obesity range");
  $("range").textContent=wt(18.5*m2)+" to "+wt(24.9*m2)+(metric?" kg":" lb");
  var pw=Math.min(w,30*m2),lo=PRO[a][0],hi=PRO[a][1];if(d<0){lo=Math.max(lo,1.2);hi=Math.max(hi,1.6)}
  var p=pw*(lo+hi)/2,f=target*0.3/9,c=Math.max(0,(target-p*4-f*9)/4);
  $("protein").textContent=Math.round(pw*lo)+" to "+Math.round(pw*hi)+" g";$("fat").textContent="about "+Math.round(f)+" g";$("carbs").textContent="about "+Math.round(c)+" g";
  card={kcal:cal(target).toLocaleString("en"),kj:kj(target),rows:[["Maintenance",fmt(tdee)],["Protein",$("protein").textContent],["Fat",$("fat").textContent],["Carbs",$("carbs").textContent]]};
  G={tdee:tdee,pw:pw,floor:floor,bmi:bmi};gym();
  $("qp").textContent=Math.round(p)+" g";$("qc").textContent=Math.round(c)+" g";$("qf").textContent=Math.round(f)+" g";
  var bars=$("bar").children,parts=[p*4,f*9,c*4],sum=parts[0]+parts[1]+parts[2];
  parts.forEach(function(x,i){bars[i].style.width=(x/sum*100)+"%"});
  var rows=[["Keep weight",0,"none"],["Lose gently",-250,metric?"about 0.25 kg":"about 0.5 lb"],["Lose steadily",-500,metric?"about 0.5 kg":"about 1 lb"],["Gain slowly",250,metric?"about +0.25 kg":"about +0.5 lb"]];
  $("plan").innerHTML=rows.map(function(r){var ok=allowed(r[1]);return"<tr><td>"+r[0]+"</td><td>"+(ok?fmt(tdee+r[1])+" <br><small>("+kj(tdee+r[1])+" kJ)</small>":"not suggested")+"</td><td>"+(ok?r[2]:"")+"</td></tr>"}).join("");
}
var chart=null,gymSeen=false;
function picked(i){return $(i).querySelector('[aria-pressed="true"]')}
function gym(){
  if(!G)return;$("gsave").hidden=false;
  var goal=picked("ggoal").dataset.v,n=+picked("gdays").dataset.v,m=+picked("gmeals").dataset.v,t=G.tdee,note="",avg=t;
  function ok(v){return G.bmi>=18.5&&cal(v)>=G.floor}
  if(goal=="build"){avg=t+250;note="About 250 calories a day above maintenance."}
  else if(goal=="cut"){if(ok(t-500)){avg=t-500;note="About 500 calories a day under maintenance."}else if(ok(t-250)){avg=t-250;note="A gentle 250 calories a day under maintenance."}else note="A fat-loss target is not suggested for your numbers, so this shows maintenance. Please talk to a dietitian or doctor."}
  else note="Maintenance calories with higher protein.";
  var train=avg+200*(7-n)/7,rest=avg-200*n/7;
  if(goal=="cut"&&rest<G.floor){train=rest=avg}
  var p=Math.round(G.pw*(goal=="cut"&&avg<t?2:1.6)),f=Math.round(avg*0.25/9);
  function row(name,k,d){return[name,cal(k/d).toLocaleString("en"),Math.round(p/d)+" g",Math.max(0,Math.round((k-p*4-f*9)/4/d))+" g",Math.round(f/d)+" g"]}
  chart={goal:picked("ggoal").textContent,days:n,meals:m,rows:[row("Training day",train,1),row("per meal",train,m),row("Rest day",rest,1),row("per meal",rest,m)]};
  $("gnote").textContent=note;
  function box(r,e,d){return'<div class="day"><h3>'+r[0]+'</h3><small>'+d+' a week</small><strong>'+r[1]+'</strong><small>calories</small><dl><div><dt>Protein</dt><dd>'+r[2]+'</dd></div><div><dt>Carbs</dt><dd>'+r[3]+'</dd></div><div><dt>Fat</dt><dd>'+r[4]+'</dd></div></dl><p class="meal">Each of '+m+' meals:<br><b>'+e[1]+' cal, '+e[2]+' protein</b></p></div>'}
  var was=[].map.call(document.querySelectorAll(".day strong"),function(e){return +e.dataset.n});
  $("gdaycards").innerHTML=box(chart.rows[0],chart.rows[1],n+" days")+box(chart.rows[2],chart.rows[3],(7-n)+(7-n==1?" day":" days"));
  [].forEach.call(document.querySelectorAll(".day strong"),function(e,i){
    var to=+e.textContent.replace(/,/g,""),from=was[i]||to-300,t0=0;e.dataset.n=to;
    if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;
    requestAnimationFrame(function step(t){if(!e.isConnected)return;t0=t0||t;var k=Math.min(1,(t-t0)/500);e.textContent=(Math.round((from+(to-from)*(1-Math.pow(1-k,3)))/10)*10).toLocaleString("en");if(k<1)requestAnimationFrame(step)})});
}
[].forEach.call(document.querySelectorAll(".pick button"),function(btn){btn.onclick=function(){[].forEach.call(btn.parentNode.children,function(x){x.setAttribute("aria-pressed",x===btn)});gym()}});
function tab(isGym){if(isGym)gymSeen=true;$("gym").hidden=!isGym;$("tab-cal").hidden=isGym;$("t-gym").setAttribute("aria-selected",isGym);$("t-cal").setAttribute("aria-selected",!isGym)}
$("t-cal").onclick=function(){tab(false)};$("t-gym").onclick=function(){tab(true)};
if(location.hash==="#gym-chart")tab(true);
function show(url){var o=document.createElement("div");o.id="elshow";o.setAttribute("role","dialog");o.setAttribute("aria-label","Your picture");
  o.style.cssText="position:fixed;inset:0;z-index:2147483647;background:rgba(5,4,8,.96);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px;text-align:center";
  var p=document.createElement("p");p.textContent="Press and hold the picture, then choose Save.";p.style.cssText="margin:0;color:#fbeab0;font:600 1rem Archivo,sans-serif";
  var i=document.createElement("img");i.src=url;i.alt="Your result picture";i.style.cssText="max-width:100%;max-height:72vh;-webkit-touch-callout:default";
  var c=document.createElement("button");c.type="button";c.className="save";c.textContent="Close";c.onclick=function(){o.remove()};
  o.appendChild(p);o.appendChild(i);o.appendChild(c);document.body.appendChild(o)}
function keep(k,name,b){var url=k.toDataURL("image/png"),old=b.dataset.label||(b.dataset.label=b.textContent);
  function say(m){b.textContent=m;clearTimeout(b._t);b._t=setTimeout(function(){b.textContent=old},4000)}
  if(matchMedia("(pointer: coarse)").matches){
    if(navigator.canShare){var s=atob(url.split(",")[1]),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);
      var f=new File([u],name,{type:"image/png"});
      if(navigator.canShare({files:[f]})){navigator.share({files:[f]}).catch(function(e){if(e.name!=="AbortError")show(url)});return}}
    return show(url)}
  var a=document.createElement("a");a.download=name;a.href=url;document.body.appendChild(a);a.click();a.remove();say("Saved: check your Downloads")}
var gorb=null;
function gymBall(level){
  if(gorb===null){var d=document.createElement("div");d.style.cssText="position:fixed;left:-2000px;top:0;width:700px;height:700px";var c=document.createElement("canvas");c.style.cssText="width:700px;height:700px";d.appendChild(c);document.body.appendChild(d);gorb=ELOrb(d)}
  if(!gorb.snap)return null;gorb.snap(level);return gorb.canvas}
$("gsave").onclick=function(){
  if(!chart)return;
  var tall=matchMedia("(pointer: coarse)").matches||innerWidth<800,W=tall?1080:1920,H=tall?1920:1080;
  var k=document.createElement("canvas"),x=k.getContext("2d");k.width=W;k.height=H;
  var SERIF="'Cormorant Garamond',Georgia,serif",SANS="Archivo,Helvetica,Arial,sans-serif",GOLD="#f3dd8f",SOFT="#bdb3a0";
  var gx=tall?540:440,gy=tall?460:500;
  var g=x.createRadialGradient(gx,gy,60,gx,gy,Math.max(W,H)*.7);g.addColorStop(0,"#3d2b10");g.addColorStop(.55,"#100c15");g.addColorStop(1,"#06050a");x.fillStyle=g;x.fillRect(0,0,W,H);
  x.strokeStyle="rgba(243,221,143,.75)";x.lineWidth=3;x.strokeRect(34,34,W-68,H-68);x.strokeStyle="rgba(243,221,143,.28)";x.lineWidth=1;x.strokeRect(48,48,W-96,H-96);x.textAlign="center";
  function text(s,px,py,font,color,max){x.font=font;x.fillStyle=color;x.fillText(s,px,py,max)}
  function panel(px,py,w,h){x.beginPath();var q=22;x.moveTo(px+q,py);x.arcTo(px+w,py,px+w,py+h,q);x.arcTo(px+w,py+h,px,py+h,q);x.arcTo(px,py+h,px,py,q);x.arcTo(px,py,px+w,py,q);x.closePath();
    x.fillStyle="rgba(255,240,200,.055)";x.fill();x.strokeStyle="rgba(243,221,143,.3)";x.lineWidth=1.5;x.stroke()}
  var R=chart.rows,rest=7-chart.days,r=report(),you=r.you;
  function head(cx,py,fs){text("E L E G A N T   L I F E",cx,py,"600 "+Math.round(fs*.35)+"px "+SANS,SOFT);text("My Gym Food Plan",cx,py+fs*1.03,"600 "+fs+"px "+SERIF,GOLD)}
  function ball(cx,cy,d){var b=gymBall(.6);if(b)x.drawImage(b,cx-d/2,cy-d/2,d,d);x.shadowColor="#000";x.shadowBlur=26;
    text(R[0][1],cx,cy+d*.03,"600 "+Math.round(d*.27)+"px "+SERIF,"#fff",d*.66);text("KCAL ON A GYM DAY",cx,cy+d*.175,"600 "+Math.round(d*.044)+"px "+SANS,"#fff");x.shadowBlur=0}
  function note(cx,py,max,fs){var low=/not suggested/.test($("gnote").textContent);
    text(low?"Fat-loss target not suggested, so this is maintenance.":"Goal: "+chart.goal+". "+chart.days+" gym days and "+rest+(rest===1?" rest day":" rest days")+" a week.",cx,py,fs+"px "+SANS,"#e8dfcc",max);
    if(low)text("Ask a dietitian or doctor.",cx,py+fs*1.25,fs+"px "+SANS,"#e8dfcc",max)}
  function day(title,count,row,px,py,w,ph){text(title+", "+count+(count===1?" day":" days")+" a week: "+row[1]+" kcal",px+w/2,py,"600 40px "+SERIF,GOLD,w);
    var pw=(w-48)/3;[["PROTEIN",row[2]],["CARBS",row[3]],["FAT",row[4]]].forEach(function(m,i){var mx=px+i*(pw+24);panel(mx,py+20,pw,ph);
      text(m[0],mx+pw/2,py+20+ph*.36,"600 23px "+SANS,GOLD);text(m[1],mx+pw/2,py+20+ph*.76,"600 36px "+SANS,"#fff",pw-24)})}
  function meals(px,py,w,h){var pw=(w-24)/2;[["Each meal, gym day",R[1]],["Each meal, rest day",R[3]]].forEach(function(m,i){var mx=px+i*(pw+24);panel(mx,py,pw,h);
      text(m[0],mx+pw/2,py+h*.25,"24px "+SANS,SOFT);text(m[1][1]+" kcal",mx+pw/2,py+h*.57,"600 38px "+SANS,"#fff",pw-24);
      text(m[1][2]+" protein, "+m[1][3]+" carbs, "+m[1][4]+" fat",mx+pw/2,py+h*.84,"22px "+SANS,"#e8dfcc",pw-24)})}
  function details(px,py,w,h){var cx=px+w/2;panel(px,py,w,h);text("Your details",cx,py+50,"600 38px "+SERIF,GOLD);
    text(you[0][1]+", age "+you[1][1]+", "+you[2][1]+", "+you[3][1]+", "+chart.meals+" meals a day",cx,py+h*.57,"28px "+SANS,"#fff",w-50);text("Activity: "+you[4][1],cx,py+h*.8,"28px "+SANS,"#fff",w-50)}
  var c=r.care,three=[c[0]+" "+c[1],c[2]+" "+c[3],c[4]+" "+c[5]];
  if(tall){head(540,112,74);ball(540,465,560);note(540,732,940,26);
    day("Gym day",chart.days,R[0],90,820,900,130);day("Rest day",rest,R[2],90,1022,900,130);
    meals(90,1200,900,140);details(90,1364,900,180);
    text("Please remember",540,1602,"600 38px "+SERIF,GOLD);c.forEach(function(s,i){text(s,540,1644+i*30,"23px "+SANS,SOFT,900)});
    text("elegantlifeguides.com",540,1848,"600 44px "+SERIF,GOLD)}
  else{head(440,128,78);ball(440,500,620);note(440,860,700,28);text("elegantlifeguides.com",440,1000,"600 46px "+SERIF,GOLD);
    day("Gym day",chart.days,R[0],890,128,930,135);day("Rest day",rest,R[2],890,342,930,135);
    meals(890,528,930,140);details(890,692,930,180);
    text("Please remember",1355,924,"600 36px "+SERIF,GOLD);three.forEach(function(s,i){text(s,1355,964+i*30,"22px "+SANS,SOFT,920)})}
  keep(k,"my-gym-plan.png",$("gsave"))};
[].forEach.call(document.querySelectorAll(".units button"),function(btn){btn.onclick=function(){
  var m=btn.dataset.u=="m";if(m==metric)return;
  var w=num("wt");
  if(m){var cm=(num("hft")*12+num("hin"))*2.54;if(cm)$("hcm").value=Math.round(cm);if(w)$("wt").value=Math.round(w*LB)}
  else{var inch=Math.round(num("hcm")/2.54);if(inch){$("hft").value=Math.floor(inch/12);$("hin").value=inch%12}if(w)$("wt").value=Math.round(w/LB)}
  metric=m;
  [].forEach.call(document.querySelectorAll(".units button"),function(x){x.setAttribute("aria-pressed",(x.dataset.u=="m")==m)});
  $("cm").hidden=!m;[].forEach.call(document.querySelectorAll(".ft"),function(x){x.hidden=m});$("wu").textContent=m?"kg":"lb";run()}});
$("calc").oninput=$("calc").onchange=run;
function report(){
  var pick=function(i){var s=$(i);return s.options[s.selectedIndex].text},t=function(i){return $(i).textContent};
  return {
    you:[["Sex",pick("sex")],["Age",$("age").value],["Height",metric?$("hcm").value+" cm":$("hft").value+" ft "+($("hin").value||0)+" in"],["Weight",$("wt").value+(metric?" kg":" lb")],["Activity",pick("act")],["Goal",pick("goal")]],
    res:[["Maintenance",t("tdee")],["At rest (BMR)",t("bmr")],["BMI",t("bmi")+" ("+t("bmicat").replace("BMI: ","")+")"],["Healthy weight",t("range")],["Protein",t("protein")],["Fat",t("fat")],["Carbs",t("carbs")]],
    care:["A general estimate for healthy adults,","not medical or diet advice. Made with AI help,","not reviewed by a doctor or dietitian.","Ask a health professional before changing your diet.","Worried about food or weight? In Australia call","Butterfly National Helpline: 1800 33 4673"]}}
function fullText(){
  var head=$("big").textContent+". "+$("note").textContent,link="elegantlifeguides.com/wellness/calorie-calculator.html";
  if(!card)return head+"\n"+link;
  var r=report(),line=function(x){return x[0]+": "+x[1]},o=["MY CALORIE RESULT (Elegant Life)","",head,"","YOUR DETAILS"].concat(r.you.map(line),["","YOUR RESULTS","Daily calories: "+$("big").textContent+" ("+card.kj+" kJ)"],r.res.map(line),["","CALORIE OPTIONS"]);
  [].forEach.call($("plan").querySelectorAll("tr"),function(tr){var c=[].map.call(tr.cells,function(d){return d.textContent});o.push(c[0]+": "+c[1]+(c[2]&&c[2]!=="none"?" ("+c[2]+" a week)":""))});
  if(gymSeen&&chart){o.push("","GYM CHART: "+chart.goal+", "+chart.days+" training days, "+chart.meals+" meals");
    [0,2].forEach(function(i){var d=chart.rows[i],m=chart.rows[i+1];o.push(d[0]+": "+d[1]+" calories, protein "+d[2]+", carbs "+d[3]+", fat "+d[4]+" (each meal "+m[1]+" calories, "+m[2]+" protein)")})}
  return o.concat(["","PLEASE REMEMBER",r.care.join(" "),"",link]).join("\n")}
$("copy").onclick=function(){var b=$("copy"),t=fullText();
  function done(m){b.textContent=m;setTimeout(function(){b.textContent="Copy result"},1800)}
  if(!navigator.clipboard)return done("Copy not available");
  navigator.clipboard.writeText(t).then(function(){done("Copied: now paste it")},function(){done("Copy not available")})};
(function(){var phone=matchMedia("(pointer: coarse)").matches||innerWidth<800;[].forEach.call($("psize").querySelectorAll("button"),function(b){b.setAttribute("aria-pressed",b.dataset.v===(phone?"phone":"laptop"))})})();
$("save").onclick=function(){
  if(!card)return;if(orb.draw)orb.draw();
  var size=picked("psize").dataset.v,W={phone:1080,laptop:1920,square:1080}[size],H={phone:1920,laptop:1080,square:1080}[size];
  var r=report(),k=document.createElement("canvas"),x=k.getContext("2d");k.width=W;k.height=H;
  var SERIF="'Cormorant Garamond',Georgia,serif",SANS="Archivo,Helvetica,Arial,sans-serif",GOLD="#f3dd8f",SOFT="#bdb3a0";
  var gx=size==="laptop"?440:W/2,gy=size==="phone"?460:size==="laptop"?500:300;
  var g=x.createRadialGradient(gx,gy,60,gx,gy,Math.max(W,H)*.7);g.addColorStop(0,"#3d2b10");g.addColorStop(.55,"#100c15");g.addColorStop(1,"#06050a");x.fillStyle=g;x.fillRect(0,0,W,H);
  x.strokeStyle="rgba(243,221,143,.75)";x.lineWidth=3;x.strokeRect(34,34,W-68,H-68);x.strokeStyle="rgba(243,221,143,.28)";x.lineWidth=1;x.strokeRect(48,48,W-96,H-96);
  x.textAlign="center";
  function text(s,px,py,font,color,max){x.font=font;x.fillStyle=color;x.fillText(s,px,py,max)}
  function wrap(s,px,py,max,lh){var words=s.split(" "),line="";words.forEach(function(w){var t=line?line+" "+w:w;if(line&&x.measureText(t).width>max){x.fillText(line,px,py);py+=lh;line=w}else line=t});x.fillText(line,px,py)}
  function panel(px,py,w,h){x.beginPath();var q=22;x.moveTo(px+q,py);x.arcTo(px+w,py,px+w,py+h,q);x.arcTo(px+w,py+h,px,py+h,q);x.arcTo(px,py+h,px,py,q);x.arcTo(px,py,px+w,py,q);x.closePath();
    x.fillStyle="rgba(255,240,200,.055)";x.fill();x.strokeStyle="rgba(243,221,143,.3)";x.lineWidth=1.5;x.stroke()}
  function head(cx,py,fs){text("E L E G A N T   L I F E",cx,py,"600 "+Math.round(fs*.35)+"px "+SANS,SOFT);text("My Daily Calories",cx,py+fs*1.03,"600 "+fs+"px "+SERIF,GOLD)}
  function ball(cx,cy,d){if(orb.draw)x.drawImage(orb.canvas,cx-d/2,cy-d/2,d,d);x.shadowColor="#000";x.shadowBlur=26;
    text(card.kcal,cx,cy+d*.045,"600 "+Math.round(d*.27)+"px "+SERIF,"#fff");text("KCAL OR "+card.kj+" KJ A DAY",cx,cy+d*.175,"600 "+Math.round(d*.046)+"px "+SANS,"#fff");x.shadowBlur=0}
  function note(cx,py,max,fs){x.font=fs+"px "+SANS;x.fillStyle="#e8dfcc";wrap($("note").textContent,cx,py,max,Math.round(fs*1.2))}
  var macros=[["Protein",$("protein").textContent],["Carbs",$("carbs").textContent],["Fat",$("fat").textContent]];
  var stats=[["Maintenance",r.res[0][1]],["At rest (BMR)",r.res[1][1]],["BMI",$("bmi").textContent+"  "+$("bmicat").textContent.replace("BMI: ","").replace(" range","")],["Healthy weight",r.res[3][1]]];
  function macro(v,px,py,w,h){panel(px,py,w,h);text(v[0].toUpperCase(),px+w/2,py+h*.36,"600 23px "+SANS,GOLD);text(v[1].replace("about ","~ "),px+w/2,py+h*.76,"600 36px "+SANS,"#fff",w-24)}
  function stat(v,px,py,w,h,fs){panel(px,py,w,h);text(v[0],px+w/2,py+h*.37,Math.round(fs*.7)+"px "+SANS,SOFT,w-20);text(v[1],px+w/2,py+h*.77,"600 "+fs+"px "+SANS,"#fff",w-24)}
  function details(px,py,w){var cx=px+w/2;panel(px,py,w,270);text("Your details",cx,py+50,"600 38px "+SERIF,GOLD);
    [r.you.slice(0,2),r.you.slice(2,4)].forEach(function(pair,row){pair.forEach(function(v,i){text(v[0]+": "+v[1],cx+(i?1:-1)*w/4,py+96+row*44,"28px "+SANS,"#fff",w/2-30)})});
    text("Goal: "+r.you[5][1],cx,py+184,"28px "+SANS,"#fff",w-60);text("Activity: "+r.you[4][1],cx,py+228,"28px "+SANS,"#fff",w-60)}
  var c=r.care,three=[c[0]+" "+c[1],c[2]+" "+c[3],c[4]+" "+c[5]];
  if(size==="phone"){
    head(540,112,74);ball(540,465,560);note(540,732,940,26);
    macros.forEach(function(v,i){macro(v,90+i*308,805,284,140)});
    stats.forEach(function(v,i){stat(v,90+(i%2)*462,965+Math.floor(i/2)*130,438,114,34)});
    details(90,1238,900);
    text("Please remember",540,1580,"600 38px "+SERIF,GOLD);c.forEach(function(s,i){text(s,540,1622+i*30,"23px "+SANS,SOFT,900)});
    text("elegantlifeguides.com",540,1848,"600 44px "+SERIF,GOLD)
  }else if(size==="laptop"){
    head(440,128,78);ball(440,500,620);note(440,860,700,30);
    text("elegantlifeguides.com",440,1000,"600 46px "+SERIF,GOLD);
    macros.forEach(function(v,i){macro(v,890+i*318,96,294,140)});
    stats.forEach(function(v,i){stat(v,890+(i%2)*477,256+Math.floor(i/2)*130,453,114,34)});
    details(890,528,930);
    text("Please remember",1355,860,"600 38px "+SERIF,GOLD);three.forEach(function(s,i){text(s,1355,906+i*36,"24px "+SANS,SOFT,920)})
  }else{
    head(540,92,58);ball(300,355,450);
    macros.forEach(function(v,i){macro(v,570,185+i*122,420,106)});
    note(540,596,940,24);
    stats.forEach(function(v,i){stat(v,90+i*228,650,216,104,26)});
    panel(90,770,900,126);text(r.you.slice(0,4).map(function(v){return v[0]+": "+v[1]}).join("   "),540,818,"26px "+SANS,"#fff",860);
    text("Goal: "+r.you[5][1]+"   Activity: "+r.you[4][1],540,866,"26px "+SANS,"#fff",860);
    three.forEach(function(s,i){text(s,540,928+i*26,"19px "+SANS,SOFT,920)});
    text("elegantlifeguides.com",540,1020,"600 34px "+SERIF,GOLD)
  }
  keep(k,"my-calorie-poster-"+size+".png",$("save"))};
try{var s=JSON.parse(sessionStorage.getItem("elBody"));if(s&&s.cm>=120&&s.cm<=230&&s.kg>=35&&s.kg<=300){$("hcm").value=Math.round(s.cm);$("wt").value=Math.round(s.kg);if(s.m===false)document.querySelector('.units button[data-u="i"]').click()}}catch(e){}
run()})();</script>"""


CARE = ("<p><em>Written with AI help. Not reviewed by a doctor or dietitian.</em></p>")

ARTICLES = [
    ("what-is-a-calorie-deficit", "What Is a Calorie Deficit? A Beginner Guide | Elegant Life",
     "A calorie deficit means eating less energy than you use. How big it should be, how to begin and how to stay safe.",
     "What is a calorie deficit? A gentle guide for beginners",
     "<p>A calorie deficit means eating less energy than your body uses. Your starting point is your maintenance calories: roughly what keeps your weight steady.</p>"
     "<h2>How big should it be?</h2><p>Start modestly. Our calculator offers two choices:</p>"
     "<ul><li><strong>Gentle:</strong> about 250 calories a day below maintenance</li><li><strong>Steady:</strong> about 500 calories a day below maintenance</li></ul>"
     "<p>For example, if your maintenance is 2,200 calories, a gentle target is about 1,950 and a steady one about 1,700. These are estimates, and your results may differ.</p>"
     '<h2>How to begin</h2><ol><li><a href="calorie-calculator.html">Work out your daily calories</a>.</li><li>Pick the gentle or steady option.</li>'
     "<li>Plan meals you enjoy and can repeat. Including protein may help you feel satisfied.</li><li>Review after a few weeks and adjust if needed.</li></ol>"
     '<h2>How fast is safe?</h2><p>In Australia, the government-funded <a href="https://www.healthdirect.gov.au/weight-loss-and-dieting" target="_blank" rel="noopener">healthdirect</a> service '
     "puts a safe, steady pace of weight loss at roughly 0.5 to 1 kg a week. Our two choices aim at the lower end of that or slower.</p>"
     '<h2>Stay safe</h2><p>Bigger is not better. <a href="https://www.nutrition.org.uk/health-conditions/obesity-healthy-weight-loss-and-nutrition/" target="_blank" rel="noopener">The British Nutrition Foundation</a> '
     "advises gradual loss and says rapid weight loss needs medical supervision. Our calculator sets no loss target below 1,200 calories a day for women or 1,500 for men, and none if BMI is under 18.5.</p>"
     "<p>This is general information for healthy adults, not medical advice. Check with a doctor or dietitian first if you are pregnant, breastfeeding, have a medical condition or have had an eating disorder. "
     'In Australia, the Butterfly National Helpline is <a href="tel:1800334673">1800 33 4673</a>.</p>'),
    ("tdee-explained", "TDEE Explained in Plain Words | Elegant Life",
     "TDEE is the energy you use in a whole day. What goes into it, how it is estimated and what to do with the number.",
     "TDEE explained in plain words",
     "<p>TDEE means total daily energy expenditure: the calories you use in a whole day. It is also called your maintenance calories.</p>"
     "<h2>What goes into it</h2><ul><li>Energy your body uses at rest (breathing, circulation, keeping warm)</li><li>Daily movement, such as walking and housework</li><li>Exercise</li><li>Digesting food</li></ul>"
     "<h2>The formula behind the resting estimate</h2><p>The Mifflin-St Jeor equation estimates resting energy. For men it is 10 x weight in kg, plus 6.25 x height in cm, minus 5 x age, plus 5. For women the last step is minus 161. Source: <a href=\"https://pubmed.ncbi.nlm.nih.gov/2305711/\" target=\"_blank\" rel=\"noopener\">Mifflin and colleagues, 1990</a>.</p>"
     "<h2>Activity multipliers</h2><table class=\"plan\"><tr><th>Your week</th><th>Multiply by</th></tr><tr><td>Desk based day</td><td>1.2</td></tr><tr><td>Light activity</td><td>1.375</td></tr><tr><td>Moderate activity</td><td>1.55</td></tr><tr><td>Hard training most days</td><td>1.725</td></tr><tr><td>Very hard physical job or training</td><td>1.9</td></tr></table><p>These are common estimates and real needs vary.</p>"
     "<h2>A worked example</h2><ol><li>A woman aged 30, 65 kg and 165 cm.</li><li>10 x 65 = 650, and 6.25 x 165 = 1,031.</li><li>650 + 1,031 - 150 - 161 = about 1,370 calories at rest.</li><li>With light activity: 1,370 x 1.375 = about 1,884 calories a day.</li></ol>"
     "<h2>Limits of the estimate</h2><p>Age, body composition, medication, health conditions and errors in tracking all change the result. Speak to a qualified health professional for personal advice.</p>"
     "<h2>Common questions</h2><h3>What does TDEE stand for?</h3><p>Total daily energy expenditure.</p><h3>Why do two calculators give different TDEE numbers?</h3><p>They may use different formulas or activity multipliers.</p><h3>Should I eat exactly at my TDEE?</h3><p>It is a starting point for keeping weight steady. Watch the trend over a few weeks and adjust.</p><h3>How often should I recalculate?</h3><p>When your weight or activity level changes noticeably.</p>"
     "<h2>How it is estimated</h2><p>Our calculator first estimates your resting energy from sex, age, height and weight, using the Mifflin-St Jeor equation. It then multiplies that by your activity level.</p>"
     "<p>Pick your activity level honestly. Choosing a level that is too high makes the number too big.</p>"
     '<h2>What to do with the number</h2><table class="plan"><tr><th>Your goal</th><th>Starting point</th></tr><tr><td>Keep your weight</td><td>About your TDEE</td></tr>'
     "<tr><td>Lose weight gently</td><td>About 250 to 500 calories below</td></tr><tr><td>Build muscle</td><td>About 250 calories above, with strength training</td></tr></table>"
     "<p>Treat it as an estimate, not a rule. Watch your weight over a few weeks and adjust.</p>"
     '<p><a href="calorie-calculator.html">Check your TDEE and protein</a> with our free tool.</p>'
     "<p>This is general information for healthy adults, not medical advice. Ask a doctor or dietitian before changing your diet if you have a medical condition.</p>"),
]

RELATED = ('<h2>Related guides</h2><ul><li><a href="what-is-a-calorie-deficit.html">New to this? Read what a calorie deficit is</a></li>'
           '<li><a href="tdee-explained.html">What does TDEE mean?</a></li></ul>'
           '<h2>Related calculators</h2><ul><li><a href="../#bodycheck">BMI Calculator</a></li><li><a href="../calculators/bmr-calculator.html">BMR Calculator</a></li>'
           '<li><a href="../calculators/body-fat-calculator.html">Body Fat Calculator</a></li><li><a href="../calculators/ideal-weight-calculator.html">Ideal Weight Calculator</a></li>'
           '<li><a href="../calculators/pace-calculator.html">Pace Calculator</a></li></ul>')


def write_articles(site):
    for i, (slug, title, desc, h1, text) in enumerate(ARTICLES):
        url = f"{site}/wellness/{slug}.html"
        other = ARTICLES[1 - i]
        body = (STYLE + EXTRA + '<p class="crumbs"><a href="../">Home</a> › <a href="calorie-calculator.html">Calorie calculator</a></p>'
                f'<p class="kicker">Elegant Life Wellness</p><h1>{h1}</h1>{text}{CARE}'
                f'<p>Read next: <a href="{other[0]}.html">{other[3]}</a></p>')
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "url": url,
               "datePublished": "2026-12-11", "author": {"@type": "Organization", "name": "Elegant Life"}}]
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Elegant Life", "item": site + "/"},
            {"@type": "ListItem", "position": 2, "name": h1, "item": url}]})
        asked = re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", text)
        if asked:
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in asked]})
        doc = guides.page(title, desc, url, body, ld, prefix="../")
        open(os.path.join(ROOT, "wellness", slug + ".html"), "w", encoding="utf-8").write(doc)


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
            + TABS + '<div id="tab-cal">' + STAGE + FORM + "</div>" + GYM + explain
            + "<h2>Please read</h2><p>This is a general guide for healthy adults, not medical or diet advice. It was made with AI help and has not been reviewed by a doctor or dietitian. "
              "Talk to a health professional before changing your diet, especially if you have a medical condition.</p>"
              "<p>If food, weight or body image is worrying you, support is available. In Australia, call the Butterfly National Helpline on "
              '<a href="tel:1800334673">1800 33 4673</a>.</p>'
            + RELATED + f"<h2>Sources</h2><ul>{sources}</ul><p>Last updated December 2026.</p>"
            + '<p><a href="../calculators/">See all our free calculators</a></p>'
            + ORB_SCRIPT + SCRIPT)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "Elegant Life Calorie Calculator", "url": url,
           "applicationCategory": "HealthApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(ps)}} for q, ps in EXPLAIN]}]
    doc = guides.page("Daily Calorie Calculator (kJ), TDEE & Macros",
                      "Free daily calorie calculator for adults, in kcal and kJ: lose, keep or gain weight, with TDEE, protein, macros and BMI.",
                      url, body, ld, prefix="../")
    os.makedirs(os.path.join(ROOT, "wellness"), exist_ok=True)
    open(os.path.join(ROOT, PATH), "w", encoding="utf-8").write(doc)
    write_articles(site)
