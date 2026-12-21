"""World, events and environment calculators (owner asked, December 2026).

Country figures: World Bank Open Data, CC BY 4.0 (pipeline/countries.json: name, population, surface area km2).
Carbon factors and their sources are listed on the carbon page. Nothing here is estimated without saying so.
"""
import datetime, html, json, os

_HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(_HERE, "countries.json"), encoding="utf-8"))
ROWS = DATA["rows"]
_JSON = json.dumps(ROWS, ensure_ascii=False, separators=(",", ":"))

# Shared by the two country calculators: find a country from what was typed.
_FIND = ("var C=" + _JSON + ";var ALIAS={usa:'united states',us:'united states',america:'united states',uk:'united kingdom',britain:'united kingdom',"
         "england:'united kingdom',uae:'united arab emirates',holland:'netherlands',korea:'south korea',burma:'myanmar','czech republic':'czechia',"
         "swaziland:'eswatini','cape verde':'cabo verde',turkiye:'turkey',macedonia:'north macedonia','east timor':'timor-leste'};"
         "var clean=function(s){return String(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()};"
         "var find=function(q){q=clean(q);q=ALIAS[q]||q;q=clean(q);if(!q)return null;var all=C.map(function(r){return [clean(r[0]),r]});"
         "var hit=all.filter(function(a){return a[0]===q})[0]||all.filter(function(a){return a[0].indexOf(q)===0})[0]||all.filter(function(a){return q.length>3&&a[0].indexOf(q)>=0})[0];return hit?hit[1]:null};"
         "var rank=function(r,i){return C.filter(function(x){return x[i]>r[i]}).length+1};"
         "if(!String(v.c).trim())return [['Check your numbers','Type a country name']];var r=find(v.c);"
         "if(!r)return [['Check your numbers','Country not found. Try the full English name']];var o=String(v.c2).trim()?find(v.c2):null;")

_POP = (_FIND + "var w=C.reduce(function(s,x){return s+x[1]},0);var out=[['Country',r[0]],['Population (2025)',num(r[1],0)],['Population rank',rank(r,1)+' of '+C.length],"
        "['Share of world total',num(r[1]/w*100,2)+'%'],['Area',r[2]?num(r[2],0)+' km²':'not listed'],['People per km²',r[2]?num(r[1]/r[2],1):'not listed']];"
        "if(o){out.push(['Compared with',o[0]+': '+num(o[1],0)]);out.push(['Times as many people',num(r[1]/o[1],2)])}return out")

_AREA = (_FIND + "if(!r[2])return [['Country',r[0]],['Area','not listed by the World Bank']];var au=C.filter(function(x){return x[0]==='Australia'})[0];"
         "var out=[['Country',r[0]],['Area in km²',num(r[2],0)],['Area in square miles',num(r[2]/2.589988,0)],['Area in hectares',num(r[2]*100,0)],"
         "['Area rank',rank(r,2)+' of '+C.filter(function(x){return x[2]>0}).length],['Compared with Australia',num(r[2]/au[2],3)+' times'],['People per km²',num(r[1]/r[2],1)]];"
         "if(o&&o[2]){out.push(['Compared with',o[0]+': '+num(o[2],0)+' km²']);out.push(['Times as large',num(r[2]/o[2],2)])}return out")

_DENSITY = ("if(!(v.pop>=0)||!(v.area>0))return [['Check your numbers','Enter people and an area above zero']];var km=v.unit==='mi'?v.area*2.589988:v.unit==='ha'?v.area/100:v.area;"
            "var d=v.pop/km;return [['People per km²',num(d,2)],['People per square mile',num(d*2.589988,2)],['Square metres per person',d?num(1e6/d,0):'no people'],['Area in km²',num(km,4)]]")

_DAYS = ("var from=isNaN(v.day)?today():v.day;var y=new Date(from).getUTCFullYear();var md={christmas:[11,25],eve:[11,24],newyear:[0,1],valentine:[1,14],australia:[0,26],halloween:[9,31]};"
         "var easter=function(Y){var a=Y%19,b=Math.floor(Y/100),c=Y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),n=h+l-7*m+114;return Date.UTC(Y,Math.floor(n/31)-1,n%31+1)};"
         "var at=function(Y){return v.event==='easter'?easter(Y):Date.UTC(Y,md[v.event][0],md[v.event][1])};var to=at(y);if(to<from)to=at(y+1);var k=Math.round((to-from)/DAY),wd=0,we=0;"
         "for(var i=1;i<=k;i++){var g=new Date(from+i*DAY).getUTCDay();if(g==0||g==6)we++;else wd++}"
         "return [['Days to go',num(k,0)],['Weeks',Math.floor(k/7)+' weeks '+k%7+' days'],['Hours (about)',num(k*24,0)],['Weekdays left',num(wd,0)],['Weekend days left',num(we,0)],['Date',date(to)],['Day of the week',new Date(to).toLocaleDateString('en-GB',{weekday:'long',timeZone:'UTC'})]]")

# kg CO2e. Electricity: NGA Factors 2026 scope 2 + 3 as published by Carbonly. Fuels and flights: UK DESNZ 2025.
_CARBON = ("var EF={nsw:0.67,vic:0.85,qld:0.76,sa:0.24,wa:0.55,tas:0.24,act:0.67,nt:0.68,au:0.69};var DIET={high:10.2,some:5.4,vegan:2.5};"
           "var p=Math.max(1,v.people);var el=v.kwh*EF[v.state]/p,gas=v.gas*(0.18296/3.6)/p,car=(v.petrol*2.069+v.diesel*2.571)*52,"
           "fly=v.dom*0.22928+v.short*0.12786+v.long*0.15282,food=DIET[v.diet]*365;var tot=el+gas+car+fly+food;"
           "var parts=[['Electricity',el],['Gas',gas],['Car fuel',car],['Flights',fly],['Food',food]];var top=parts.slice().sort(function(a,b){return b[1]-a[1]})[0];"
           "var t=function(x){return num(x/1000,2)+' t CO2e'};return [['Your total a year',t(tot)]].concat(parts.map(function(x){return [x[0],t(x[1])]})).concat([['Biggest part',top[0]],['Per month',num(tot/12,0)+' kg CO2e']])")


def _n(i, label, value):
    return (i, label, "number", value)


def _t(i, label, value):
    return (i, label, "text", value)


def _s(i, label, *options):
    return (i, label, "select", options)


CALCS = [
    ("carbon-footprint-calculator", "Carbon Footprint Calculator",
     "Free carbon footprint calculator for Australia: estimate yearly emissions from electricity, gas, car fuel, flights and food.",
     "Estimate your yearly greenhouse gas emissions.",
     "Each activity is multiplied by a published emission factor and the parts are added. Home electricity and gas are divided by the people in your household.",
     [_s("state", "State or territory", ("nsw", "New South Wales"), ("vic", "Victoria"), ("qld", "Queensland"), ("sa", "South Australia"), ("wa", "Western Australia"), ("tas", "Tasmania"), ("act", "ACT"), ("nt", "Northern Territory"), ("au", "Australia average")),
      _n("people", "People in your home", 2), _n("kwh", "Electricity a year, whole home (kWh)", 5000), _n("gas", "Gas a year, whole home (MJ)", 15000),
      _n("petrol", "Your petrol a week (litres)", 30), _n("diesel", "Your diesel a week (litres)", 0),
      _n("dom", "Domestic flights a year (km)", 1500), _n("short", "Short international flights a year (km)", 0), _n("long", "Long flights a year (km)", 0),
      _s("diet", "Food", ("some", "Some meat"), ("high", "Meat most meals"), ("vegan", "Vegan"))], _CARBON),
    ("country-population-calculator", "Country Population Calculator",
     "Free country population calculator: type a country name to see its population, world rank, area and density.",
     "Type a country and see how many people live there.",
     "The tool looks up the country in World Bank population figures for 2025 and works out rank, share and density from the same list.",
     [_t("c", "Country", "Australia"), _t("c2", "Compare with (optional)", "")], _POP),
    ("country-area-calculator", "Country Area Calculator",
     "Free country area calculator: type a country to see its size in square kilometres and miles, its rank and a comparison.",
     "Type a country and see how big it is.",
     "The tool looks up the country's surface area in World Bank figures, which include inland water, and converts it to other units.",
     [_t("c", "Country", "Australia"), _t("c2", "Compare with (optional)", "")], _AREA),
    ("population-density-calculator", "Population Density Calculator",
     "Free population density calculator: divide people by land area to get density per km2 and per square mile.",
     "How crowded is a place?",
     "Population density is the number of people divided by the area they live in.",
     [_n("pop", "Number of people", 27611026), _n("area", "Area", 7741220), _s("unit", "Area unit", ("km", "Square kilometres"), ("mi", "Square miles"), ("ha", "Hectares"))], _DENSITY),
    ("days-until-christmas-calculator", "Days Until Christmas Calculator",
     "Free days until Christmas calculator: see the days, weeks and weekends left until Christmas, New Year, Easter and more.",
     "How many days until Christmas?",
     "It counts whole calendar days from today, or from the date you choose, to the next time the event comes round.",
     [_s("event", "Event", ("christmas", "Christmas Day"), ("eve", "Christmas Eve"), ("newyear", "New Year's Day"), ("australia", "Australia Day"), ("valentine", "Valentine's Day"), ("easter", "Easter Sunday"), ("halloween", "Halloween")),
      ("day", "Count from (leave empty for today)", "date", "")], _DAYS),
]


# ---------- guides ----------

def _bars(title, rows, unit):
    """A simple picture made of real text (SVG), followed by the same figures as a table."""
    top = max(v for _, v in rows)
    h = 34 * len(rows) + 6
    svg = "".join(
        f'<text x="0" y="{34 * i + 22}" font-size="13" fill="currentColor">{html.escape(n)}</text>'
        f'<rect x="170" y="{34 * i + 9}" width="{max(3, round(300 * v / top))}" height="18" rx="4" fill="#86661c"/>'
        f'<text x="{176 + max(3, round(300 * v / top))}" y="{34 * i + 22}" font-size="12" fill="currentColor">{v:,}</text>'
        for i, (n, v) in enumerate(rows))
    table = "".join(f'<tr><th scope="row">{html.escape(n)}</th><td>{v:,} {unit}</td></tr>' for n, v in rows)
    return (f'<figure style="margin:1.2rem 0"><svg viewBox="0 0 560 {h}" role="img" aria-label="Bar chart: {html.escape(title)}" style="width:100%;height:auto">{svg}</svg>'
            f'<figcaption class="muted">{html.escape(title)} ({unit})</figcaption></figure>'
            f'<div class="exwrap"><table class="ex"><caption>{html.escape(title)}</caption>{table}</table></div>')


def _h(title, *paras):
    return f"<h2>{title}</h2>" + "".join(f"<p>{p}</p>" for p in paras)


_BIG_POP = [(r[0], r[1]) for r in sorted(ROWS, key=lambda r: -r[1])[:10]]
_BIG_AREA = [(r[0], r[2]) for r in sorted(ROWS, key=lambda r: -r[2])[:10]]
_DENSE = [(r[0], round(r[1] / r[2])) for r in sorted((r for r in ROWS if r[2] and r[1] > 10_000_000), key=lambda r: -r[1] / r[2])[:10]]

CHARTS = {
    "carbon-footprint-calculator":
        _h("What goes into your carbon footprint",
           "A carbon footprint is the total greenhouse gas released because of what you do, written as carbon dioxide equivalent (CO2e). CO2e turns methane, nitrous oxide and carbon dioxide into one number so they can be added. This calculator covers the five parts most households can measure or change: home electricity, home gas, car fuel, flights and food.",
           "It does not count the things you buy, such as furniture, clothes and phones, or your share of public services, construction and farming for export. That is why your result will be lower than the national average per person. Our World in Data gives Australia about 22.8 tonnes of CO2e per person in 2024 for all greenhouse gases, which includes the whole economy. Do not compare the two numbers directly.")
        + _h("Where to find your numbers",
             "<strong>Electricity:</strong> your bill shows kilowatt hours (kWh) for each quarter or month. Add four quarters to get a year. A comparison chart on the bill often shows the daily average: multiply it by 365.",
             "<strong>Gas:</strong> Australian gas bills usually show megajoules (MJ). Add a full year, because winter heating can use far more than summer. If you have no gas, enter 0.",
             "<strong>Car fuel:</strong> enter the litres you personally buy in a normal week. If you know only kilometres, multiply weekly kilometres by your car's litres per 100 km and divide by 100. Our fuel cost calculator can help you check the litres.",
             "<strong>Flights:</strong> add up the kilometres you fly in a year, counting each direction. Sydney to Melbourne and back is about 1,400 km. Sydney to London and back is about 34,000 km, so one long trip can be the biggest item on your list.")
        + _h("The emission factors used",
             "Electricity uses the location based factors for each state, scope 2 plus scope 3, in kg CO2e per kWh: NSW and ACT 0.67, Victoria 0.85, Queensland 0.76, South Australia 0.24, Western Australia 0.55 (south west grid), Tasmania 0.24, Northern Territory 0.68 (Darwin and Katherine grid) and 0.69 for Australia. They come from the National Greenhouse Accounts Factors 2026 as published by Carbonly, a third party.",
             "Petrol is 2.069 kg CO2e per litre, diesel 2.571 kg per litre and natural gas 0.183 kg per kWh of gross energy, from the UK government conversion factors for 2025. They count the fuel burned, not the emissions from producing and delivering it. Flights use the UK factors for an average passenger with the warming effect of high altitude included: 0.229 kg per km for domestic, 0.128 for short haul and 0.153 for long haul. Food uses rounded daily diet figures reported from a 2023 study in Nature Food of about 55,000 UK adults: 10.2 kg CO2e a day for people who eat a lot of meat, 5.4 for those who eat little and 2.5 for vegans. This calculator uses the lower meat figure for Some meat.")
        + _bars("Food emissions by diet, kg CO2e a day", [("Meat most meals", 10.2), ("Some meat", 5.4), ("Vegan", 2.5)], "kg")
        + _h("How to reduce your footprint",
             "Start with the largest part in your result. If it is flights, one trip fewer, a train or a longer stay instead of two short ones makes more difference than small changes at home.",
             "If it is electricity, check what uses the most: heating and cooling, hot water, the second fridge and the clothes dryer. Set the air conditioner a little warmer in summer and cooler in winter, wash in cold water and switch off devices that sit on standby. Rooftop solar or an accredited GreenPower plan can lower the grid share. This calculator does not subtract solar or GreenPower, so enter only the power you import from the grid.",
             "If it is car fuel, combine errands, keep tyres at the right pressure, share rides and use public transport for regular trips. If it is food, eat meat less often and waste less: planning meals and using leftovers costs nothing.")
        + _h("Who uses a carbon footprint calculator",
             "Students use it for school projects, families use it to compare one year with the next and small teams use it to start a conversation before a formal audit. For business reporting you need a full greenhouse gas inventory with current official factors and records you can show. This page is a household estimate, not a certificate, an offset quote or a compliance report."),
    "country-population-calculator":
        _h("The ten countries with the most people",
           "These figures are World Bank estimates for 2025. India and China are far ahead of every other country, each with more than a billion people.")
        + _bars("Most populated countries, 2025", _BIG_POP, "people")
        + _h("How to search for a country",
             "Type the English name, such as Australia, Pakistan or Brazil. Short forms like USA, UK and UAE work too. The first letters are often enough: typing Indon finds Indonesia. If two countries share a start, type more letters. Niger and Nigeria, or Dominica and the Dominican Republic, are different places, so check the country name in the result.",
             "To compare two countries, fill in the second box. The result shows how many times larger one population is than the other. This is useful for school work, market research, travel planning and settling a friendly argument.")
        + _h("Where the numbers come from",
             "The data is the World Bank indicator for total population, published under a Creative Commons Attribution licence. It counts all residents, whatever their legal status, at the middle of the year. Recent years are estimates built from censuses, birth and death records and migration data, so they are revised from time to time.",
             "The list has 217 economies. Some are territories rather than independent states, such as Hong Kong or Puerto Rico, because the World Bank reports them separately. A few places are not listed at all. The share of world total on this page is calculated from the sum of the listed economies.")
        + _h("Why population figures differ between websites",
             "You may see a different number elsewhere. A live population clock adds estimated births and subtracts deaths every second, a census counts one particular night, and the United Nations uses its own model. A difference of one or two per cent between good sources is normal. When you quote a figure, name the source and the year, for example: World Bank, 2025.",
             "For Australia, the Australian Bureau of Statistics publishes quarterly estimates and figures for states, cities and suburbs. Use it when you need anything smaller than a whole country. This calculator does not list cities or states.")
        + _h("Population, density and size",
             "A big population does not mean a crowded country. Australia has a large land area and few people per square kilometre, while Bangladesh has many times more people on a much smaller area. The result shows density next to the population so you can see both at once. For your own numbers, such as a town, a building or a classroom, use the population density calculator."),
    "country-area-calculator":
        _h("The ten largest countries by area",
           "Russia is the largest country by a wide margin. Surface area includes land and inland water such as lakes and rivers. Figures are from the World Bank.")
        + _bars("Largest countries by surface area", _BIG_AREA, "km²")
        + _h("How to read country area figures",
             "A square kilometre is a square one kilometre on each side, equal to 100 hectares or about 0.386 square miles. Large numbers are hard to picture, so the result also compares each country with Australia, which covers about 7.7 million square kilometres. A value of 0.1 times means the country is about a tenth of the size of Australia.",
             "Type a second country to compare any two directly. This answers questions such as how many times the United Kingdom fits into Australia, or whether Pakistan is bigger than Turkey.")
        + _h("Why sources disagree about size",
             "Area figures change with what is counted. Land area leaves out inland water. Total or surface area includes it. Some lists also include coastal waters, and several borders are disputed, which is why China and the United States swap places between lists. For school or research work, state which measure and source you used. This page uses World Bank surface area.",
             "Maps can also mislead. The common Mercator projection stretches places far from the equator, so Greenland looks similar to Africa although Africa is many times larger. Numbers are a fairer way to compare than a flat map.")
        + _h("Uses for country area",
             "Students use area with population to work out density. Travellers use it to judge how long it may take to cross a country. Businesses use it when planning delivery zones or field teams. Writers use a comparison to make a distance feel real, for instance saying a region is about the size of a familiar country.",
             "Area alone says nothing about how much land people can live on. Deserts, mountains and ice can make up much of a large country, and most Australians live near the coast.")
        + _h("Converting the units",
             "To turn square kilometres into square miles, divide by 2.59. To get hectares, multiply by 100. To get acres, multiply square kilometres by about 247. For rooms, gardens and building blocks, the area converter and area calculator are better tools than this one."),
    "population-density-calculator":
        _h("The population density formula",
           "Population density = number of people ÷ area. If 12,000 people live in a suburb of 6 square kilometres, the density is 12,000 ÷ 6 = 2,000 people per square kilometre. Choose your area unit and the calculator converts it for you, so you can enter hectares from a planning document or square miles from an American source.",
           "The result also shows square metres per person. It is the same fact turned around and is often easier to picture, although it does not mean each person has that much private space.")
        + _h("Densest large countries",
             "Among countries with more than ten million people, these have the most people per square kilometre, using World Bank population for 2025 and surface area.")
        + _bars("People per square kilometre", _DENSE, "per km²")
        + _h("Types of population density",
             "<strong>Arithmetic density</strong> is all people divided by all area. This is what this calculator gives. <strong>Physiological density</strong> divides people by arable land, which shows pressure on farmland. <strong>Agricultural density</strong> divides farmers by arable land. <strong>Urban density</strong> counts only the built up area of a city, so it is far higher than the figure for the whole metropolitan boundary.",
             "You can get any of these from the same calculator: put the matching people and the matching area in the two boxes.")
        + _h("What density tells you, and what it does not",
             "Density helps when planning schools, public transport, health services and shops. It is used in geography and biology classes, where the same formula applies to plants or animals in a sample plot.",
             "An average can hide large differences. A country can have a low density overall while most people live in a few crowded cities. Boundaries matter too: drawing a city limit around parkland or water lowers the figure although the streets feel just as busy. Compare places measured the same way, and write down the area you used.")
        + _h("Worked questions for school",
             "A town has 45,000 people on 150 square kilometres: the density is 300 people per square kilometre. To find the population from density, multiply density by area. To find the area, divide population by density. In a field study, count the organisms in several equal squares, take the average, then divide by the size of one square."),
    "days-until-christmas-calculator":
        _h("How the Christmas countdown works",
           "Christmas Day is 25 December every year. The calculator takes today's date from your device and counts the days to the next 25 December. Today is not counted and Christmas Day is, so on 24 December the answer is 1 and on 25 December it is 0. From 26 December it starts counting to next year.",
           "Searching for how many sleeps until Christmas? It is the same number as the days to go. The result also splits the time into weeks, weekdays and weekend days, which is handy when you can only shop or decorate on weekends.")
        + _h("Other events you can count down to",
             "Choose Christmas Eve, New Year's Day, Australia Day, Valentine's Day, Easter Sunday or Halloween from the list. Easter moves each year because it follows the first full moon on or after the spring equinox of the northern hemisphere, as set by the church calendar. The calculator works it out for any year. For a birthday, wedding, exam or holiday of your own, use the countdown calculator and pick any date.")
        + _bars("Fixed gaps between events in a normal year", [("Halloween to Christmas", 55), ("Christmas to New Year", 7), ("New Year to Valentine's", 44), ("Christmas to Australia Day", 32)], "days")
        + _h("A simple Christmas planning timeline",
             "<strong>Eight weeks before:</strong> set a budget, list the people you buy for and book travel if you have not. <strong>Six weeks before:</strong> order anything that ships from overseas and book the venue or table. <strong>Four weeks before:</strong> send cards and plan the menu.",
             "<strong>Two weeks before:</strong> finish gifts that need posting, check your decorations and lights, and order special food. <strong>One week before:</strong> wrap presents, clean the guest room and shop for long lasting food. <strong>The last two days:</strong> buy fresh produce and prepare what can be made ahead.",
             "Australia Post and couriers publish their own Christmas sending dates each year. Check them rather than relying on the countdown, because delivery takes longer in December.")
        + _h("Christmas in Australia",
             "In Australia Christmas falls in summer, so many families plan cold food, seafood, salads and time outdoors. Boxing Day on 26 December and New Year's Day are public holidays, and when a holiday falls on a weekend a weekday is usually given instead. Public holidays differ between states, so check your state government's list before planning around them.")
        + _h("Using the countdown at school and work",
             "Teachers use a countdown for calendar maths: how many weeks and days are left, and how many school days. Teams use it to set the last order date and the last working day. Remember that the weekday count here does not remove public holidays or your own leave, so subtract those yourself. The business days calculator can help with that."),
}


def guides(g):
    """Guide entries, built with calcguides.g so they match the other calculators."""
    return [
        g("carbon-footprint-calculator", "Carbon Footprint Calculator Australia: Home, Car, Flights",
          "Free carbon footprint calculator for Australia: estimate your yearly CO2e from electricity, gas, petrol, flights and food, with sources.",
          ["carbon footprint calculator", "carbon footprint calculator Australia", "how to calculate my carbon footprint", "household carbon footprint calculator", "carbon footprint calculator for students", "free carbon calculator", "CO2 calculator"],
          ["A carbon footprint calculator estimates how much greenhouse gas your daily life causes in a year. Enter a few figures from your bills and travel, and it shows the total and which part is largest.",
           "This one is made for Australian households: it uses a different electricity factor for each state, litres of fuel as you buy them and gas in megajoules as your bill shows it. Nothing you type leaves your device."],
          ["Choose your <strong>state</strong> and the number of people at home.", "Enter a year of <strong>electricity</strong> and <strong>gas</strong> for the whole home.", "Enter your weekly <strong>fuel</strong> and yearly <strong>flight kilometres</strong>.", "Choose your <strong>food</strong> pattern and read the result."],
          ["<strong>Your total a year</strong> is in tonnes of CO2e. Home electricity and gas are shared between the people in the home; car fuel, flights and food are counted as your own.",
           "<strong>Biggest part</strong> shows where a change would matter most. Use the result to compare your own years, not to rank yourself against another calculator, because each one includes different things."],
          ["Entering a quarterly bill as a full year.", "Entering the whole family's fuel as yours.", "Counting flights one way only.", "Comparing this result with a national figure that includes the whole economy."],
          [("What is a good carbon footprint?", "Lower than last year is a useful goal. There is no single official target for a household, and calculators include different things."),
           ("How do I calculate my carbon footprint?", "Multiply each activity, such as kWh or litres, by its emission factor and add the results. The calculator does this for you."),
           ("Why do calculators give different answers?", "They use different factors and include different activities, so totals for the same home can differ a lot."),
           ("Does it include solar panels?", "Enter only the electricity you import from the grid. Solar you use yourself is then already left out."),
           ("Does it include what I buy?", "No. Clothes, electronics, furniture and services are not included."),
           ("How can I measure my carbon footprint without bills?", "Use typical figures to get a rough answer, then replace them with your bill totals when you find them. A year of real bills is far more useful than a guess."),
           ("Is there a free carbon footprint calculator for students?", "Yes, this one is free with no sign up. Students can enter a household and see how each part changes the total."),
           ("Is my data saved?", "No. The sum runs in your browser.")],
          ["electricity-cost-calculator", "fuel-consumption-calculator", "fuel-cost-calculator", "ev-charging-cost-calculator"],
          ex={}, ex_note="A two person home in New South Wales with one petrol car:"),
        g("country-population-calculator", "Country Population Calculator: Type a Country Name",
          "Country population calculator: type any country to see its 2025 population, world rank, share, area and density, and compare two countries.",
          ["country population calculator", "population of a country", "how many people live in", "population by country", "world population by country", "compare country populations"],
          ["How many people live in India, the United States or Australia? Type a country name and the answer appears with its world rank, its share of the listed total and how crowded it is.",
           "Add a second country to compare them. The figures are World Bank estimates for 2025, so every country is measured the same way."],
          ["Type a <strong>country name</strong> in the first box.", "Optional: type a <strong>second country</strong> to compare.", "Read population, rank, share and density."],
          ["<strong>Population rank</strong> counts from the largest, so 1 is the most populated. <strong>Share of world total</strong> is the country's part of all listed economies added together.",
           "<strong>Times as many people</strong> appears when you compare: 2 means double, 0.5 means half."],
          ["Treating a yearly estimate as a live count.", "Mixing figures from different years or sources.", "Confusing Niger with Nigeria or Congo with DR Congo."],
          [("Which country has the most people?", f"{_BIG_POP[0][0]}, followed by {_BIG_POP[1][0]}, in the World Bank figures for 2025."),
           ("What is the population of Australia?", f"About {[r for r in ROWS if r[0] == 'Australia'][0][1] / 1e6:.1f} million in the World Bank estimate for 2025."),
           ("Can I search for a city?", "No. The list covers countries and some territories only."),
           ("Is this a live population counter?", "No. It shows the yearly estimate."),
           ("Why is a country missing?", "The World Bank does not report every place separately."),
           ("Can I compare two countries?", "Yes. Use the second box.")],
          ["country-area-calculator", "population-density-calculator", "percentage-calculator"],
          ex={"c": "Australia", "c2": "New Zealand"}, ex_note="Australia compared with New Zealand:"),
        g("country-area-calculator", "Country Area Calculator: How Big Is Each Country?",
          "Country area calculator: type a country to see its size in km2, square miles and hectares, its world rank and a comparison with another.",
          ["country area calculator", "area of countries", "how big is Australia", "countries by size", "largest countries by area", "compare country sizes", "country land area in km2"],
          ["How big is a country? Type its name to get the area in square kilometres, square miles and hectares, with its rank among the listed economies.",
           "Every result is compared with Australia, and you can add a second country for a direct comparison."],
          ["Type a <strong>country name</strong>.", "Optional: add a <strong>second country</strong>.", "Read the area, rank and comparison."],
          ["<strong>Area rank</strong> starts at 1 for the largest. <strong>Compared with Australia</strong> of 2 means twice as large.",
           "Surface area includes inland water, so it can be a little higher than a land area figure you see elsewhere."],
          ["Mixing land area with total area.", "Judging size from a flat world map.", "Reading hectares as acres."],
          [("Which is the largest country?", f"{_BIG_AREA[0][0]}, by surface area."),
           ("Is Australia bigger than India?", "Yes, by more than two times in surface area."),
           ("How many square miles is a square kilometre?", "About 0.386."),
           ("Why is another website's figure different?", "It may use land area only, include coastal water or treat a disputed border differently."),
           ("Can I see states or provinces?", "No. Only countries and some territories."),
           ("Does size decide population?", "No. Many large countries have few people.")],
          ["country-population-calculator", "population-density-calculator", "area-converter", "area-calculator"],
          ex={"c": "Australia", "c2": "United Kingdom"}, ex_note="Australia compared with the United Kingdom:"),
        g("population-density-calculator", "Population Density Calculator: People per km2",
          "Population density calculator: enter people and area to get density per km2 and per square mile, with the formula and worked examples.",
          ["population density calculator", "population density formula", "people per square kilometre", "population density per square mile", "how to calculate population density", "density calculator geography"],
          ["Population density tells you how many people live on each unit of area. Enter a number of people and an area in square kilometres, square miles or hectares.",
           "It works for a country, a suburb, an event space or a field study, as long as the people and the area describe the same place."],
          ["Enter the <strong>number of people</strong>.", "Enter the <strong>area</strong> and choose its unit.", "Read the density in two units."],
          ["<strong>People per km²</strong> is the standard figure in most of the world. <strong>People per square mile</strong> is common in the United States.",
           "<strong>Square metres per person</strong> is the average space each person would have if the whole area were divided equally."],
          ["Using a different boundary for people and area.", "Entering hectares as square kilometres.", "Treating the average as how people are actually spread."],
          [("What is the formula for population density?", "People divided by area."),
           ("How do I find population from density?", "Multiply density by area."),
           ("How do I convert per km2 to per square mile?", "Multiply by 2.59."),
           ("What is a high density?", "It depends on what you compare: a city centre is far denser than a whole country."),
           ("Can I use it for animals or plants?", "Yes. The formula is the same."),
           ("Does water count as area?", "It depends on your source. Use the same rule for every place you compare.")],
          ["country-population-calculator", "country-area-calculator", "area-converter"],
          ex={"pop": 12000, "area": 6, "unit": "km"}, ex_note="12,000 people on 6 square kilometres:"),
        g("days-until-christmas-calculator", "Days Until Christmas: Countdown Calculator",
          "How many days until Christmas? See the days, weeks, weekdays and weekends left, plus countdowns to New Year, Easter, Australia Day and more.",
          ["how many days until christmas", "days until christmas", "countdown to christmas", "how many sleeps until christmas", "weeks until christmas", "days until new year", "days until easter", "event countdown calculator"],
          ["This countdown answers the question how many days until Christmas using today's date on your device, so it stays right every day of the year.",
           "Switch the event to count down to New Year, Easter, Australia Day, Valentine's Day or Halloween, or set a start date of your own for planning."],
          ["Choose an <strong>event</strong>. Christmas Day is selected first.", "Leave the date empty to count from today.", "Read days, weeks, weekdays and weekend days."],
          ["<strong>Days to go</strong> does not count today but does count the event day. <strong>Hours</strong> is the number of days times 24, not a live clock.",
           "<strong>Weekdays left</strong> are Monday to Friday and include public holidays."],
          ["Counting today and the event day both.", "Forgetting that weekdays include public holidays.", "Leaving shopping until the delivery cut off has passed."],
          [("How many days until Christmas?", "Look at Days to go above: it is worked out from today's date each time you open the page."),
           ("What day of the week is Christmas?", "The result shows it under Day of the week."),
           ("How many sleeps until Christmas?", "The same as the number of days."),
           ("How many weekends are left?", "Halve the weekend days for a rough number of weekends."),
           ("Does it work for next year?", "Yes. From 26 December it counts to the following Christmas."),
           ("Can I count to my own date?", "Use the countdown calculator for any date.")],
          ["countdown-calculator", "date-calculator", "business-days-calculator", "day-of-the-week-calculator"],
          ex={"event": "christmas", "day": "2026-12-01"}, ex_note="Counting from 1 December 2026:"),
    ]


SOURCES = {
 "carbon-footprint-calculator": [
  [
   "UK government greenhouse gas conversion factors 2025",
   "https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2025"
  ],
  [
   "Carbonly: electricity emission factors by Australian state",
   "https://carbonly.ai/reference/electricity-factors"
  ],
  [
   "Our World in Data: Australia CO2 emissions",
   "https://ourworldindata.org/co2/country/australia"
  ],
  [
   "Scarborough and others, Nature Food 2023: diets and environment",
   "https://doi.org/10.1038/s43016-023-00795-w"
  ]
 ],
 "country-population-calculator": [
  [
   "World Bank: population, total",
   "https://data.worldbank.org/indicator/SP.POP.TOTL"
  ]
 ],
 "country-area-calculator": [
  [
   "World Bank: surface area",
   "https://data.worldbank.org/indicator/AG.SRF.TOTL.K2"
  ]
 ],
 "population-density-calculator": [
  [
   "World Bank: population, total",
   "https://data.worldbank.org/indicator/SP.POP.TOTL"
  ],
  [
   "World Bank: surface area",
   "https://data.worldbank.org/indicator/AG.SRF.TOTL.K2"
  ]
 ]
}


# ---------- look-up tables people search for, worked out from the same data ----------

_WANTED = ("Australia", "New Zealand", "United States", "United Kingdom", "Canada", "India", "China", "Pakistan", "Bangladesh", "Indonesia",
           "Japan", "Germany", "France", "Italy", "Brazil", "Nigeria", "Egypt Arab Republic", "Egypt", "Philippines", "Vietnam",
           "United Arab Emirates", "Saudi Arabia", "South Africa", "Singapore")
_BY = {r[0]: r for r in ROWS}
_PICK = [_BY[n] for n in _WANTED if n in _BY]


def _table(title, head, rows):
    return (f'<div class="exwrap"><table class="ex"><caption>{title}</caption><tr>' + "".join(f'<th scope="col">{x}</th>' for x in head) + "</tr>"
            + "".join('<tr><th scope="row">' + html.escape(str(r[0])) + "</th>" + "".join(f"<td>{html.escape(str(x))}</td>" for x in r[1:]) + "</tr>" for r in rows) + "</table></div>")


CHARTS["country-population-calculator"] += (
    _h("Population of popular countries",
       "These are the countries people look up most often, such as the population of the USA, India, Canada or Australia. Rank 1 is the most populated of the listed economies.")
    + _table("Population, 2025", ("Country", "People", "Rank"), [(r[0], f"{r[1]:,}", sum(x[1] > r[1] for x in ROWS) + 1) for r in sorted(_PICK, key=lambda r: -r[1])])
    + _h("Using population figures in school work and business",
         "A raw total answers how many people live somewhere, but a comparison usually says more. Saying one country has about ten times as many people as another is easier to remember than two long numbers. Round sensibly: about 27.6 million is clearer than every digit, and no yearly estimate is exact to the last person.",
         "For a market or project, population is only a first step. Age, income, internet use, language and where people live all change how many of them you can reach. Check the national statistics office for those details before making a decision that costs money."))

CHARTS["country-area-calculator"] += (
    _h("Area of popular countries",
       "Use this table to answer questions such as how big Australia is, or whether Canada is larger than China or the United States in this dataset.")
    + _table("Surface area", ("Country", "km²", "Square miles", "Rank"),
             [(r[0], f"{r[2]:,}", f"{round(r[2] / 2.589988):,}", sum(x[2] > r[2] for x in ROWS) + 1) for r in sorted(_PICK, key=lambda r: -r[2]) if r[2]])
    + _h("Picturing a large area",
         "Break the number into a shape. A country of 1,000,000 square kilometres is equal to a square 1,000 km on each side. One of 250,000 square kilometres is equal to a square 500 km on each side. Real borders are not square, so this shows size only, not the distance between the two ends of a country.",
         "To estimate the side of an equal square for any result, take the square root of the area in square kilometres. For Australia that is about 2,780 km."))

CHARTS["population-density-calculator"] += (
    _h("Population density of popular countries",
       "People per square kilometre, from the same World Bank population and surface area figures. Use it to check your own answer or to compare a town with a whole country.")
    + _table("Density, 2025", ("Country", "People per km²", "People per square mile"),
             [(r[0], f"{r[1] / r[2]:,.1f}", f"{r[1] / r[2] * 2.589988:,.0f}") for r in sorted(_PICK, key=lambda r: -r[1] / r[2] if r[2] else 0) if r[2]])
    + _h("Common unit mix ups",
         "One square kilometre is 100 hectares and about 247 acres. One square mile is about 2.59 square kilometres, so a density per square mile is a bigger number than the same density per square kilometre. If an answer looks 100 times too large or too small, check whether hectares were entered as square kilometres.",
         "Floor space is a different measure. Offices, classrooms and event venues are planned in square metres per person, with their own safety limits set by local rules. Do not use this country style average to decide how many people a room may hold."))


def _xmas_rows():
    out = []
    for y in range(2026, 2032):
        a, b, c = y % 19, y // 100, y % 100
        h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
        l = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
        n = h + l - 7 * ((a + 11 * h + 22 * l) // 451) + 114
        out.append((y, datetime.date(y, 12, 25).strftime("%A"), datetime.date(y, n // 31, n % 31 + 1).strftime("%d %B").lstrip("0")))
    return out


CHARTS["days-until-christmas-calculator"] += (
    _h("What day is Christmas in the next few years?",
       "Plan leave and travel early with this list of the weekday of Christmas Day, together with the date of Easter Sunday.")
    + _table("Christmas and Easter", ("Year", "Christmas Day falls on", "Easter Sunday"), _xmas_rows())
    + _h("Decorate before the day", 'Making something this week? See our <a href="../guides/christmas-diy-decorations.html">Christmas DIY decorations for an Australian summer</a>.')
    + _h("Countdown ideas for home",
         "Children often find a number easier than a calendar. Write today's days to go on a fridge note and change it each morning, or make a paper chain with one link for each day. An advent calendar usually starts on 1 December and ends on Christmas Eve.",
         "Spread the jobs across the weekends the calculator shows: one for gifts, one for cards and decorations and one for food planning. A short list each week is easier than one crowded week at the end of December."))


CHARTS["age-calculator"] = (
    _h("How to calculate your age from your date of birth",
       "To work out an exact age by hand, count in three steps. First count the whole years from your birth date to your most recent birthday. Then count the whole months from that birthday. Last, count the days left over. The calculator above does the same thing and handles the different month lengths for you.",
       "<strong>Example:</strong> someone born on 15 June 1995, checked on 12 December 2026, has had their 31st birthday on 15 June 2026. From then to 15 November 2026 is five whole months, and from 15 November to 12 December is 27 days. The exact age is 31 years, 5 months and 27 days.",
       "A quick shortcut for the years only: subtract the birth year from the current year, then take away one if this year's birthday has not happened yet. In the example, 2026 minus 1995 is 31, and the birthday in June has passed, so the age stays 31.")
    + _h("How old am I if I was born in this year?",
         "This table shows the age a person turns during 2026 and during 2027. Before the birthday in that year, the person is one year younger than the figure shown.")
    + _table("Age by year of birth", ("Born in", "Turns in 2026", "Turns in 2027"),
             [(y, 2026 - y, 2027 - y) for y in (1950, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995, 1998, 2000, 2002, 2005, 2008, 2010, 2012, 2015, 2018, 2020)])
    + _h("Age in months, weeks, days and hours",
         "Some forms and many parents count in smaller units. A baby's age is usually given in weeks for the first few months and then in months. Twelve months make one year, so a child of 2 years and 3 months is 27 months old. For weeks, divide the total days lived by seven. For hours, multiply total days by 24, which gives a close figure without the time of birth.",
         "The total days line above is the easiest place to start. A year has about 365.25 days on average because of leap years, so dividing total days by 365.25 gives an approximate age in years with a decimal.")
    + _h("Day milestones worth celebrating",
         "Round numbers of days make a fun extra celebration. Use the date calculator to add one of these numbers to a date of birth and see when the milestone falls.")
    + _table("Days lived and rough age", ("Days", "About"),
             [("1,000", "2 years and 9 months"), ("5,000", "13 years and 8 months"), ("10,000", "27 years and 4 months"), ("15,000", "41 years"), ("20,000", "54 years and 9 months"), ("25,000", "68 years and 5 months"), ("30,000", "82 years")])
    + _h("Leap day birthdays",
         "A person born on 29 February has that exact date only once in four years. The leap year rule is that a year divisible by four is a leap year, except years ending in 00, which must also divide by 400. So 2000 and 2028 are leap years, while 2100 is not. In other years people choose to celebrate on 28 February or 1 March. Some laws and organisations set their own rule, so check the one that applies when it matters.")
    + _h("When an exact age matters",
         "School entry, sports age groups, job applications, insurance quotes, concession cards and retirement planning often depend on your age on a particular date, not your age today. Put that date in the age on box. For example, a sports club may group players by their age on 31 December, while a school may use a cut off date in the middle of the year.",
         "Always read the organisation's own rule and keep your official documents. This calculator is a helper for counting, not proof of age.")
    + _h("Comparing two ages",
         "To find the age gap between two people, enter the older person's date of birth and put the younger person's date of birth in the age on box. The result is the exact gap in years, months and days. The gap never changes, although the ratio between the two ages does: a four year old is twice the age of a two year old, but at 40 and 38 they are almost the same.")
    + _h("Privacy when you use an age calculator",
         "A date of birth is personal information. This tool works out your age inside your own browser, so the date is not sent to us or stored. Close or reset the page to clear it. Be careful with websites that ask for your date of birth together with your name, address or identity numbers, and do not share those details just to find out an age.")
    + _h("Different ways of counting age",
         "Most countries, including Australia, count completed years: you are 0 at birth and turn 1 on your first birthday. Some East Asian traditions have counted a newborn as 1 and added a year at the new year. South Korea moved its official age to the international system in 2023. This calculator uses completed years."))
