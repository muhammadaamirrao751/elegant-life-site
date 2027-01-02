"""Guides for every calculator: keywords, how-to, how to read the result, a worked example, mistakes, FAQ.

Content lives in calcguides_*.py (one list `G` each). Worked examples are NOT typed by hand: calcexamples.py runs
the page's own calculator code on the inputs given in `ex` and saves the answers in calcexamples.json.
"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.join(HERE, "calcexamples.json")


def g(slug, title, desc, kws, intro, steps, read, mistakes, faq, related, ex=None, ex_note="", source=None):
    return dict(slug=slug, title=title, desc=desc, kws=kws, intro=intro, steps=steps, read=read, mistakes=mistakes,
                faq=faq, related=related, ex=ex, ex_note=ex_note, source=source)


# Further reading: only pages that answered with HTTP 200 when checked on 12 Dec 2026. The label says what the page is, nothing more.
MS = "https://moneysmart.gov.au/"
INV = "https://www.investor.gov/"
SOURCES = {
    "debt-consolidation-calculator": [('Moneysmart (Australian Government): debt consolidation', 'https://moneysmart.gov.au/managing-debt/debt-consolidation-and-refinancing')],
    "emergency-fund-calculator": [('Moneysmart (Australian Government): save for an emergency fund', 'https://moneysmart.gov.au/saving/save-for-an-emergency-fund')],
    "term-deposit-calculator": [('Moneysmart (Australian Government): term deposits', 'https://moneysmart.gov.au/saving/term-deposits')],
    "lean-body-mass-calculator": [('Wikipedia: lean body mass', 'https://en.wikipedia.org/wiki/Lean_body_mass')],
    "waist-to-hip-ratio-calculator": [('Wikipedia: waist to hip ratio', 'https://en.wikipedia.org/wiki/Waist%E2%80%93hip_ratio')],
    "race-time-calculator": [('Wikipedia: Peter Riegel', 'https://en.wikipedia.org/wiki/Peter_Riegel')],
    "week-number-calculator": [('Wikipedia: ISO week date', 'https://en.wikipedia.org/wiki/ISO_week_date')],
    "time-zone-converter": [('Wikipedia: time in Australia', 'https://en.wikipedia.org/wiki/Time_in_Australia')],
    "area-converter": [('NIST: unit conversion', 'https://www.nist.gov/pml/owm/metric-si/unit-conversion')],
    "volume-converter": [('NIST: unit conversion', 'https://www.nist.gov/pml/owm/metric-si/unit-conversion')],
    "speed-converter": [('NIST: unit conversion', 'https://www.nist.gov/pml/owm/metric-si/unit-conversion')],
    "data-storage-converter": [('NIST: prefixes for binary multiples', 'https://physics.nist.gov/cuu/Units/binary.html')],
    "kg-to-stone-converter": [('Wikipedia: stone (unit)', 'https://en.wikipedia.org/wiki/Stone_(unit)')],
    "density-calculator": [('Wikipedia: density', 'https://en.wikipedia.org/wiki/Density')],
    "half-life-calculator": [('Wikipedia: half-life', 'https://en.wikipedia.org/wiki/Half-life')],
    "resistor-colour-code-calculator": [('Wikipedia: electronic colour code', 'https://en.wikipedia.org/wiki/Electronic_color_code')],
    "extra-repayment-calculator": [('Moneysmart (Australian Government): paying off your mortgage faster', 'https://moneysmart.gov.au/home-loans/pay-off-your-mortgage-faster')],
    "mortgage-payoff-calculator": [('Moneysmart (Australian Government): home loans', 'https://moneysmart.gov.au/home-loans')],
    "refinance-calculator": [('Moneysmart (Australian Government): switching home loans', 'https://moneysmart.gov.au/home-loans/switching-home-loans')],
    "debt-payoff-calculator": [('Moneysmart (Australian Government): get debt under control', 'https://moneysmart.gov.au/managing-debt/get-debt-under-control'), ('National Debt Helpline', 'https://ndh.org.au/')],
    "budget-calculator": [('Moneysmart (Australian Government): budgeting', 'https://moneysmart.gov.au/budgeting')],
    "waist-to-height-ratio-calculator": [('NICE: identifying overweight and obesity', 'https://www.nice.org.uk/guidance/ng246')],
    "one-rep-max-calculator": [('Wikipedia: one-repetition maximum', 'https://en.wikipedia.org/wiki/One-repetition_maximum')],
    "steps-to-distance-calculator": [('Wikipedia: pedometer', 'https://en.wikipedia.org/wiki/Pedometer')],
    "cooking-converter-calculator": [('Wikipedia: cooking weights and measures', 'https://en.wikipedia.org/wiki/Cooking_weights_and_measures')],
    "oven-temperature-converter": [('Wikipedia: gas mark', 'https://en.wikipedia.org/wiki/Gas_mark')],
    "business-days-calculator": [('Fair Work Ombudsman: public holidays', 'https://www.fairwork.gov.au/employment-conditions/public-holidays')],
    "length-converter": [('NIST: unit conversion', 'https://www.nist.gov/pml/owm/metric-si/unit-conversion')],
    "weight-converter": [('NIST: unit conversion', 'https://www.nist.gov/pml/owm/metric-si/unit-conversion')],
    "temperature-converter": [('NIST: SI units, temperature', 'https://www.nist.gov/pml/owm/si-units-temperature')],
    "cm-to-feet-converter": [('NIST: unit conversion', 'https://www.nist.gov/pml/owm/metric-si/unit-conversion')],
    "flooring-calculator": [("Wikipedia: flooring", "https://en.wikipedia.org/wiki/Flooring")],
    "soil-calculator": [("Wikipedia: soil", "https://en.wikipedia.org/wiki/Soil")],
    "paver-calculator": [("Wikipedia: paving", "https://en.wikipedia.org/wiki/Pavement_(architecture)")],
    "brick-calculator": [("Wikipedia: brickwork", "https://en.wikipedia.org/wiki/Brickwork")],
    "decking-calculator": [("Wikipedia: decks", "https://en.wikipedia.org/wiki/Deck_(building)")],
    "circle-calculator": [("Wikipedia: circle", "https://en.wikipedia.org/wiki/Circle")],
    "pythagorean-theorem-calculator": [("Wikipedia: Pythagorean theorem", "https://en.wikipedia.org/wiki/Pythagorean_theorem")],
    "quadratic-formula-calculator": [("Wikipedia: quadratic formula", "https://en.wikipedia.org/wiki/Quadratic_formula")],
    "roman-numeral-converter": [("Wikipedia: Roman numerals", "https://en.wikipedia.org/wiki/Roman_numerals")],
    "break-even-calculator": [("Wikipedia: break-even point", "https://en.wikipedia.org/wiki/Break-even_point")],
    "electricity-cost-calculator": [("Wikipedia: kilowatt-hour", "https://en.wikipedia.org/wiki/Kilowatt-hour")],
    "ohms-law-calculator": [("Wikipedia: Ohm's law", "https://en.wikipedia.org/wiki/Ohm%27s_law")],
    "fuel-consumption-calculator": [("Wikipedia: fuel economy in cars", "https://en.wikipedia.org/wiki/Fuel_economy_in_automobiles")],
    "ev-charging-cost-calculator": [("Wikipedia: charging stations", "https://en.wikipedia.org/wiki/Charging_station")],
    "unit-price-calculator": [("Wikipedia: unit price", "https://en.wikipedia.org/wiki/Unit_price")],
    "gst-calculator": [("Australian Taxation Office: GST", "https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst")],
    "mortgage-calculator": [("Moneysmart (Australian Government): mortgage calculator", MS + "home-loans/mortgage-calculator")],
    "loan-calculator": [("Moneysmart (Australian Government): personal loans", MS + "loans/personal-loans")],
    "interest-calculator": [("Moneysmart (Australian Government): compound interest", MS + "saving/compound-interest")],
    "retirement-calculator": [("Moneysmart (Australian Government): retirement planner", MS + "retirement-income/retirement-planner"),
                              ("Moneysmart (Australian Government): superannuation calculator", MS + "how-super-works/superannuation-calculator")],
    "investment-calculator": [("Investor.gov (US SEC): compound interest calculator", INV + "financial-tools-calculators/calculators/compound-interest-calculator")],
    "compound-interest-calculator": [("Investor.gov (US SEC): compound interest", INV + "introduction-investing/investing-basics/glossary/compound-interest"),
                                     ("Moneysmart (Australian Government): compound interest calculator", MS + "budgeting/compound-interest-calculator")],
    "finance-calculator": [("Investor.gov (US SEC): compound interest", INV + "introduction-investing/investing-basics/glossary/compound-interest")],
    "inflation-calculator": [("Reserve Bank of Australia: inflation", "https://www.rba.gov.au/inflation/")],
    "income-tax-calculator": [("Australian Taxation Office: tax rates for Australian residents", "https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents")],
    "savings-calculator": [("Moneysmart (Australian Government): savings goals calculator", MS + "saving/savings-goals-calculator")],
    "credit-card-payoff-calculator": [("Moneysmart (Australian Government): credit card calculator", MS + "credit-cards/credit-card-calculator")],
    "down-payment-calculator": [("Moneysmart (Australian Government): buying a house", MS + "home-loans/buying-a-house")],
    "tdee-calculator": [("NHS: understanding calories", "https://www.nhs.uk/live-well/healthy-weight/managing-your-weight/understanding-calories/")],
    "macro-calculator": [("Australian Government and NHMRC: macronutrient balance", "https://www.eatforhealth.gov.au/nutrient-reference-values/chronic-disease/macronutrient-balance")],
    "protein-calculator": [("Australian Government and NHMRC: protein reference values", "https://www.eatforhealth.gov.au/nutrient-reference-values/nutrients/protein"),
                           ("International Society of Sports Nutrition: protein and exercise", "https://pubmed.ncbi.nlm.nih.gov/28642676/")],
    "calories-burned-calculator": [("Compendium of Physical Activities (2024 adult MET values)", "https://pacompendium.com/adult-compendium/")],
    "target-heart-rate-calculator": [("MedlinePlus (US National Library of Medicine): exercise and your heart", "https://medlineplus.gov/ency/patientinstructions/000763.htm"),
                                     ("CDC: measuring physical activity intensity", "https://www.cdc.gov/physical-activity-basics/measuring/index.html")],
    "ovulation-calculator": [("NHS: fertility in the menstrual cycle", "https://www.nhs.uk/conditions/periods/fertility-in-the-menstrual-cycle/")],
    "period-calculator": [("NHS: periods", "https://www.nhs.uk/conditions/periods/")],
    "average-calculator": [("Wikipedia: average", "https://en.wikipedia.org/wiki/Average")],
    "area-calculator": [("Wikipedia: area", "https://en.wikipedia.org/wiki/Area")],
    "volume-calculator": [("Wikipedia: volume", "https://en.wikipedia.org/wiki/Volume")],
    "ratio-calculator": [("Wikipedia: ratio", "https://en.wikipedia.org/wiki/Ratio")],
    "lcm-gcf-calculator": [("Wikipedia: least common multiple", "https://en.wikipedia.org/wiki/Least_common_multiple")],
    "rounding-calculator": [("Wikipedia: rounding", "https://en.wikipedia.org/wiki/Rounding")],
    "square-footage-calculator": [("Wikipedia: square foot", "https://en.wikipedia.org/wiki/Square_foot")],
    "fuel-cost-calculator": [("Wikipedia: fuel economy in cars", "https://en.wikipedia.org/wiki/Fuel_economy_in_automobiles")],
    "day-of-the-week-calculator": [("Wikipedia: working out the day of the week", "https://en.wikipedia.org/wiki/Determination_of_the_day_of_the_week")],
    "speed-calculator": [("Wikipedia: speed", "https://en.wikipedia.org/wiki/Speed")],
    "tile-calculator": [("Wikipedia: tiles", "https://en.wikipedia.org/wiki/Tile")],
    "mulch-calculator": [("Wikipedia: mulch", "https://en.wikipedia.org/wiki/Mulch")],
    "gravel-calculator": [("Wikipedia: gravel", "https://en.wikipedia.org/wiki/Gravel")],
    "sleep-calculator": [("CDC: about sleep", "https://www.cdc.gov/sleep/about/index.html")],
    "salary-calculator": [("Fair Work Ombudsman: minimum wages", "https://www.fairwork.gov.au/pay-and-wages/minimum-wages")],
    "ideal-weight-calculator": [("NHS: calculate your body mass index (BMI)", "https://www.nhs.uk/health-assessment-tools/calculate-your-body-mass-index/")],
    "body-fat-calculator": [("NHS: calculate your body mass index (BMI)", "https://www.nhs.uk/health-assessment-tools/calculate-your-body-mass-index/")],
    "pregnancy-calculator": [("ACOG: methods for estimating the due date", "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date"),
                             ("NHS: week-by-week guide to pregnancy", "https://www.nhs.uk/pregnancy/week-by-week/")],
    "pregnancy-conception-calculator": [("ACOG: methods for estimating the due date", "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date")],
    "due-date-calculator": [("ACOG: methods for estimating the due date", "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date"),
                            ("NHS: week-by-week guide to pregnancy", "https://www.nhs.uk/pregnancy/week-by-week/")],
    "standard-deviation-calculator": [("NIST e-Handbook of Statistical Methods: measures of scale", "https://www.itl.nist.gov/div898/handbook/eda/section3/eda356.htm"),
                                      ("Wikipedia: standard deviation", "https://en.wikipedia.org/wiki/Standard_deviation")],
    "triangle-calculator": [("Wikipedia: Heron's formula", "https://en.wikipedia.org/wiki/Heron%27s_formula")],
    "subnet-calculator": [("RFC 4632: Classless Inter-domain Routing (CIDR)", "https://www.rfc-editor.org/rfc/rfc4632")],
    "password-generator": [("CISA: use strong passwords", "https://www.cisa.gov/secure-our-world/use-strong-passwords"),
                           ("NIST SP 800-63B: digital identity guidelines", "https://pages.nist.gov/800-63-4/sp800-63b.html")],
    "conversion-calculator": [("NIST: unit conversion", "https://www.nist.gov/pml/owm/metric-si/unit-conversion"), ("NIST: SI units", "https://www.nist.gov/pml/owm/metric-si/si-units")],
    "gpa-calculator": [("Wikipedia: grading systems by country", "https://en.wikipedia.org/wiki/Grading_systems_by_country")],
    "grade-calculator": [("Wikipedia: grading systems by country", "https://en.wikipedia.org/wiki/Grading_systems_by_country")],
}
# Fixed worked examples for tools whose answer does not depend on today's date or on chance.
EXAMPLES_EXTRA = {
    "pregnancy-conception-calculator": ({"due": "2027-03-01"}, "A due date of 1 March 2027:"),
    "due-date-calculator": ({"m": "280", "x": "2026-10-01"}, "A last period that began on 1 October 2026, counted with the last-period method:"),
    "conversion-calculator": ({"x": 1, "from": "Length|metre", "to": "Length|foot"}, "Converting 1 metre to feet:"),
}


def load():
    import calcguides_money, calcguides_health, calcguides_maths, calcguides_everyday, calcguides_batch1, calcguides_batch2, calcguides_batch3, calcguides_batch4
    out = {}
    for mod in (calcguides_money, calcguides_health, calcguides_maths, calcguides_everyday, calcguides_batch1, calcguides_batch2, calcguides_batch3, calcguides_batch4):
        for x in mod.G:
            out[x["slug"]] = x
    import worldcalc
    for x in worldcalc.guides(g):
        out[x["slug"]] = x
    CHARTS.update(worldcalc.CHARTS)
    SOURCES.update(worldcalc.SOURCES)
    import calcguides_seo
    for slug, extra in calcguides_seo.EXTRA.items():
        x = out[slug]
        have = {k.lower() for k in x["kws"]}
        x["kws"] = list(x["kws"]) + [k for k in extra["kws"] if k.lower() not in have]
        asked = {q.lower() for q, _ in x["faq"]}
        x["faq"] = list(x["faq"]) + [(q, a) for q, a in extra["faq"] if q.lower() not in asked]
    import calclong
    for slug, (_, faq) in calclong.MORE.items():
        asked = {q.lower() for q, _a in out[slug]["faq"]}
        out[slug]["faq"] = list(out[slug]["faq"]) + [(q, a) for q, a in faq if q.lower() not in asked]
    SOURCES.update(calclong.SOURCES)
    for slug, x in out.items():
        x["sources"] = SOURCES.get(slug) or ([x["source"]] if x.get("source") else [])
        if slug in EXAMPLES_EXTRA and x["ex"] is None:
            x["ex"], x["ex_note"] = EXAMPLES_EXTRA[slug]
    import research
    research.calcs(out)
    return out


def _examples():
    try:
        return json.load(open(EXAMPLES, encoding="utf-8"))
    except OSError:
        return {}


def _p(texts):
    return "".join(f"<p>{t}</p>" for t in texts)


def _oven_chart():
    rows = ""
    for f in (300, 325, 350, 375, 400, 425, 450):
        c = (f - 32) * 5 / 9
        rows += f"<tr><th scope='row'>{f} °F</th><td>{c:.0f} °C</td><td>{c - 20:.0f} °C</td><td>{(f - 275) // 25 + 1}</td></tr>"
    return ("<h2>Fahrenheit to fan oven chart</h2><div class=\"exwrap\"><table class=\"ex\">"
            "<tr><th scope='col'>Fahrenheit</th><th scope='col'>Celsius</th><th scope='col'>Fan oven (about)</th><th scope='col'>Gas mark</th></tr>"
            f"{rows}</table></div>")


CHARTS = {"oven-temperature-converter": _oven_chart()}


def _table(caption, head, rows):
    return (f'<div style="overflow-x:auto"><table class="ex"><caption><b>{caption}</b></caption><tr>' + "".join(f'<th scope="col">{x}</th>' for x in head)
            + "</tr>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows) + "</table></div>")


CHARTS["fraction-calculator"] = "<h2>Fraction worked examples</h2>" + _table("Four operations, step by step", ("Question", "Working", "Answer"), [
    ("1/2 + 1/3", "3/6 + 2/6", "5/6"), ("3/4 - 1/6", "9/12 - 2/12", "7/12"), ("2/3 x 3/5", "6/15, then divide both by 3", "2/5"),
    ("3/4 &divide; 3/8", "3/4 x 8/3 = 24/12", "2"), ("5/8 + 7/8", "12/8, then divide both by 4", "1 1/2")]) + _table(
    "Common fractions as decimals and percentages", ("Fraction", "Decimal", "Percentage"), [
    ("1/2", "0.5", "50%"), ("1/3", "0.333", "33.3%"), ("1/4", "0.25", "25%"), ("1/5", "0.2", "20%"), ("1/8", "0.125", "12.5%"), ("2/3", "0.667", "66.7%"), ("3/4", "0.75", "75%")])


_CAPS = ("BMI", "BMR", "CM", "EV", "GPA", "GST", "LCM", "GCF", "ROI", "TDEE", "Pythagorean", "Roman", "Christmas", "Z-Score", "APR")


def low_name(name):
    """The calculator's name inside a sentence: lower case, except abbreviations and names."""
    keep = {w.lower(): ("cm" if w == "CM" else "Z-score" if w == "Z-Score" else w) for w in _CAPS}
    return " ".join(keep.get(w.lower(), w.lower()) for w in name.split())


# Charts for the questions people already reach these pages with (Search Console, December 2026). All worked out here, not typed in.
CHARTS["binary-calculator"] = "<h2>Binary numbers chart: 0 to 31</h2>" + _table("Decimal, binary and hex", ("Decimal", "Binary", "Hex", "Decimal", "Binary", "Hex"),
    [(n, f"{n:b}", f"{n:X}", n + 16, f"{n + 16:b}", f"{n + 16:X}") for n in range(16)])
CHARTS["hex-calculator"] = "<h2>Hex to decimal chart</h2>" + _table("Common hex values", ("Hex", "Decimal", "Binary"),
    [(f"{n:X}", n, f"{n:b}") for n in (9, 10, 11, 12, 13, 14, 15, 16, 31, 32, 64, 100, 127, 128, 255, 256)])
CHARTS["pythagorean-theorem-calculator"] = "<h2>Whole-number right triangles</h2>" + _table("Common Pythagorean triples (a&sup2; + b&sup2; = c&sup2;)", ("Side a", "Side b", "Longest side c", "Check"),
    [(a, b, c, f"{a * a} + {b * b} = {c * c}") for a, b, c in ((3, 4, 5), (5, 12, 13), (6, 8, 10), (7, 24, 25), (8, 15, 17), (9, 12, 15), (9, 40, 41), (12, 16, 20), (20, 21, 29))])
CHARTS["rounding-calculator"] = "<h2>Rounding to decimal places: examples</h2>" + _table("The same number, rounded three ways", ("Number", "0 places", "1 place (tenth)", "2 places (hundredth)"),
    [(f"<span style='white-space:nowrap'>{r[0]}</span>",) + r[1:] for r in (("3.14159", "3", "3.1", "3.14"), ("2.71828", "3", "2.7", "2.72"), ("0.6667", "1", "0.7", "0.67"), ("12.345", "12", "12.3", "12.35"), ("99.995", "100", "100.0", "100.00"), ("7.0482", "7", "7.0", "7.05"))])


def render(x, names, name, note):
    """Return (guide html, FAQPage json-ld) for one calculator. Text may contain simple inline HTML written by us."""
    e = html.escape
    kw = x["kws"][0]
    h = [f'<section class="guide"><h2>What is {"an" if name[0] in "AEIO" or name.startswith("LCM") else "a"} {e(low_name(name))}?</h2>{_p(x["intro"])}']
    h.append(f'<h2>How to use the {e(low_name(name))}</h2><ol class="how">' + "".join(f"<li>{t}</li>" for t in x["steps"]) + "</ol>")
    h.append(f"<h2>How to read your result</h2>{_p(x['read'])}")
    h.append(CHARTS.get(x["slug"], ""))
    import calclong
    import research
    h.append(research.trim(x["slug"], calclong.MORE.get(x["slug"], ("",))[0]))
    h.insert(len(h) - 1, x.get("more", ""))
    ex = _examples().get(x["slug"])
    if ex:
        rows = "".join(f"<tr><th scope='row'>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in ex["ins"])
        res = "".join(f"<tr><th scope='row'>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in ex["outs"])
        h.append(f'<h2>Worked example</h2><p>{x["ex_note"]}</p><div class="exwrap"><table class="ex"><caption>You enter</caption>{rows}</table>'
                 f'<table class="ex"><caption>You get</caption>{res}</table></div>'
                 '<p class="muted">These answers were produced by this same calculator, so you can type the numbers in and check.</p>')
    h.append("<h2>Common mistakes to avoid</h2><ul>" + "".join(f"<li>{t}</li>" for t in x["mistakes"]) + "</ul>")
    h.append("<h2>Frequently asked questions</h2>" + "".join(f"<h3>{e(q)}</h3><p>{a}</p>" for q, a in x["faq"]))
    rel = "".join(f'<li><a href="{"../#bodycheck" if r == "bmi-calculator" else r + ".html"}">{e(names[r])}</a></li>' for r in x["related"] if r in names)
    extra = "".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in x.get("links", []))
    h.append(f'<h2>Related calculators</h2><ul class="list">{rel}{extra}</ul>')
    if x["sources"]:
        h.append(f'<h2>{"Sources" if x.get("more") else "Further reading"}</h2><ul>' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in x["sources"]) + "</ul>")
    h.append(f'<p class="muted">Last updated {"January 2027" if x.get("more") or x["slug"] == "income-tax-calculator" else "December 2026"}.</p></section>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in x["faq"]]}
    return "".join(h), ld


def _strip(t):
    import re
    return re.sub(r"<[^>]+>", "", t)
