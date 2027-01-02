"""Pages improved one at a time with sources that were opened and read (36 day plan, PLAN_36_DAYS.md).

GUIDES[slug]: updated, quick (answer at the top), meta (title, description), top (html placed first after the steps),
faq (added or replaced by question), drop (old section titles or questions that only repeated another part).
CALCS[slug]: html (extra sections), faq, sources. Findings are in our own words and each links to its source.
"""
import calclong
from calclong import _h

READ = "2027-01-02"


def _t(caption, head, rows):
    """A table with lines and padding, readable on a phone in both guides and calculators."""
    c = 'style="text-align:left;vertical-align:top;border:1px solid var(--line);padding:.5rem"'
    return (calclong._t(caption, head, rows).replace('class="ex"', 'class="ex" style="border-collapse:collapse;width:100%;font-size:.92rem;margin:0 0 1.2rem"')
            .replace('<th scope="col">', f'<th scope="col" {c}>').replace("<td>", f"<td {c}>"))


def _a(text, url):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


_BED = "https://pmc.ncbi.nlm.nih.gov/articles/PMC11596996/"
_NAC = "https://www.nationalasthma.org.au/resources/dust-mites-trigger-my-asthma-and-allergies"
_TSEC = "https://www.homeaffairs.gov.au/travelsecure-subsite/Pages/traveller-screening-at-airports.aspx"
_COCH = "https://www.cochrane.org/evidence/CD004002_compression-stockings-preventing-deep-vein-thrombosis-dvt-airline-passengers"
_HEAT = "https://www.sciencedirect.com/science/article/abs/pii/S036013232600692X"
_ROBE = "https://www.nature.com/articles/283373a0"
_SUN = "https://www.cancer.org.au/cancer-information/causes-and-prevention/sun-safety/be-sunsmart/sun-protective-clothing"
_PH = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4158629/"
_COWASH = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6489037/"
_DRY = "https://pmc.ncbi.nlm.nih.gov/articles/PMC3229938/"

GUIDES = {
"7-ways-to-make-your-bed-look-like-a-hotel-bed": {
    "updated": READ,
    "meta": ("How to Make a Bed Like a Hotel: 7 Steps That Work",
             "How to make a bed like a hotel: which sheets hotels use, how to fold the corners, quilt sizes for a full drape, and what sleep studies say about fabric."),
    "quick": "To make a bed like a hotel, pull every layer flat before you add the next one. Put on a fitted sheet, tuck a flat sheet at the foot with folded corners, shake out a full quilt, and turn the top edge back about 30 cm. Finish with two pillows a side and one folded throw. Plain white cotton percale gives the crisp look.",
    "top": _h("What sheets do hotels use?",
        f"Hotel style sheets are not about a huge thread count. Westin, known for its Heavenly Bed, treats about 250 threads as ideal: fine enough to feel crisp, strong enough for constant washing. It also uses three sheets instead of two, so there is a washable layer between you and the heavier bedding ({_a('Tom’s Guide on the Westin bed', 'https://www.tomsguide.com/wellness/mattresses/how-to-make-your-mattress-feel-like-a-5-star-hotel-bed')}).",
        "At home, look for cotton percale of 200 to 300 threads before you pay extra for 1,000. If you like the three sheet idea, lay a second flat sheet over a light blanket, then put the quilt on top.")
      + _h("Is linen, cotton or wool bedding better for sleep?",
        f"The evidence is thinner than most shops suggest. A {_a('2024 review in the Journal of Sleep Research', _BED)} found only nine studies that compared fabrics fairly, and just three of them tested bedding. Here is what those three showed.")
      + _t("What the bedding studies found", ("Compared", "Who and where", "Result"), [
        ("Linen and cotton bed sheets", "8 young men napping in a hot, humid room (29 °C)", "About 8 wake-ups in linen and 11 in cotton"),
        ("Goose down, duck down and cotton quilts", "8 adults in a cold room (about 11.5 °C)", "More deep sleep under goose down than cotton"),
        ("Wool and polyester quilts", "17 adults at about 17 and 22 °C", "No clear difference")])
      + "<p>These are very small groups, and in the sheet study the mattress pads were different too. So treat linen as worth trying if you sleep hot, not as a cure for poor sleep.</p>"
      + _h("How do you get crease free sheets without hotel equipment?",
        "Cotton creases because weak bonds between its fibres let go when they are damp and set again as they dry. Whatever shape the sheet dries in is the shape it keeps. Use that:",
        "Take sheets out as soon as the wash ends, snap each one hard, and hang it by the hem with the edges square. Bring it in while it is still very slightly damp. Then iron only the parts people see, which are the top 40 cm of the flat sheet and the front pillowcases, or pull the damp sheet tight on the bed and let it finish drying there before you add the quilt.")
      + _h("How hot should you wash bed sheets?",
        f"For a dust mite allergy, {_a('National Asthma Council Australia', _NAC)} advises washing sheets and pillowcases every week in water hotter than 60 °C. If your sheets cannot take that heat, ten more minutes in a hot dryer after they are dry will also kill the mites. Without an allergy, follow the care label, since repeated hot washes wear fabric faster."),
    "faq": [
        ("What thread count do hotels use?", "Often far less than shops advertise. Westin treats about 250 as ideal. The weave and the cotton matter more than a very high number."),
        ("Why do hotels use white sheets?", "White shows that the bed is clean, can be washed hot with other whites, and makes the whole bed read as one smooth shape."),
        ("How often should bedding be washed?", "Once a week for sheets and pillowcases is the usual advice, and National Asthma Council Australia advises weekly washing above 60 °C if you have a dust mite allergy. Quilts and protectors need it less often, so check their care labels.")],
    "drop": ["How do hotels make beds look so crisp?", "How do you make the bed, step by step?", "How do you fold the corners?"],
},
"7-airport-outfits-that-look-effortless": {
    "updated": READ,
    "meta": ("Comfortable Airport Outfits: 7 Looks for Any Flight",
             "Comfortable airport outfits that still look smart, what you take off at security in Australia, and what the research says about compression socks."),
    "quick": "The most comfortable airport outfits are soft trousers or a knit set, a plain top, one warm layer you can take off quickly, and shoes you can walk a long way in. Keep pockets empty and jackets easy to remove, because outerwear comes off at security. On flights over four hours, compression socks are worth a thought.",
    "top": _h("What do you have to take off at airport security in Australia?",
        f"Jackets, coats and bulky jumpers come off, and pockets must be empty, right down to tissues and pens. That is the advice from {_a('the Department of Home Affairs', _TSEC)}. An officer can also ask you to remove another item, and the exact steps change from airport to airport.")
      + _t("Dress for the security line", ("What you wear", "Why it slows you down", "Easier choice"), [
        ("Trench or puffer with full pockets", "Off, emptied and into a tray", "Put everything in your bag before you join the line"),
        ("Blazer over a thin top", "May need to come off", "Wear a top you are happy to be seen in alone"),
        ("Belt with a large buckle, stacked metal jewellery", "Metal can set off an alarm", "Elastic waist, small earrings"),
        ("Tall lace-up boots", "Slow if you are asked to take them off", "Zip boots, loafers or trainers"),
        ("Long cardigan or soft knit", "A bulky one comes off too", "One thin layer on, one in your bag")])
      + _h("Do compression socks help on a long flight?",
        f"They lower the chance of a silent clot in the leg. A {_a('Cochrane review', _COCH)} put nine trials together, with 2,637 passengers on flights of at least five hours. Three people in compression stockings had a clot with no symptoms, against 47 people without them. Wearers also had less swelling in their legs, though that evidence was weaker.",
        "Nobody in those trials had a clot with symptoms, so the review cannot say whether the socks prevent serious ones. They fit under wide leg trousers or a knit set without showing. Ask a doctor or pharmacist before you fly if you have had a clot, are pregnant, have diabetes or have poor circulation in your legs.")
      + _h("What should you wear on a long haul flight?",
        "Choose a waistband that still feels loose after a few hours of sitting, and shoes with a little room, because feet often swell in the air. Put a warm layer and clean socks in the bag under your seat, not in the locker. If you land somewhere hot, wear the light outfit and carry the warm one."),
    "faq": [
        ("What is the most comfortable outfit for the airport?", "A soft knit set or wide leg trousers with a plain tee, a light cardigan and trainers. It works for walking, sitting and sleeping."),
        ("Do you have to take your shoes off at security?", "Not always. In Australia the published steps ask for jackets, coats and bulky jumpers, but an officer can ask for more. Other countries have their own rules, so wear a pair that comes off easily.")],
    "drop": ["How many layers do you need for a flight?"],
},
"white-shirt-vs-black-shirt-which-one-wins": {
    "updated": READ,
    "meta": ("White Shirt vs Black Shirt: Which One Should You Wear?",
             "White shirt vs black shirt compared for work, evenings, heat, sun and stains, with what studies found about wearing black or white in the sun."),
    "quick": "White shirt vs black shirt: choose white for daytime, work and hot sun, and black for evenings and days when spills are likely. A white shirt goes with more outfits. In strong heat, people wearing black cotton showed more strain than people in white. In the same fabric, though, black blocks more UV.",
    "top": _h("Is a black or white shirt cooler in summer?",
        f"White, if the shirt sits close to you. In a {_a('2026 outdoor study in China', _HEAT)}, 75 people wore different coloured cotton at about 39 to 41 °C. Strain on the body was highest in black, then red, then yellow, and lowest in white among the ordinary cottons.",
        f"There is a well known exception. {_a('A 1980 paper in Nature', _ROBE)} found that loose black robes in the desert let in no more heat than white ones, because the extra heat was carried off before it reached the skin. A fitted shirt does not have that moving air. So if you want to wear black in summer, pick a loose cut in lightweight linen or cotton, and stay in the shade when you can.")
      + _h("Which colour protects you better from the sun?",
        f"Black, when the fabric is the same. {_a('Cancer Council Australia', _SUN)} says dark colours such as black and navy absorb more UV than white or pastels. Colour is not the whole story: a tight weave matters, and fabric that is stretched protects less. For long days outside, look for a UPF label, and still use sunscreen, a hat and shade.")
      + _t("White or black shirt by situation", ("Situation", "Better pick", "Why"), [
        ("Hot day in the sun, fitted shirt", "White", "Takes in less heat"), ("Hot day, UV protection in the same fabric", "Black", "Absorbs more UV"),
        ("Job interview or office", "White", "Goes with navy, grey and black"), ("Dinner or evening event", "Black", "Looks dressier with little effort"),
        ("Coffee, sauce and children", "Black", "Hides small marks"), ("Pets, lint or deodorant marks", "White", "Pale fluff and white marks show less"),
        ("One shirt for many outfits", "White", "Works under knits, suits and dresses")]),
    "faq": [
        ("Is a black shirt hotter than a white shirt?", "In the sun, usually yes if it fits closely. In the shade or indoors the colour makes little difference, and the fabric and fit matter more."),
        ("Can you wear a black shirt in summer?", "Yes. Choose a loose cut in thin linen or cotton, and save it for evenings or shade on very hot days.")],
    "drop": ["Which is more useful, a white shirt or a black shirt?", "How do you choose the right fit?"],
},
"7-hair-products-for-every-hair-type": {
    "updated": READ,
    "meta": ("Types of Hair Products: What Each Does, by Hair Type",
             "The main types of hair products and who each one suits, from sulfate free shampoo to leave-in cream, with findings from hair and dermatology studies."),
    "quick": "The main types of hair products are shampoo, conditioner or mask, leave-in cream, dry shampoo, heat protectant, hair oil and scalp scrub. Most people need only three: a shampoo that suits the scalp, a conditioner for the lengths, and heat protectant if they style with heat. Add the others only to fix a problem you have.",
    "top": _h("Which hair products suit your hair type?",
        f"Match the shampoo to your scalp and everything else to your lengths. A {_a('dermatology review of cleansing products', _COWASH)} explains the trade-off. Shampoos with sulfates lift oil and dirt best but can leave hair dry. Sulfate free and low-foam shampoos clean more gently. Washing with conditioner only, called co-washing, is the gentlest, but it does not clean well.")
      + _t("Hair product guide by hair type", ("Hair type", "Cleanser", "On the lengths", "Go easy on"), [
        ("Oily scalp or fine, flat hair", "Regular shampoo, as often as needed", "Light conditioner on the ends", "Oils, butters and co-washing"),
        ("Dry or curly hair", "Sulfate free shampoo, or co-wash between shampoos", "Leave-in cream, mask", "Daily strong shampoo"),
        ("Coily or tightly textured hair", "Gentle shampoo plus conditioner", "Leave-in, cream or butter", "Deep cleansing too often, as it can add to breakage"),
        ("Coloured, bleached or straightened hair", "Mild shampoo", "Mask, heat protectant", "High heat"),
        ("Lots of styling product", "Clarifying shampoo about twice a month", "Conditioner after it", "Silicones that do not rinse out, if you only co-wash")])
      + _h("Does shampoo pH matter for frizz?",
        f"It may. Brazilian dermatologists {_a('tested 123 shampoos', _PH)} and found that about 62% had a pH above 5.5. They explain that a more alkaline product raises the electrical charge on the hair, which means more friction, frizz and breakage. Three out of four salon shampoos were at 5.5 or lower, against about one in three ordinary ones.",
        "The study measured the shampoos, not people’s hair, so it points to a reason and does not prove a result. Few labels show the pH. If your hair frizzes straight after washing, a shampoo that says pH balanced or low pH is a fair thing to try, always followed by conditioner.")
      + _h("How far away should you hold a hair dryer?",
        f"About 15 cm, and keep it moving. In {_a('a lab test on hair samples', _DRY)}, hair was washed and dried 30 times. Held at 5 cm, the air reached 95 °C and caused the worst surface damage. At 15 cm it was 47 °C and took about a minute for a small lock of hair.",
        "The same test had a surprise: hair left to dry on its own was the only group with damage to the layer that glues the hair’s cells together. It was done on cut hair, not on people, so the sensible reading is simple. Gentle drying from a distance is fine, and close, very hot air is the habit to drop."),
    "faq": [
        ("What are the main types of hair products?", "Cleansers (shampoo, co-wash, clarifying shampoo), conditioners (rinse-out, mask, leave-in), styling products (mousse, gel, cream, spray) and protectors (heat protectant, oil)."),
        ("Is sulfate free shampoo necessary?", "Not for everyone. It can help dry, curly or treated hair. An oily scalp or heavy product use often needs a stronger shampoo now and then."),
        ("Is silicone bad for hair?", "No. It coats the hair and cuts friction. Some silicones do not rinse out with conditioner alone, so use a real shampoo regularly if you use them.")],
    "drop": ["How do you know your hair type?", "Which products do most people need?", "Changing with the season", "In what order should styling products go?", "Which suit thick or coily hair?"],
},
}


def _even(x):
    f = int(x)
    return f if x - f < .5 or (x - f == .5 and f % 2 == 0) else f + 1


def _need(now, want, weight):
    n = (want * 100 - now * (100 - weight)) / weight
    return "Already there" if n <= 0 else "Not possible" if n > 100 else f"{n:.0f}%"


_DIAG = [(600, 800), (900, 1200), (1200, 1600), (1500, 2000), (1800, 2400), (2400, 3200)]
_OVEN = [(1, 140), (2, 150), (3, 160), (4, 180), (5, 190), (6, 200), (7, 220), (8, 230), (9, 240)]

CALCS = {
"rounding-calculator": {
    "html": _h("Why does 2.5 sometimes round to 2?",
        f"Two rules are in common use, and they differ only when a number is exactly halfway. At school, a 5 always rounds up, so 2.5 becomes 3. In measurement work, {_a('the NIST guide to SI units', 'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors')} sends an exact half to the nearest even digit, so 2.5 becomes 2 and 3.5 becomes 4.",
        "The reason is fairness. If you always round halves up, a long column of numbers drifts upwards. Rounding to even sends about half of them each way. Some programming languages, including Python, round this way too, which is why code and a school answer can disagree. This calculator lets you pick either rule.")
      + _t("Exact halves under each rule", ("Number", "School rule", "Round half to even"), [(f"{x}", f"{int(x + .5)}", f"{_even(x)}") for x in (0.5, 1.5, 2.5, 3.5, 4.5)] + [("Total of the five: 12.5", "15", "12")])
      + _h("How do you round money and cash in Australia?",
        f"Cents are two decimal places, so $7.345 becomes $7.35. Cash is different, because there are no 1 and 2 cent coins. {_a('WA Consumer Protection', 'https://www.consumerprotection.wa.gov.au/consumer-protection/rounding')} explains that the total is rounded to the nearest 5 cents: 11 or 12 cents goes down to 10, and 13 or 14 goes up to 15. It applies to the whole bill, not each item, and a card payment is not rounded.",
        "To copy this, choose Nearest multiple of and enter 0.05. A bill of $19.92 gives 19.9, which is $19.90 in cash.")
      + _h("Significant figures or decimal places?",
        "Decimal places count digits after the point. Significant figures count from the first digit that is not zero, wherever the point is. Use decimal places for money and lengths, and significant figures when the numbers are very large or very small.")
      + _t("The same number both ways", ("Number", "2 decimal places", "2 significant figures"), [("1234.5678", "1234.57", "1200"), ("0.045678", "0.05", "0.046"), ("9.876", "9.88", "9.9")]),
    "faq": [("How do halves round?", "You choose. The school rule takes them away from zero, so 2.5 becomes 3. Round half to even takes 2.5 to 2 and 3.5 to 4."),
            ("How do I round to the nearest 5 cents?", "Choose nearest multiple and enter 0.05."),
            ("What is 0.125 rounded to 2 decimal places?", "0.13 with the school rule, and 0.12 with round half to even.")],
    "sources": [("NIST Special Publication 811, Appendix B.7: rules for rounding numbers", "https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors"), ("WA Consumer Protection: rounding", "https://www.consumerprotection.wa.gov.au/consumer-protection/rounding")]},
"binary-calculator": {
    "html": _h("How to add binary numbers by hand",
        "Work from the right, as you do with ordinary numbers. There are only four cases: 0 + 0 is 0, 0 + 1 is 1, 1 + 1 is 10 (write 0, carry 1), and 1 + 1 + 1 is 11 (write 1, carry 1).")
      + _t("1010 + 11, one column at a time", ("Column", "Add", "Write", "Carry"), [("Ones", "0 + 1", "1", "0"), ("Twos", "1 + 1", "0", "1"), ("Fours", "0 + 0 + 1", "1", "0"), ("Eights", "1 + 0", "1", "0")])
      + "<p>Reading the written digits from eights to ones gives 1101, which is 8 + 4 + 1 = 13.</p>"
      + _h("Subtracting, multiplying and dividing in binary",
        "To subtract, borrow a 1 from the next column when you need to. It is worth 2, not 10. So 1010 − 11 is 111, or 10 − 3 = 7.",
        "To multiply, copy the first number once for every 1 in the second, moving one place left each time, then add the copies. For 101 × 11, add 101 and 1010 to get 1111, which is 5 × 3 = 15.",
        "To divide, ask at each step whether the divisor fits. In binary the answer is only ever yes (1) or no (0). So 1010 ÷ 11 is 11 with remainder 1, or 10 ÷ 3 = 3 remainder 1.")
      + _h("How do computers store negative binary numbers?",
        f"They use two’s complement. Write the positive number with a fixed number of bits, flip every 0 and 1, then add 1. {_a('Cornell University’s notes', 'https://www.cs.cornell.edu/~tomf/notes/cps104/twoscomp.html')} walk through why it works: the computer can then subtract by adding.",
        "For minus 7 in 8 bits, start with 00000111, flip it to 11111000, and add 1 to get 11111001. When an answer here is negative, the calculator shows both the plain version with a minus sign and the two’s complement version.")
      + _t("How much fits in each size", ("Bits", "Without a sign", "Two’s complement"), [(b, f"0 to {2**b - 1:,}", f"−{2**(b - 1):,} to {2**(b - 1) - 1:,}") for b in (4, 8, 16, 32)]),
    "faq": [("What is 4 in binary?", "4 is 100: one 4, no 2 and no 1."),
            ("What is the largest 8 bit binary number?", "11111111, which is 255. With two’s complement the largest is 01111111, which is 127."),
            ("How do I check a binary sum?", "Change both numbers and the answer to decimal. For 1010 + 11 = 1101, check that 10 + 3 = 13.")],
    "sources": [("Cornell University: two's complement notes", "https://www.cs.cornell.edu/~tomf/notes/cps104/twoscomp.html"), ("Cornell University CS 3410: binary numbers and arithmetic", "https://www.cs.cornell.edu/courses/cs3410/2025fa/notes/numbers.html")]},
"grade-calculator": {
    "html": _h("What do I need on the final exam to pass?",
        "Multiply your target by 100, take away the points you already have, and divide by the weight of the exam. Points are each score times its weight. If you have 78% on a 20% task and 85% on a 30% task, you hold 4,110 points. To reach 50 overall you need 5,000, so you need 890 more from an exam worth 50%, which is 17.8%.")
      + _t("Score needed on a final exam worth 50%", ("Your mark so far", "To get 50", "To get 65", "To get 75", "To get 85"), [(f"{m}%",) + tuple(_need(m, t, 50) for t in (50, 65, 75, 85)) for m in (40, 50, 60, 70, 80, 90)])
      + _h("What counts as a pass, credit or distinction in Australia?",
        f"Many universities use bands like the ones below, which are {_a('Adelaide University’s', 'https://adelaide.edu.au/students/manage-study/assessments-exams/grade-point-average-and-weighted-average-mark/')}. Yours may set different cut-offs, so check before you choose a target.")
      + _t("Example grade bands", ("Grade", "Mark"), [("High distinction (HD)", "85 to 100"), ("Distinction (D)", "75 to 84"), ("Credit (C)", "65 to 74"), ("Pass (P)", "50 to 64"), ("Fail (F)", "0 to 49")])
      + _h("Watch for a hurdle requirement",
        f"A total of 50% does not always mean a pass. Some subjects set a hurdle, which is a minimum mark on one task. In the {_a('University of Melbourne law degree', 'https://law.unimelb.edu.au/students/jd/studies/assessment')}, for example, you need at least 50% on any task named as a hurdle as well as 50% overall.",
        "So if this calculator says you need 17.8% on the exam, look at your subject outline first. With a 50% exam hurdle, the real answer is 50%."),
    "faq": [("Can I type a mark such as 15 out of 20?", "Yes. Type 15/20 and then the weight, for example 15/20 30."),
            ("What if my exam is worth 100%?", "Then your exam mark is your final mark, and there is nothing to work out."),
            ("What is a weighted average mark (WAM)?", "It is the average of your marks across subjects, where bigger subjects count for more. This calculator works on one subject at a time.")],
    "sources": [("Adelaide University: grade point average and weighted average mark", "https://adelaide.edu.au/students/manage-study/assessments-exams/grade-point-average-and-weighted-average-mark/"), ("Melbourne Law School: assessment and hurdle requirements", "https://law.unimelb.edu.au/students/jd/studies/assessment")]},
"oven-temperature-converter": {
    "html": "<h2>Conventional to fan forced oven chart</h2>"
      + _t("Recipe temperatures as they are usually printed", ("Gas mark", "Conventional", "Fan forced", "Fahrenheit (usual)"), [(g, f"{c} °C", f"{c - 20} °C", f"{250 + 25 * g} °F") for g, c in _OVEN])
      + "<p>Recipe charts round to a number you can find on the dial, so 350 °F is printed as 180 °C even though the exact answer is 177 °C. A few degrees make no real difference in a home oven.</p>"
      + _h("How much do you lower the temperature for a fan oven?",
        f"Take off about 20 °C. {_a('Coles', 'https://www.coles.com.au/recipes-inspiration/home-ideas/oven-temperature-conversion')} gives the same rule, and adds that a recipe which does not say usually means a conventional oven. So 200 °C becomes 180 °C fan forced, and 170 °C fan forced means 190 °C conventional.",
        "American recipes usually take off 25 °F for a convection oven. That is only about 14 °C, so the two rules do not match exactly. This converter shows both. Some American ovens also lower the heat for you, so check the manual before you do it twice.",
        "The fan moves hot air across the food, which carries heat to it faster. Look at the food 5 to 10 minutes early the first time you convert a recipe.")
      + _h("When is the food safe, whatever the dial says?",
        f"Oven dials drift, so for meat use a thermometer in the thickest part. These are the {_a('Food Safety Information Council', 'https://www.foodsafety.asn.au/safe-cooking-temperatures/')} temperatures for Australia.")
      + _t("Safe temperature in the centre of the food", ("Food", "Temperature"), [("Chicken, turkey and duck, whole or minced", "75 °C"), ("Mince, sausages, hamburgers, rolled or stuffed roasts", "75 °C"), ("Leftovers being reheated", "75 °C"), ("Egg dishes such as quiche", "72 °C"), ("Fish fillets", "About 63 °C, or when it flakes easily")]),
    "faq": [("What is 180 °C conventional in a fan forced oven?", "About 160 °C."),
            ("What is 200 °C in a fan forced oven?", "About 180 °C."),
            ("What is 450 °F in a fan forced oven?", "450 °F is 232 °C in a conventional oven, so set a fan oven to about 210 °C."),
            ("What is 325 °F in a fan oven in Celsius?", "325 °F is 163 °C in a conventional oven, so set a fan oven to about 140 °C."),
            ("What is 170 °C fan in Fahrenheit?", "170 °C fan is like 190 °C conventional, which is 374 °F. Most recipes print this as 375 °F.")],
    "sources": [("Food Safety Information Council: safe cooking temperatures", "https://www.foodsafety.asn.au/safe-cooking-temperatures/"), ("Coles: oven temperature conversion", "https://www.coles.com.au/recipes-inspiration/home-ideas/oven-temperature-conversion")]},
"pythagorean-theorem-calculator": {
    "html": _h("How to check that a corner is square",
        "Builders call it the 3-4-5 method. Measure from the corner along one side, then along the other, and join the two marks. If the corner is a true right angle, the diagonal matches the table. Use the biggest size that fits, because a small error is easier to see over a longer distance.")
      + _t("3-4-5 in millimetres", ("First side", "Second side", "Diagonal should be"), [(f"{a:,} mm", f"{b:,} mm", f"{int((a * a + b * b) ** .5):,} mm") for a, b in _DIAG])
      + "<p>If the diagonal is too long, the corner is wider than 90°. If it is too short, the corner is narrower. For a rectangle such as a deck or slab, measure both diagonals as well: they should be the same.</p>"
      + _h("How long a ladder do you need?",
        f"A ladder, the wall and the ground make a right triangle. {_a('SafeWork NSW', 'https://www.safework.nsw.gov.au/hazards-a-z/ladders')} says to set an extension ladder at 1 to 4: the base goes 1 metre out for every 4 metres of height. To reach a wall at 4 metres, the sides are 4 and 1, so the ladder is √17, or about 4.12 metres, from the ground to that point.",
        f"That is not the size to buy. To step onto a roof or landing, the ladder must {_a('reach at least 1 metre past it', 'https://www.safework.nsw.gov.au/your-industry/construction/work-safely-at-heights-in-construction')}, so you would need more than 5 metres.")
      + _h("How to find the longest side, step by step",
        "For legs of 5 and 12: square each one to get 25 and 144, add them to get 169, and take the square root, which is 13. For a missing leg, subtract instead. With a longest side of 13 and a leg of 5, 169 − 25 = 144, and the square root of 144 is 12.")
      + _h("Is it a right triangle?",
        "Square all three sides. If the two smaller squares add up to the largest, it is a right triangle. If the largest square is bigger, the widest angle is more than 90°. If it is smaller, every angle is less than 90°. For sides 4, 5 and 6: 16 + 25 = 41, and 36 is smaller, so there is no right angle."),
    "faq": [("How do I use the 3-4-5 rule?", "Mark 3 units on one side of the corner and 4 on the other. If the distance between the marks is 5, the corner is square."),
            ("Does it give the angles?", "Yes. It shows the right angle and both of the other angles in degrees.")],
    "sources": [("SafeWork NSW: ladders", "https://www.safework.nsw.gov.au/hazards-a-z/ladders"), ("Wikipedia: Pythagorean theorem", "https://en.wikipedia.org/wiki/Pythagorean_theorem")]},
"fraction-calculator": {
    "drop": ["Mistakes that cause wrong answers", "Checking your answer"],
    "html": _h("Why can’t you just add the top and bottom numbers?",
        f"It is one of the most common fraction errors. Education researchers link it to not seeing a fraction as one number with a size ({_a('Teaching Fractions Toolkit, US Institute of Education Sciences', 'https://ies.ed.gov/ncee/rel/fractions-grade-6/pdf/Glossary.pdf')}). Check the size and the mistake shows itself: 1/2 + 1/3 cannot be 2/5, because 2/5 is 0.4 and you started with 0.5.",
        "So estimate first. Is each fraction near 0, a half or 1? 7/8 + 11/12 is close to 1 + 1, so the answer must be a little under 2. It is 43/24, or 1 19/24.")
      + _h("How to add mixed numbers",
        "Type the whole number, top and bottom for each one. For 1 1/2 + 2 3/4, the calculator turns them into 3/2 and 11/4, rewrites 3/2 as 6/4, and adds to get 17/4, which is 4 1/4. The Working line shows each step so you can copy the method, not only the answer."),
    "faq": [("Can it add mixed numbers?", "Yes. Use the whole number boxes. For a negative mixed number, put the minus sign on the whole number."),
            ("Does it show the working?", "Yes. The Working line shows the shared bottom number and the answer before it is simplified.")],
    "sources": [("US Institute of Education Sciences: developing effective fractions instruction", "https://ies.ed.gov/ncee/wwc/PracticeGuide/15"), ("US Institute of Education Sciences: Teaching Fractions Toolkit glossary", "https://ies.ed.gov/ncee/rel/fractions-grade-6/pdf/Glossary.pdf")]},
}


# Every source behind a guide, in full: (who, year, title, where, link, note)
REFS = {
"7-ways-to-make-your-bed-look-like-a-hotel-bed": [
    ("Li and others", "2024", "How do sleepwear and bedding fibre types affect sleep quality: a systematic review", "Journal of Sleep Research", _BED, ""),
    ("National Asthma Council Australia", "", "Dust mites trigger my asthma and allergies", "", _NAC, ""),
    ("Sleep Foundation", "", "Sateen vs percale", "", "https://www.sleepfoundation.org/bedding-information/sateen-vs-percale", ""),
    ("Tom’s Guide", "", "How to make your mattress feel like a 5 star hotel bed", "", "https://www.tomsguide.com/wellness/mattresses/how-to-make-your-mattress-feel-like-a-5-star-hotel-bed", "")],
"7-airport-outfits-that-look-effortless": [
    ("Clarke and others", "2021", "Compression stockings for preventing deep vein thrombosis in airline passengers", "Cochrane Database of Systematic Reviews", _COCH, "We read Cochrane’s summary."),
    ("Australian Department of Home Affairs", "", "TravelSECURE: traveller screening at airports", "", _TSEC, "")],
"white-shirt-vs-black-shirt-which-one-wins": [
    ("Ouyang and others", "2026", "From black to radiative cooling: how fabric radiative properties shape outdoor thermal comfort and heat strain under extreme conditions", "Building and Environment", _HEAT, "We read the summary, not the full paper."),
    ("Shkolnik, Taylor, Finch and Borut", "1980", "Why do Bedouins wear black robes in hot deserts?", "Nature", _ROBE, "We read the summary, not the full paper."),
    ("Cancer Council Australia", "", "Sun protective clothing", "", _SUN, ""),
    ("American Cleaning Institute", "", "Laundry basics", "", "https://www.cleaninginstitute.org/cleaning-tips/clothes/laundry-basics", "")],
"7-hair-products-for-every-hair-type": [
    ("Gavazzoni Dias and others", "2014", "The shampoo pH can affect the hair: myth or reality?", "International Journal of Trichology", _PH, ""),
    ("Gavazzoni Dias", "2019", "Pro and contra of cleansing conditioners", "Skin Appendage Disorders", _COWASH, ""),
    ("Lee and others", "2011", "Hair shaft damage from heat and drying time of hair dryer", "Annals of Dermatology", _DRY, ""),
    ("American Academy of Dermatology", "", "Tips for healthy hair", "", "https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips", "")],
}
# Close matches only: these replace the nine general cards and the old "Read next" list on improved guides.
NEXT = {
"7-ways-to-make-your-bed-look-like-a-hotel-bed": ["7-steps-to-style-a-duvet-cover-like-a-luxury-hotel", "6-pillow-arrangements-for-a-styled-bed", "7-ways-to-keep-white-bedding-bright"],
"7-airport-outfits-that-look-effortless": ["7-carry-on-essentials-for-stress-free-flights", "6-ways-to-pack-light-for-a-winter-trip", "6-ways-to-style-a-crossbody-bag"],
"white-shirt-vs-black-shirt-which-one-wins": ["7-ways-to-style-a-white-shirt", "7-blazer-rules-for-a-polished-look", "7-denim-rules-for-great-jeans"],
"7-hair-products-for-every-hair-type": ["7-hair-washing-mistakes-that-damage-your-hair", "7-hair-rules-for-healthy-hair", "7-ways-to-style-curly-hair"],
}


def refs_html(slug):
    import html
    e = html.escape
    rows = ""
    for who, year, title, where, url, note in REFS.get(slug, []):
        rows += (f'<li>{e(who)}{f" ({year})" if year else ""}. <a href="{e(url)}" target="_blank" rel="noopener">{e(title)}</a>.'
                 + (f" <i>{e(where)}</i>." if where else "") + (f' <span class="muted">{e(note)}</span>' if note else "") + "</li>")
    return f'<h2>References</h2><ol class="refs">{rows}</ol>' if rows else ""


def fold_contents(toc):
    """The contents list starts closed, so the steps are not pushed down on a phone."""
    return toc.replace("<b>In this guide</b><ul>", "<details><summary><b>In this guide</b></summary><ul>").replace("</ul></nav>", "</ul></details></nav>")


def cards_html(slug, by):
    import html
    e = html.escape
    return ('<h2>Read next</h2><div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem;max-width:640px">'
            + "".join(f'<a class="card" href="{s}.html"><img src="../{by[s]["image"]}" alt="" width="760" height="1140" loading="lazy" style="display:block;width:100%;height:auto"/><div style="padding:.5rem"><b style="font-size:.95rem;line-height:1.25">{e(by[s]["title"])}</b></div></a>' for s in NEXT[slug] if s in by) + "</div>")


def trim(slug, text):
    """Leave out a calculator section that only repeats another one."""
    import re
    for title in CALCS.get(slug, {}).get("drop", ()):
        text, n = re.subn(rf"<h2>{re.escape(title)}</h2>.*?(?=<h2>|$)", "", text, count=1, flags=re.S)
        assert n, title
    return text


def _merge(old, new):
    swap = {q.lower(): (q, a) for q, a in new}
    return [swap.pop(q.lower(), (q, a)) for q, a in old] + list(swap.values())


def guides(extra):
    """Change the guide text in place. Runs after every older batch."""
    for slug, r in GUIDES.items():
        x = extra[slug]
        drop = set(r["drop"])
        extra[slug] = dict(x, related=[], top=r["top"], sections=[s for s in x["sections"] if s[0] not in drop],
                           faq=_merge([f for f in x["faq"] if f[0] not in drop], r["faq"]))


def calcs(out):
    for slug, r in CALCS.items():
        out[slug]["faq"] = _merge(out[slug]["faq"], r["faq"])
        out[slug]["sources"] = r["sources"]
        out[slug]["more"] = r["html"]


def calc_byline(slug):
    import article, datetime
    return article.byline(datetime.date.fromisoformat(READ).strftime("%-d %B %Y")) if slug in CALCS else ""


def calc_note(slug):
    return ('The sums here are checked by automatic tests each time the calculator changes. Found a mistake? <a href="../contact.html">Tell us</a>.') if slug in CALCS else ""


def fold_list(slug, head, items):
    if slug not in CALCS:
        return f'{head}<ul class="list">{items}</ul>'
    return f'<details style="margin:1.5rem 0"><summary><b>{head[4:-5]}</b></summary><ul class="list">{items}</ul></details>'
