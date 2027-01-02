"""Writes PAGE_CHECKLIST.md and RESEARCH_BANK.md. Run from pipeline/: python3 checklist.py
A page is ticked only when its new text is in research.py AND the built page in this repo shows it."""
import json, os, re
import calcguides, guides, research

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://elegantlifeguides.com/"
DONE_BY_HAND = {"calculators/income-tax-calculator.html"}   # rebuilt before research.py existed
MERGE = {"calculators/payment-calculator.html": "same job as debt-payoff-calculator", "guides/7-steps-for-a-night-skincare-routine.html": "close to the perfect night skincare routine",
         "guides/7-steps-for-the-perfect-night-skincare-routine.html": "close to the double cleanse night routine"}

# id: (topic, source, link, what it says in our own words, opened)
BANK = {
"S1": ("Skin", "Journal of Drugs in Dermatology, 2023, review of vitamin C and wrinkles", "https://pubmed.ncbi.nlm.nih.gov/37683066/", "Only seven recent studies were found and the authors ask for better ones. Say the evidence is still limited."),
"S2": ("Skin", "J Clin Aesthet Dermatol, 2019, 31 trials of vitamin C and pigment", "https://pubmed.ncbi.nlm.nih.gov/30881584/", "Vitamin C products lowered the pigment caused by simulated daylight. All used one type of formula, so do not stretch it to every serum."),
"S3": ("Skin", "Dermatologic Surgery, 2005, 5% niacinamide", "https://pubmed.ncbi.nlm.nih.gov/16029679/", "Fifty women used it on half the face. That side looked better in several ways. One small group of women."),
"S4": ("Sun", "Cancer Council Australia, sunscreen and sun safety", "https://www.cancer.org.au/cancer-information/causes-and-prevention/sun-safety/sunscreen", "When the UV level is 3 or more, use a broad spectrum, water resistant SPF50 or SPF50+.", True),
"H1": ("Hair", "American Academy of Dermatology, healthy hair tips", "https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips", "Shampoo the scalp, limit heat, use a low or medium setting and a protectant.", True),
"H2": ("Hair", "Journal of Drugs in Dermatology, 2019, minoxidil review", "https://pubmed.ncbi.nlm.nih.gov/30794366/", "Twenty-three studies. Topical minoxidil works for pattern hair loss. It is a medicine: send readers to a doctor or pharmacist."),
"H3": ("Hair", "Review of natural treatments for pattern hair loss", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12136554", "Only one trial of rosemary oil on its own was included. Do not promise growth."),
"H4": ("Hair", "Hair dryer heat study, Annals of Dermatology, 2011", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3229938/", "About 15 cm away and moving was gentlest to the surface among the dryer settings. Cut hair, not people.", True),
"H5": ("Hair", "Shampoo pH study, 2014", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4158629/", "About 62% of 123 shampoos were above pH 5.5. It measured products, not hair.", True),
"M1": ("Makeup", "Aston University, 2019, germs in used makeup", "https://publications.aston.ac.uk/id/eprint/40421", "About 79 to 90% of used products carried bacteria. Sponges were worst, and 93% had never been cleaned."),
"M2": ("Makeup", "US FDA, eye cosmetic safety", "https://www.fda.gov/cosmetics/cosmetic-products/eye-cosmetic-safety", "Do not use eye makeup during an eye infection. Makers usually suggest replacing mascara after two to four months.", True),
"N1": ("Nails", "British Association of Dermatologists, artificial nail allergy", "https://www.skinhealthinfo.org.uk/dermatologists-issue-warning-about-uk-artificial-nail-allergy-epidemic/", "2.4% of 4,931 clinic patients were allergic to acrylates. These were patients being tested, not the general public."),
"J1": ("Jewellery", "DermNet, jewellery allergy", "https://dermnetnz.org/topics/jewellery-allergy", "Nickel causes most jewellery allergy and can hide in gold or silver alloys. 18 karat is 75% gold, 9 karat is 37.5%."),
"J2": ("Jewellery", "Piercing and nickel review", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12415668/", "About 11% of European earrings and over 30% from Asia and North America released too much nickel."),
"B1": ("Bags", "Motricidade, 2018, shoulder bags and pain", "https://doi.org/10.6063/motricidade.13180", "Of 316 young women, those with shoulder pain carried heavier bags, about 4% of body weight. It shows a link, not a cause."),
"B2": ("Bags", "Handbag weight and muscle study", "https://content.iospress.com/articles/work/wor2429", "Thirteen women carried 5, 7 or 10% of body weight. Muscles worked unevenly. Very small."),
"W1": ("Shoes", "BMJ Open, 2016, review of high heels", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4735171", "Eighteen studies. High heels were linked with bunions, pain and injuries. No clear link with arthritis."),
"W2": ("Clothes", "Building and Environment, 2026, clothing colour in heat", "https://www.sciencedirect.com/science/article/abs/pii/S036013232600692X", "In 39 to 41 °C heat, black cotton gave the most strain and white the least of the plain cottons. Summary read only.", True),
"W3": ("Clothes", "NSW Government, clothing care labels", "https://www.nsw.gov.au/legal-and-justice/consumer-rights-and-protection/shopping/clothing-and-textiles", "Most clothes sold in Australia must carry a care label. Use only where care is part of the page.", True),
"R1": ("Rooms", "Human Factors, 2011, paint and room height", "https://pubmed.ncbi.nlm.nih.gov/21830513/", "Light walls and a light ceiling both made a room look higher. Contrast between them did not matter, though experts thought it did."),
"R2": ("Rooms", "PLOS ONE, 2018, bright paint and distance", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6124702/", "Bright surfaces looked further away in virtual rooms. Good evidence for the small room pages."),
"R3": ("Rooms", "PLOS ONE, 2014, furniture and room size", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4237397", "The authors say there was almost no earlier research on furniture and room size. Read the results before using."),
"T1": ("Bathroom", "NSW Health (South Eastern Sydney), mould", "https://www.seslhd.health.nsw.gov.au/mould", "Run the exhaust fan during and after showers, open a window, and wipe condensation every day."),
"T2": ("Bathroom", "Better Health Channel Victoria, mould", "https://www.betterhealth.vic.gov.au/health/conditionsandtreatments/mould-and-your-health", "Moisture control is the key. Opening a window or door is the cheapest step."),
"K1": ("Kitchen", "EGGER, worktop height guide", "https://www.egger.com/en/blog/kitchen-worktop-height-guide?country=GB", "Common height is about 900 mm. Their rule is elbow height less 100 mm. This is a maker, not a study."),
"Z1": ("Sleep", "Journal of Sleep Research, 2024, bedding fabrics", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11596996/", "Three small bedding studies. Linen sheets helped in a hot, humid nap test. Results are early.", True),
"Z2": ("Sleep", "National Asthma Council Australia, dust mites", "https://www.nationalasthma.org.au/resources/dust-mites-trigger-my-asthma-and-allergies", "Weekly wash above 60 °C, or ten minutes in a hot dryer once dry, kills mites.", True),
"V1": ("Travel", "Home Affairs, items you cannot take on a plane", "https://www.homeaffairs.gov.au/travelsecure-subsite/Pages/Items-you-cannot-take-on-plane.aspx", "International flights: 100 ml or 100 g per container of liquid, and up to 350 g of inorganic powder each. Check again on the day."),
"V2": ("Travel", "Australian Government, power banks and batteries", "https://www.infrastructure.gov.au/node/44735", "Spare batteries and power banks go in cabin bags, never checked bags. Check the airline too."),
"V3": ("Travel", "Cochrane, 2021, compression socks", "https://www.cochrane.org/evidence/CD004002_compression-stockings-preventing-deep-vein-thrombosis-dvt-airline-passengers", "Fewer silent clots on flights over five hours.", True),
"C1": ("Health sums", "Review of resting energy formulas", "https://pure.psu.edu/en/publications/comparison-of-predictive-equations-for-resting-metabolic-rate-in-/", "Mifflin-St Jeor was the most reliable of four formulas, within 10% for more people than the others. Errors still happen."),
"C2": ("Health sums", "Better Health Channel Victoria, BMI", "https://www.betterhealth.vic.gov.au/health/healthyliving/body-mass-index-bmi", "BMI cannot tell fat from muscle. Waist size predicts risk better. It suits some ethnic groups less well."),
"C3": ("Health sums", "Queensland Health, using BMI", "https://www.health.qld.gov.au/__data/assets/pdf_file/0031/147937/hphe-usingbmi.pdf", "Risk rises from a waist of 94 cm in men and 80 cm in women."),
"P1": ("Pay", "Fair Work Ombudsman, award free employees", "https://www.fairwork.gov.au/employment-conditions/awards/award-and-agreement-free-employees/award-and-agreement-free-employee-entitlements", "From July 2026 the casual minimum is $33.05 an hour including 25% loading. Changes each July."),
"P2": ("Pay", "Fair Work Ombudsman, annual leave", "https://fairwork.gov.au/tools-and-resources/fact-sheets/minimum-workplace-entitlements/annual-leave", "Four weeks a year for non-casual staff, building up with ordinary hours."),
"P3": ("Money", "Moneysmart (ASIC) calculators and their assumptions", "https://moneysmart.gov.au/how-super-works/superannuation-calculator", "Shows how the regulator states its limits. Assumes employer super of 12%. Use as the model for our notes."),
"D1": ("DIY", "Dulux paint calculator", "https://www.dulux.com.au/paint-calculator", "About 16 square metres a litre for wall paint, with two coats. Its own page uses a lower figure for primer in places."),
"D2": ("DIY", "BGC GTEK plasterboard guide", "https://architectureanddesign.com.au/getattachment/289fd430-f1a5-4f0d-9fb7-574f7a6d9984/attachment.aspx", "Sheets are 1200 or 1350 mm wide, in lengths from 2400 to 6000 mm. Check a current guide, this one is from 2016."),
"A1": ("Maths", "OpenStax Prealgebra 2e", "https://openstax.org/books/prealgebra-2e/pages/6-introduction-to-percents", "Free textbook with chapters on percent, tax, commission, simple interest, ratio, averages and probability."),
"A2": ("Maths", "OpenStax maths textbooks", "https://openstax.org/new-subjects/math-books", "Free textbooks for algebra, geometry and statistics. Open the exact section for the page."),
"A3": ("Maths", "NIST Guide to the SI, conversion factors", "https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors", "Official conversion factors and rounding rules.", True),
}


# Which plan topics a source may serve, and (if given) the words the page address must also contain.
SERVES = {
    "S1": ("skin", "vitamin-c|glow|dark|bright|routine"), "S2": ("skin", "vitamin-c|summer"), "S3": ("skin", ""), "S4": ("skin", ""),
    "H1": ("hair", ""), "H2": ("hair", "grow"), "H3": ("hair", "grow"), "H4": ("hair", ""), "H5": ("hair", "wash|rules|care|curl"),
    "M1": ("makeup", ""), "M2": ("makeup", "mascara|eye|lash|last"), "N1": ("nails christmas", "nail"),
    "J1": ("jewel", ""), "J2": ("jewel", "earring|ideas"), "B1": ("bag", ""), "B2": ("bag", "tote|handbag|bag-outfits"),
    "W1": ("wear", "heel|shoe|boot|party|evening"), "W2": ("wear", "summer|linen|beach|hot"), "W3": ("wear", ""),
    "R1": ("home", "living-room|small|wall|paint|dark|home"), "R2": ("home", "living-room|small|wall|paint|dark"), "R3": ("home", "sofa|rug|living-room"),
    "T1": ("bath", ""), "T2": ("bath", ""), "K1": ("kitchen", "kitchen"), "Z1": ("bed", "bed|sheet|sleep|duvet|linen|bamboo"), "Z2": ("bed", ""),
    "V1": ("travel", ""), "V2": ("travel", ""), "V3": ("travel", "flight|abroad|carry"),
    "C1": ("C-health food", "calorie|tdee|bmr|macro"), "C2": ("C-health", "bmi|weight|waist|body"), "C3": ("C-health", "bmi|waist"),
    "P1": ("C-money C-everyday", "salary|overtime|freelance|time-card"), "P2": ("C-money", "salary"),
    "P3": ("C-money", "retire|saving|invest|loan|mortgage|debt|credit|emergency|repayment|refinance|amort|deposit|compound|down-pay|payment|budget"),
    "D2": ("C-diy", "plasterboard"),
    "A1": ("C-maths C-money C-everyday", "percentage|percent-error|discount|sales-tax|gst|commission|tip-|margin|ratio-calc|average|probab|split-bill|interest-calc"),
    "A2": ("C-maths", "exponent|root|logarithm|quadratic|slope|distance|sequence|permutation|deviation|z-score|factor|lcm|division|circle|area|volume|triangle|scientific|half-life"),
    "A3": ("C-everyday C-maths", "conver|density"),
}


def ids(path, topic):
    name = path.split("/")[-1]
    return [k for k, (t, w) in SERVES.items() if topic in t.split() and re.search(w, name)]


def own_source(path):
    s = path.split("/")[-1][:-5]
    if path.startswith("calculators"):
        x = calcguides.load().get(s, {}).get("sources") or []
        x = [t for t, u in x if "wikipedia" not in u]
        return x[0] if x else ""
    return guides.SOURCES[s][0] if s in guides.SOURCES else ""


def live(path):
    s = path.split("/")[-1][:-5]
    if path in DONE_BY_HAND:
        return True
    if s not in research.GUIDES and s not in research.CALCS:
        return False
    t = open(os.path.join(ROOT, path), encoding="utf-8").read()
    return 'class="refs"' in t or 'id="sources"' in t


def main():
    pages = json.load(open(os.path.join(ROOT, "pipeline", "plan_pages.json"), encoding="utf-8"))
    rows, n_done, n_ready = [], 0, 0
    for i, (path, title, topic, seen, words, real) in enumerate(pages):
        if i % 10 == 0:
            rows.append(f"\n## Day {i // 10 + 1}\n")
        ok, bank, own = live(path), ids(path, topic), own_source(path)
        n_done += ok
        n_ready += bool(not ok and (bank or own))
        note = "live" if ok else "research: " + (", ".join(bank + ([f"page already cites {own}"] if own else [])) or "STILL NEEDED")
        if path in MERGE:
            note += f". ASK OWNER: {MERGE[path]}"
        rows.append(f"- [{'x' if ok else ' '}] [{title}]({SITE}{path}) ({note})")
    total = len(pages)
    head = f"""# Page checklist

Made by `pipeline/checklist.py`. Do not tick by hand. Run `cd pipeline && python3 checklist.py` after each day's pages are live.

- **Live with the new layout and research:** {n_done} of {total}, plus the income tax calculator
- **Starting sources saved, page not rewritten yet:** {n_ready}
- **Still need their own research:** {total - n_done - n_ready}

Codes such as S1 or P2 point to `RESEARCH_BANK.md`. A tick means the new text is in the code and in the built page.
Next: take the first ten pages without a tick.
"""
    open(os.path.join(ROOT, "PAGE_CHECKLIST.md"), "w", encoding="utf-8").write(head + "\n".join(rows) + "\n\nAfter these: the 12 basic pages (about, contact, legal and similar) listed on day 36 of `PLAN_36_DAYS.md`.\n")
    out = ["""# Research bank

Started 2 January 2027. One source can help several pages. `PAGE_CHECKLIST.md` shows which pages use which code.

**Before using a source on a page:** open it, check the finding still stands, and say so if only the summary was read. "Found" means we saw the search summary only. Rates, pay, tax and travel rules must be checked again on the day.

| Code | Topic | Source | What it says | Status |
|---|---|---|---|---|"""]
    for k, v in BANK.items():
        out.append(f"| {k} | {v[0]} | [{v[1]}]({v[2]}) | {v[3]} | {'Opened' if len(v) > 4 else 'Found'} |")
    open(os.path.join(ROOT, "RESEARCH_BANK.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(n_done, n_ready, total - n_done - n_ready, total)
    print([p[0] for p in pages if not live(p[0]) and not ids(p[0], p[2]) and not own_source(p[0])])


if __name__ == "__main__":
    main()
