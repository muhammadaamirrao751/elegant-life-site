"""The men's shirt section on the white shirt vs black shirt guide."""
import html

SLUG = "white-shirt-vs-black-shirt-which-one-wins"
FAQ = [("What pants go with a black shirt for men?",
        "Stone chinos, dark blue jeans and navy tailored trousers all go with a black shirt, and cream shorts work in summer. If you wear black trousers, choose a different texture from the shirt so the outfit doesn't look like a mismatched suit.")]
CSS = 'style="border:1px solid var(--line);padding:.5rem;text-align:left;vertical-align:top"'
ROWS = [
    ("Black shirt, stone chinos", "Stone cotton chinos", "Dark brown loafers, dark brown belt", "Lunch, smart casual work"),
    ("Black denim shirt, dark jeans", "Dark indigo jeans", "Black leather boots, black belt", "Weekends, cooler nights"),
    ("Black shirt, navy trousers", "Navy tailored trousers", "Black Derby shoes, black belt", "Dinner, evening events"),
    ("Black short sleeve shirt, cream shorts", "Cream shorts ending just above the knee", "White low trainers, tan woven belt", "Hot days, holidays"),
]


def section():
    e = html.escape
    table = (f'<div style="overflow-x:auto" tabindex="0" role="region" aria-label="Men\'s black shirt outfits"><table style="border-collapse:collapse;width:100%;font-size:.92rem">'
             "<caption><b>Four black shirt outfits for men</b></caption><thead><tr>"
             + "".join(f'<th scope="col" {CSS}>{h}</th>' for h in ("Outfit", "Trousers", "Shoes and belt", "Best for")) + "</tr></thead><tbody>"
             + "".join("<tr>" + "".join(f"<td {CSS}>{e(c)}</td>" for c in r) + "</tr>" for r in ROWS) + "</tbody></table></div>")
    return f"""<h2>Black shirt outfit ideas men can wear this week</h2>
<p>Most black shirt outfit ideas men search for come down to two things: how the shirt fits, and what sits below it. The four below use pieces many wardrobes already have. They also work as shirt outfit ideas for men who don't own a black shirt yet, because white can replace black in three of them. The second one covers denim shirt outfit ideas for men.</p>
<h3>Check the fit first</h3>
<p>The shoulder seam should sit where your shoulder ends, not down your arm. With your arms relaxed, a long sleeve should stop at the wrist bone. Length decides whether you tuck: an untucked shirt looks right when the hem reaches about halfway down your fly, while a shirt you plan to tuck needs roughly 10 cm more so it stays in when you sit. Here's a quick test with a tape measure. Lay the shirt flat, measure armpit to armpit and double it. For a regular fit, that number should be about 10 cm more than your chest.</p>
<h3>Four outfits, with shoes and belt</h3>
<p>Wear a black shirt with stone chinos, dark brown loafers and a dark brown belt. Try a black denim shirt with dark indigo jeans, black boots and a black belt. For evening, put a black shirt with navy tailored trousers, black Derby shoes and a black belt. In summer, a black short sleeve shirt goes with cream shorts, white trainers and a tan woven belt.</p>
{table}
<h3>Colours that work, and the ones that fight</h3>
<p>Stone, cream, navy, mid grey and olive all sit well under black. Dark brown shoes suit the lighter trousers, and black shoes suit navy or grey. Very bright trousers pull the eye away from the shirt, and pale tan shoes can look abrupt against black and navy. All black is harder than it sounds. Two blacks rarely match, so change the texture: a smooth cotton shirt with wool trousers or black denim looks chosen, not accidental.</p>
<h3>Fabric for an Australian summer</h3>
<p>Black takes in more heat from the sun than white, so cloth matters. As a rough guide, look for cotton of about 110 to 130 gsm or a linen blend on hot days, and keep a denim shirt, often 150 gsm or more, for evenings and cooler months. Black cotton fades with washing and sun. Wash it inside out in cold water, dry it in the shade and keep a lint roller near the door.</p>
<p>Building the rest of the wardrobe? See <a href="7-steps-to-build-a-capsule-wardrobe-in-a-week.html">how to build a capsule wardrobe in a week</a>, and use these <a href="7-denim-rules-for-great-jeans.html">denim rules for great jeans</a> to choose the pair that goes under it.</p>"""
