"""Second batch of search-led guide improvements (13 December 2026).

Chosen from Search Console impressions. General, checkable advice only: no invented
testing, prices or promises. Skin and hair points follow American Academy of
Dermatology public guidance. Replaces the older bulk text for these guides.
"""
AAD = "American Academy of Dermatology"

META = {
    "5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each": (
        "5 Skincare Mistakes That Age Your Skin, and the Fixes",
        "Five skincare habits that can make skin look older: skipping sunscreen, over-exfoliating, sleeping in makeup and more, with a simple fix for each."),
    "7-ways-to-get-glowing-skin-without-makeup": (
        "How to Get Glowing Skin Without Makeup: 7 Habits",
        "How to get glowing skin without makeup: gentle cleansing, moisturiser on damp skin, weekly exfoliation, daily sunscreen and realistic timing."),
    "7-steps-for-a-relaxing-sunday-skincare-reset": (
        "Sunday Skincare Reset: A Relaxing 7-Step Routine",
        "What a Sunday skincare reset is and how to do one in order: cleanse, exfoliate gently, mask, serum and moisturiser, with tips for sensitive skin."),
    "6-serum-ingredients-that-matter": (
        "Serum Ingredients to Look For: 6 That Matter",
        "Six serum ingredients to look for and what each is usually chosen for, how to layer them, which to use at night and how to patch test."),
    "vitamin-c-vs-retinol-which-one-wins": (
        "Retinol or Vitamin C: Which Should You Use?",
        "Retinol or vitamin C? Compare what each is usually used for, when to apply them, how beginners can start and who should avoid retinoids."),
    "7-ways-to-make-a-small-living-room-look-bigger": (
        "How to Make a Small Living Room Look Bigger",
        "How to make a small living room look bigger: clear the window, hang one large mirror, show more floor, keep colours calm and hide clutter."),
    "6-ways-to-pack-light-for-a-winter-trip": (
        "How to Pack Light for Cold Weather: 6 Easy Ways",
        "How to pack light for cold weather: thin warm layers, one coat, one pair of boots, matching colours and a simple list for a short winter trip."),
    "7-blazer-rules-for-a-polished-look": (
        "Blazer Rules: How a Blazer Should Fit and Button",
        "Blazer rules for a polished look: how the shoulders, sleeves and length should fit, which buttons to fasten and what to wear underneath."),
    "6-steps-to-get-dressed-in-10-minutes": (
        "How to Get Dressed in 10 Minutes: 6 Easy Steps",
        "How to get dressed in 10 minutes: plan the night before, use a simple outfit formula, keep backup looks and set up your wardrobe for speed."),
    "7-ways-to-make-your-hair-grow-faster": (
        "Can You Make Hair Grow Faster? 7 Hair Care Habits",
        "Can you make hair grow faster? What affects hair growth, how to cut breakage so you keep length, and when shedding is worth seeing a doctor about."),
}

EXTRA = {
    "5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each": {
        "sections": [
            ("Which skincare mistake matters most?", [
                "Skipping sun protection. Sun exposure is a major cause of early lines and uneven tone. Use a broad-spectrum, water-resistant sunscreen of SPF 30 or higher on uncovered skin, and reapply every two hours outdoors and after swimming or sweating. Shade and a hat help too."]),
            ("Can you exfoliate too much?", [
                "Yes. Over-exfoliating can leave skin red and irritated. The stronger the method, the less often you should use it, and two or three times a week is an upper limit, not a target. Take extra care if you use a retinoid or benzoyl peroxide, and do not exfoliate sunburnt or broken skin."]),
            ("How do you fix a routine that stings?", [
                "Go back to basics for a while: a gentle cleanser, a plain moisturiser and sunscreen. When your skin feels calm, add one product at a time so you can tell which one caused trouble."]),
        ],
        "table": (("Mistake", "Simple fix"), [
            ("Skipping sunscreen", "Put it by your toothbrush and use it every morning"),
            ("Scrubbing often", "Exfoliate less and moisturise straight after"),
            ("Sleeping in makeup", "Cleanse before bed, even a quick gentle one"),
            ("Many active products at once", "Start one at a time"),
            ("No moisturiser", "Choose a light lotion if your skin is oily"),
        ]),
        "faq": [
            ("Do you need many products?", "No. A short routine you follow daily is a good base."),
            ("How long before a routine shows results?", "Give a new product several weeks, unless it irritates you."),
            ("When should you see a professional?", "For lasting irritation, sudden changes, or a mark that looks new or different."),
        ],
        "related": ["7-skincare-rules-for-healthy-skin", "7-steps-for-the-perfect-night-skincare-routine", "7-skincare-mistakes-that-dry-out-your-skin"],
    },
    "7-ways-to-get-glowing-skin-without-makeup": {
        "sections": [
            ("How can you get a natural glow?", [
                "Healthy looking skin usually comes from a few steady habits: wash gently with a mild cleanser and your fingertips, pat dry, and put on moisturiser while the skin is still a little damp.",
                "In the morning, finish with a broad-spectrum sunscreen of SPF 30 or higher. It helps protect against the uneven tone and early lines that sun exposure causes."]),
            ("How often should you exfoliate?", [
                "Once a week is a gentle start. Exfoliating more is not better. If your skin stings, turns red or feels tight, stop until it settles."]),
            ("Do sleep, water and food help?", [
                "They support your general health, which can show in your skin, but none of them is a quick fix. A regular bedtime, drinking when you are thirsty and eating a variety of fruit and vegetables are sensible habits."]),
        ],
        "faq": [
            ("Does drinking water make skin glow?", "Staying hydrated is good for you, but extra water is not a quick skin fix."),
            ("How long does it take?", "Think in weeks, not days, and change one thing at a time."),
            ("What if skin stays dull or irritated?", "Ask a pharmacist or dermatologist."),
        ],
        "related": ["7-affordable-swaps-for-glowing-skin", "7-ingredients-for-glowing-skin", "7-skincare-rules-for-healthy-skin"],
    },
    "7-steps-for-a-relaxing-sunday-skincare-reset": {
        "sections": [
            ("What is a Sunday skincare reset?", [
                "It is a slower weekly session where you cleanse well, care for your skin without rushing and get ready for the week. It adds a little calm to your normal routine and does not replace it."]),
            ("How do you build a skincare reset routine?", [
                "Work in this order: cleanse, exfoliate gently, rinse off, apply a mask, then serum, moisturiser, eye care and lip balm. Follow the time on the mask packet.",
                "Moisturise soon after exfoliating, because exfoliating can dry the skin. Leave out any step you do not enjoy or your skin does not need."]),
            ("Can you do a reset on sensitive skin?", [
                "Keep it short: a gentle cleanse, a hydrating mask you already know, and moisturiser. Skip exfoliation if your skin is irritated, sunburnt or broken, or if you have used a retinoid that night."]),
        ],
        "faq": [
            ("How often should you do a reset?", "Once a week is plenty."),
            ("Should you exfoliate and use retinol the same night?", "It can irritate, so keep them on separate nights."),
            ("Should you try a new product during a reset?", "Test it first on a small spot twice a day for seven to 10 days."),
        ],
        "related": ["7-steps-for-the-perfect-night-skincare-routine", "7-skincare-rules-for-healthy-skin", "5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each"],
    },
    "6-serum-ingredients-that-matter": {
        "sections": [
            ("Which serum ingredients should you look for?", [
                "Start with your main aim, then pick one ingredient for it. A short table helps you compare."]),
            ("How do you layer serums?", [
                "Cleanse first, apply the thinnest serum, let it settle, then moisturise. In the morning, finish with sunscreen.",
                "Add one new product at a time. Test it on a small spot twice a day for seven to 10 days, and stop if the skin turns red, itchy or swollen."]),
        ],
        "table": (("Ingredient", "Usually chosen for", "Good to know"), [
            ("Vitamin C", "Brighter, more even looking skin", "Often used in the morning"),
            ("Hyaluronic acid", "Hydration", "Follow with moisturiser"),
            ("Niacinamide", "A calmer looking complexion", "Fits morning or night"),
            ("Retinol", "Fine lines and texture", "Night use, not during pregnancy"),
            ("Peptides", "A firmer feel", "Evidence varies between products"),
            ("Squalane", "Softness", "A light oil, usually applied late in the routine"),
        ]),
        "faq": [
            ("Can you use retinol in pregnancy?", "No. Do not use retinoids during pregnancy, and ask a doctor or pharmacist about other products."),
            ("Which ingredient suits dry skin?", "Hyaluronic acid and squalane are common choices, along with a good moisturiser."),
            ("Do more serums work better?", "Not necessarily. More layers can mean more irritation."),
        ],
        "related": ["7-ways-to-use-a-vitamin-c-serum", "vitamin-c-vs-retinol-which-one-wins", "7-ingredients-for-glowing-skin"],
    },
    "vitamin-c-vs-retinol-which-one-wins": {
        "sections": [
            ("Should you use retinol or vitamin C?", [
                "It depends on your aim, so neither one wins for everyone. Vitamin C is usually chosen for brighter, more even looking skin. Retinol is usually chosen for fine lines and texture. Neither works overnight."]),
            ("Can you use both?", [
                "A common routine is vitamin C in the morning under sunscreen and retinol at night. Start retinol at a low strength every other night, then moisturise.",
                "Do not use retinoids if you are pregnant, and ask a doctor if you are breastfeeding or planning a pregnancy."]),
            ("How should a beginner start?", [
                "Add only one of them first. Test a small area, use it for a few weeks, and add the second only if your skin stays comfortable. Stop if it burns, swells or stays irritated."]),
        ],
        "table": (("", "Vitamin C", "Retinol"), [
            ("Usual aim", "Brightness and tone", "Lines and texture"),
            ("Usual time", "Morning", "Night"),
            ("Watch for", "Stinging", "Dryness, peeling and sun sensitivity"),
        ]),
        "faq": [
            ("Can beginners use retinol?", "Many can, by starting low and slow. With very sensitive skin or a skin condition, ask a professional first."),
            ("Do you need sunscreen with these?", "Yes. Use sunscreen every day, especially with retinol."),
            ("Can you use them in the same routine?", "Some people do, but keeping them at different times of day is gentler for many."),
        ],
        "related": ["7-ways-to-use-a-vitamin-c-serum", "6-serum-ingredients-that-matter", "7-steps-for-the-perfect-night-skincare-routine"],
    },
    "7-ways-to-make-a-small-living-room-look-bigger": {
        "sections": [
            ("How do you make a small living room look bigger?", [
                "Start with light. Keep the window clear, hang curtains wide so they stack beside the glass, and place one large mirror where it reflects daylight.",
                "Keep the colour calm. Similar light shades on the walls, rug and larger furniture help the room read as one space. Add interest with texture, such as a knit throw or a woven basket."]),
            ("What furniture works best in a small living room?", [
                "Choose pieces you can see under. Slim legs show more floor. A low two-seat sofa, a slim or glass coffee table and one chair often leave more breathing space than a large corner lounge.",
                "Keep walkways clear. Pull furniture a little off the wall only if you can still move around it easily."]),
            ("What should you avoid?", [
                "Too many small items, a rug so small it floats on its own, and tall furniture in front of the window. Use closed storage for things you do not need every day."]),
        ],
        "faq": [
            ("Does a big mirror really make a room look bigger?", "It can, especially when it reflects a window or a light wall. A mirror facing a dark corner adds little."),
            ("Should a small living room be painted white?", "Not necessarily. Any light neutral can work, and one deeper wall can look good in a room with plenty of daylight."),
            ("What size rug suits a small living room?", "One large enough for at least the front legs of the sofa and chair to sit on it."),
        ],
        "related": ["8-small-living-room-ideas-that-feel-bigger", "rug-vs-no-rug-in-a-small-living-room-which-one-wins", "7-ways-to-style-a-cream-sofa"],
    },
    "6-ways-to-pack-light-for-a-winter-trip": {
        "sections": [
            ("How do you pack light for cold weather?", [
                "Pack thin layers instead of bulky pieces, keep to two or three colours that all match, and wear your heaviest coat and shoes while travelling."]),
            ("What layers do you need in winter?", [
                "A base layer next to the skin, a warm middle layer such as a jumper or fleece, and an outer layer that blocks wind or rain."]),
            ("What should be on a short winter packing list?", [
                "Adjust this for your trip and the forecast. For about four days: one coat, one pair of boots, two jumpers, two or three tops, two bottoms, sleepwear, underwear and warm socks, plus a hat, gloves and scarf."]),
        ],
        "faq": [
            ("How many jumpers should you pack?", "Two is often enough for a short trip."),
            ("Do compression bags save weight?", "No. They save space, so still check your luggage weight limit."),
            ("Should you check the weather first?", "Yes. Check the forecast for your destination a few days before you pack."),
        ],
        "related": ["7-airport-outfits-that-look-effortless", "6-winter-bag-colours-that-go-with-everything", "7-carry-on-essentials-for-stress-free-flights"],
    },
    "7-blazer-rules-for-a-polished-look": {
        "sections": [
            ("How should a blazer fit?", [
                "The shoulder seam should sit at the edge of your shoulder. The front should close without pulling across, and you should be able to reach forward comfortably.",
                "Sleeves that end around the wrist bone look neat. A tailor can usually shorten sleeves more easily than change the shoulders, so buy for the shoulders first."]),
            ("Which buttons should you fasten?", [
                "On a two-button blazer, fasten the top one. On three buttons, the middle one is usual. Leave the bottom one open, and unbutton when you sit. Many women's styles are also worn open."]),
            ("What should you wear under a blazer?", [
                "A fine knit, a plain tee, a shirt or a simple camisole all work. With a long blazer, try straight trousers or slim jeans so the shape stays clear."]),
        ],
        "faq": [
            ("Which blazer colour is most useful?", "Black, navy, camel and grey go with many outfits."),
            ("Can you wear a blazer with jeans?", "Yes. A plain tee and simple shoes keep it relaxed."),
            ("Should a blazer be oversized?", "It can be, if the shape looks intended and the sleeves do not cover your hands."),
        ],
        "related": ["7-ways-to-wear-a-blazer-casually", "7-denim-rules-for-great-jeans", "7-details-of-a-perfect-outfit"],
    },
    "6-steps-to-get-dressed-in-10-minutes": {
        "sections": [
            ("How do you get dressed quickly in the morning?", [
                "Make the choices earlier. Check the weather the night before, lay out the outfit, including underwear and shoes, and hang it where you will see it."]),
            ("What is an easy outfit formula?", [
                "One bottom, one plain top, one layer and shoes you can walk in. For example: straight jeans, a white tee, a blazer and loafers. Or a knit dress, a long coat and ankle boots."]),
            ("How do you set up your wardrobe for speed?", [
                "Hang items by type, keep daily pieces at eye level and put out-of-season clothes away. Photograph outfits that work, so you can copy them on a busy day."]),
        ],
        "faq": [
            ("How many backup outfits should you have?", "Two or three cover most rushed days."),
            ("Does a capsule wardrobe help?", "Yes, because most pieces already go together."),
            ("What if nothing feels right?", "Wear a backup outfit and note what felt wrong, then sort it out later."),
        ],
        "related": ["7-steps-to-build-a-capsule-wardrobe-in-a-week", "7-details-of-a-perfect-outfit", "7-denim-rules-for-great-jeans"],
    },
    "7-ways-to-make-your-hair-grow-faster": {
        "sections": [
            ("Can you make hair grow faster?", [
                "Not by much with styling habits. Growth is mostly set by genes, age and health. What you can do is break less hair, so more length stays on your head. Scalp massage and oiling can feel pleasant, but treat them as care, not a promise."]),
            ("How do you reduce breakage?", [
                "Put shampoo on the scalp and conditioner through the lengths. Wrap hair in a towel or T-shirt instead of rubbing it.",
                "Use a wide-tooth comb and start at the ends. Let straight hair dry a little before combing; comb tight curls while damp. Limit heat tools, use a heat protectant, and keep tight styles for occasions."]),
            ("When should you see a doctor about hair?", [
                "It is normal to shed about 50 to 100 hairs a day. See a doctor or dermatologist for sudden or heavy shedding, patches, thinning or a sore scalp. Ask before taking hair supplements, as too much of some nutrients can make hair loss worse."]),
        ],
        "faq": [
            ("Do trims make hair grow faster?", "No. Trimming removes split ends but does not change growth at the scalp."),
            ("Does diet matter?", "Yes, a diet very low in protein or some nutrients can affect hair. A varied, balanced diet helps."),
            ("Do you need to oil your hair?", "No. It is optional, and a heavy oil may not suit an oily or flaky scalp."),
        ],
        "related": ["7-hair-washing-mistakes-that-damage-your-hair", "7-hair-products-for-every-hair-type", "7-ways-to-style-curly-hair"],
    },
}


# Hotel bed guide, rewritten 19 December 2026. Sizes: KAS Australia and Linen House size guides. Weaves: Sleep Foundation.
EXTRA["7-ways-to-make-your-bed-look-like-a-hotel-bed"] = {
    "sections": [
        ("How do hotels make beds look so crisp?", [
            "Mostly through order and tension. Each layer is pulled flat before the next one goes on, the corners are folded and tucked, and there's very little loose fabric left to wrinkle. White cotton helps the effect because creases and colours don't compete with the shape.",
            "You don't need a new set to try it. Make the bed you own with more care first, then add the one layer you're missing."]),
        ("How do you make the bed, step by step?", [
            "Smooth the mattress protector, then the fitted sheet, working from the centre outwards. Lay the flat sheet with its finished side facing down, so the right side shows when you fold it back.",
            "Spread the quilt and shake it until the filling sits evenly. Turn the top back by about 30 cm, or whatever looks balanced on your bed. Stand the large pillows against the headboard, put the sleeping pillows in front and lay a folded throw across the foot."]),
        ("Should the sheets be tucked in or left loose?", [
            "Tuck the flat sheet for the hotel look. It takes a little longer, and some sleepers hate having their feet held down. If that's you, tuck only the sides near the foot or leave the flat sheet out."]),
        ("How do you fold the corners?", [
            "Tuck the foot of the flat sheet under the mattress. Pick up the side edge about an arm's length from the corner and lay it on top of the bed. Tuck the part left hanging, drop the fold and tuck that under too. Repeat on the other side."]),
        ("What size quilt cover gives the hotel drape?", [
            "The Australian size guides from KAS and Linen House list a queen mattress at 153 x 203 cm and a queen quilt cover at 210 x 210 cm, which leaves about 28 cm hanging on each side. A king cover is 245 x 210 cm. On a queen mattress it leaves about 46 cm a side, so it looks fuller but weighs more and can reach for the floor on a low bed.",
            "For other beds, the usual quilt cover sizes are 140 x 210 cm for a single, 180 x 210 cm for a double and 245 x 210 cm for a king, whose mattress is 183 x 203 cm. Countries use different sizes under the same names, so measure your mattress and read the packet."]),
        ("How many pillows does a hotel bed need?", [
            "Two on a single or double looks tidy. A queen or king can take four: two large square ones at the back and two sleeping pillows in front. In Australia a standard pillowcase is 48 x 73 cm and a European one is 65 x 65 cm. Every extra pillow has to go somewhere at night, so stop when it becomes a chore."]),
        ("Which fabrics feel like a hotel bed?", [
            "Cotton percale is the usual choice for a crisp, cool finish. It's a plain one-over, one-under weave, and Sleep Foundation notes most percale sheets have a thread count of at least 200. Cotton sateen feels silkier, has a slight shine and tends to hold more warmth. A very high thread count doesn't fix a fibre or weave you don't like."]),
        ("How do you keep it looking good every day?", [
            "Shake the quilt towards the head of the bed, pull the sheet tight and fluff the pillows. It takes a couple of minutes. White shows every mark, so wash sheets and pillowcases about once a week and follow the care label."]),
    ],
    "table": (("Order", "Layer", "What it does", "Queen bed note (Australian sizes)"), [
        ("1", "Mattress protector", "Keeps the mattress clean", "For a 153 x 203 cm mattress"),
        ("2", "Topper (optional)", "Adds softness", "Check the fitted sheet is deep enough for both"),
        ("3", "Fitted sheet", "Gives a flat base", "Match the mattress depth as well as the size"),
        ("4", "Flat sheet (optional)", "Makes the folded-back edge", "Tuck the foot and corners"),
        ("5", "Quilt in its cover", "Warmth and shape", "210 x 210 cm, or 245 x 210 cm for a deeper drape"),
        ("6", "Pillows", "Height at the head", "European 65 x 65 cm behind, standard 48 x 73 cm in front"),
        ("7", "Folded throw", "Finishes the foot", "Fold in thirds across the lower end"),
    ]),
    "faq": [
        ("Why do hotel beds feel better?", "Freshly washed linen, a smooth tight base and a mattress that suits you all play a part. Making your own bed well changes the look more than the mattress underneath."),
        ("Do I need a bed skirt for the hotel look?", "No. It hides legs and storage boxes, which helps on a high frame. A neat platform bed doesn't need one."),
        ("Do I need a flat sheet?", "No. A fitted sheet and a quilt cover are enough. A flat sheet gives the folded-back edge and adds one more thing to wash."),
        ("How often should bedding be washed?", "About once a week for sheets and pillowcases is a common habit. Quilts and protectors need it less often, so go by their care labels."),
    ],
    "related": ["7-steps-to-style-a-duvet-cover-like-a-luxury-hotel", "6-pillow-arrangements-for-a-styled-bed", "7-ways-to-keep-white-bedding-bright"],
}


# Sleep cooler and bamboo sheets, rewritten 19 December 2026. Sources: Sleep Foundation, CHOICE (tog), US FTC (bamboo labels).
EXTRA["7-ways-to-sleep-cooler-on-hot-nights"] = {
    "sections": [
        ("What bedding is coolest for hot sleepers?", [
            "Start with cotton percale or linen. Percale is a tight plain weave with a crisp feel. Linen has a looser, rougher hand and creases easily, which you either like or you don't.",
            "Sateen feels silkier but tends to hold more warmth, so save it for cooler months if you wake up hot."]),
        ("Does a lighter duvet help on hot nights?", [
            "Usually, yes. Some quilts carry a tog number, which rates how much warmth they trap. CHOICE, the Australian consumer group, says 1 to 4 tog suits summer. If even that feels heavy, sleep under a single sheet and keep a thin layer at the foot."]),
        ("What should you do before bedtime?", [
            "Close blinds or curtains on the sunny side during the day. When the air outside is cooler than inside, open windows to let it through, if it's safe to do so.",
            "Take away the heavy layers early, so they aren't holding warmth when you get in. Keep a glass of water near the bed and wear light, loose sleepwear."]),
        ("What if it is still too hot?", [
            "A fan can help air move across your skin. A lukewarm shower before bed may help you feel more comfortable. Sleeping in the coolest room of the home is worth trying.",
            "New sheets can't cool a hot room. Very hot weather can be dangerous, especially for babies, older people and people who are unwell. Follow your local health service's heat advice and get medical help for signs of heat illness. In Australia, call 000 in an emergency."]),
    ],
    "table": (("Fabric", "How it feels", "On hot nights", "Care"), [
        ("Cotton percale", "Crisp and matte", "A common first choice", "Easy to machine wash"),
        ("Linen", "Textured, softens with use", "Loose and airy", "Creases; follow the label"),
        ("Cotton sateen", "Silky with a slight shine", "Tends to feel warmer", "Follow the label"),
        ("Lyocell or viscose, including from bamboo", "Smooth and drapey", "Comfortable for many; weave matters", "Gentle cycle unless the label says more"),
    ]),
    "faq": [
        ("Why do I get hot at night under a duvet?", "The filling traps body heat, and a warm room adds to it. A lower warmth rating or fewer layers is the first thing to try. Ongoing night sweats are worth raising with a doctor."),
        ("Should I sleep with a fan on?", "Many people do. It moves air but doesn't lower the room temperature, so it isn't enough on its own in extreme heat."),
        ("Are cooling pillows worth it?", "Some feel cool at first and then warm up. A breathable cotton or linen pillowcase is a cheaper thing to try first."),
        ("What room temperature is good for sleep?", "The Sleep Foundation describes around 18.3°C (65°F) as generally ideal. Comfort differs between people, so adjust layers to suit you."),
    ],
    "related": ["6-sheet-fabrics-to-know-for-better-sleep", "6-reasons-bamboo-sheets-feel-so-soft", "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom"],
}
EXTRA["6-reasons-bamboo-sheets-feel-so-soft"] = {
    "sections": [
        ("Why do bamboo sheets feel smooth?", [
            "Most fabric sold as bamboo is viscose (rayon) or lyocell made from bamboo pulp. The plant is turned into a new, very smooth fibre, and that fibre and the weave give the silky drape.",
            "The US Federal Trade Commission says rayon made from bamboo keeps no trace of the bamboo plant and should be labelled as rayon, for example \"rayon made from bamboo\"."]),
        ("Are bamboo sheets softer than cotton?", [
            "Often they feel smoother and drape more than crisp cotton percale. Cotton sateen can feel close. Softness varies a lot between brands, so touch a sample if you can."]),
        ("Do bamboo sheets sleep cooler?", [
            "Many people find them comfortable in warm weather. There's no promise in the fibre name alone: a heavy, tight weave will still hold heat."]),
        ("What should you check on the label?", [
            "Look for the fibre name, the weave such as sateen or percale, and the washing instructions. \"Viscose\" or \"rayon\" means the fibre was chemically processed. Lyocell is made with a different solvent process. Be wary of health or eco claims that come with no test behind them."]),
        ("What are the downsides?", [
            "They often cost more than basic cotton. Many ask for a gentler wash and less heat, and some take longer to dry. If you like a crisp, cool-to-the-touch bed or wash everything hot, cotton percale may suit you better."]),
    ],
    "table": (("", "Bamboo viscose (rayon)", "Bamboo lyocell", "Cotton percale"), [
        ("Feel", "Very smooth, drapey", "Smooth, drapey", "Crisp, matte"),
        ("Breathability", "Depends on weight and weave", "Depends on weight and weave", "Highly breathable weave"),
        ("Washing", "Usually gentle and cool", "Usually gentle", "Usually easiest"),
        ("Wear", "Avoid rough fabrics and high heat", "Avoid rough fabrics and high heat", "Varies with yarn quality"),
    ]),
    "faq": [
        ("How do you wash bamboo sheets?", "Use a gentle cycle with mild detergent and avoid high heat unless the label allows it."),
        ("Do bamboo sheets pill or shrink?", "Any sheet can pill from friction, and heat can shrink them. Wash apart from towels and zips and follow the care label."),
        ("Are bamboo sheets good for sensitive skin?", "Some people like the smooth feel. No fabric suits everyone, so check the returns policy, and ask a doctor about ongoing skin trouble."),
        ("How long do bamboo sheets last?", "It depends on the yarn, the weave and how they're washed. A clear warranty tells you more than a marketing claim."),
    ],
    "related": ["6-sheet-fabrics-to-know-for-better-sleep", "7-ways-to-sleep-cooler-on-hot-nights", "7-guest-bedroom-ideas-that-feel-like-a-hotel"],
}


# Four bedroom guides, rewritten 19 December 2026. Sizes: KAS Australia and Linen House. Weaves: Sleep Foundation. Light colour: ENERGY STAR.
EXTRA["6-sheet-fabrics-to-know-for-better-sleep"] = {
    "sections": [
        ("What is the best sheet fabric for hot sleepers?", [
            "Try cotton percale or linen first. Both let air move, though they feel nothing alike. Your room temperature, quilt and sleepwear matter as much as the sheet, so changing only one may not be enough."]),
        ("Percale or sateen: which should you choose?", [
            "Both are weaves, usually sold in cotton. Percale goes one over, one under and feels crisp and matte. Sateen leaves longer threads on the surface, so it feels silkier, shines a little and tends to hold more warmth. Pick percale if you wake up hot and sateen if you like a smooth, draped bed."]),
        ("What thread count matters?", [
            "Less than the label suggests. Sleep Foundation notes most percale sheets have a thread count of at least 200. Beyond a sensible weave, the fibre and finish change the feel more than a big number does."]),
        ("Which sheets are easiest to wash and dry?", [
            "Cotton percale is usually the least fussy. Linen is hard-wearing but creases. Viscose and lyocell often ask for a gentle cycle and less heat, and thick flannel takes longest to dry. The care label wins over any general rule."]),
        ("What should you check on the label?", [
            "Read the fibre content first, because sateen and percale describe a weave, not a fibre. Fabric sold as bamboo is usually viscose or lyocell made from bamboo pulp. Check the fitted sheet depth against your mattress too."]),
    ],
    "table": (("Fabric", "Feel", "Warmth", "Care", "Suits"), [
        ("Cotton percale", "Crisp, matte", "Cool to medium", "Easy", "Hot sleepers"),
        ("Cotton sateen", "Smooth, soft shine", "Medium", "Follow the label", "A dressed-up bed"),
        ("Linen", "Textured, airy", "Cool", "Creases", "Warm weather"),
        ("Bamboo viscose or lyocell", "Silky, drapey", "Varies with weight", "Often gentle wash", "A soft feel"),
        ("Tencel lyocell", "Smooth, fluid", "Varies with weight", "Often gentle wash", "Less creasing"),
        ("Cotton flannel", "Brushed, soft", "Warm", "Slow to dry", "Cold nights"),
    ]),
    "faq": [
        ("Are linen sheets rough at first?", "They can feel firm when new. Many people find they soften with washing."),
        ("Do high thread count sheets last longer?", "Not on their own. Yarn quality, weave and washing habits matter more."),
        ("What sheets suit cold sleepers?", "Flannel is the warm choice, and sateen is a middle ground."),
        ("What size sheets do I need in Australia?", "Common mattress sizes are single 92 by 188 cm, double 138 by 188 cm, queen 153 by 203 cm and king 183 by 203 cm. Measure your mattress and its depth, as brands differ."),
    ],
    "related": ["6-reasons-bamboo-sheets-feel-so-soft", "7-ways-to-sleep-cooler-on-hot-nights", "6-ways-to-make-a-cozy-winter-bed"],
}
EXTRA["7-neutral-bedding-ideas-for-a-calm-bedroom"] = {
    "sections": [
        ("How do you make neutral bedding look layered?", [
            "Change the texture more than the colour. Put a smooth cotton cover next to a waffle throw, a linen cushion and something knitted. Three or four textures are plenty; after that the bed starts to look busy.",
            "The version that fails is one flat beige on everything, from wall to sheet. Nothing has an edge, so the bed disappears. Step one layer darker, such as a taupe throw on cream."]),
        ("What colours count as neutral for bedding?", [
            "White, ivory, cream, oat, stone, beige, taupe, greige and soft grey all work. Keep them mostly warm or mostly cool. Warm white suits beige and taupe, while bright white suits grey."]),
        ("How do you stop white bedding looking stark?", [
            "Add wood, a warm throw and softer lamp light. ENERGY STAR describes warm light as about 2700 to 3000 kelvin, and bulbs show this number on the packet. A lower number looks warmer."]),
    ],
    "table": (("Your room's light", "Neutrals to try", "Texture to add"), [
        ("Cool or shaded", "Ivory, oat, warm beige", "Chunky knit or waffle"),
        ("Bright and sunny", "Stone, greige, soft grey", "Washed linen"),
        ("Mostly lamps at night", "Cream, taupe", "Velvet cushion"),
    ]),
    "faq": [
        ("Is grey bedding dated?", "That depends on your room and taste. If grey feels cold, add cream and wood before replacing it."),
        ("Can you mix warm and cool neutrals?", "Yes, if one leads. Repeat the smaller shade at least twice so it looks chosen."),
        ("What wall colour suits neutral bedding?", "A shade lighter or darker than the bedding gives it an outline. Test a patch and look at it morning and night."),
        ("Is white bedding hard to keep clean?", "It shows marks, so it needs regular washing. Follow the care label."),
    ],
    "related": ["6-bedding-colours-that-make-a-bedroom-feel-calm", "7-bedroom-rules-for-a-calm-room", "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom"],
}
EXTRA["6-pillow-arrangements-for-a-styled-bed"] = {
    "sections": [
        ("How many pillows do you need to style a bed?", [
            "Fewer than the photos suggest. Sleeping pillows plus one long cushion is enough for a neat look. Add large square pillows behind for a fuller hotel style. The table gives a starting point for each size."]),
        ("What size pillows and cushions should you use?", [
            "The Australian size guides from KAS and Linen House list a European pillowcase at 65 x 65 cm, and Linen House lists a standard one at 48 x 73 cm. A long lumbar cushion of roughly 30 x 60 cm sits well in front. Other countries use different sizes, so measure what you own."]),
        ("What order do pillows go in?", [
            "Largest at the back against the headboard, then sleeping pillows, then one or two smaller cushions in front."]),
        ("How do you get the two minute version?", [
            "Stand the sleeping pillows up and place one long cushion in front. That's it. Cushions have to come off every night, so give them a basket or bench instead of the floor."]),
    ],
    "table": (("Bed", "At the back", "In the middle", "In front"), [
        ("Single", "1 European (optional)", "1 standard", "1 small cushion"),
        ("Double", "2 European (optional)", "2 standard", "1 long cushion"),
        ("Queen", "2 European", "2 standard", "1 long cushion"),
        ("King", "3 European", "2 king or standard", "1 long cushion"),
    ]),
    "faq": [
        ("Are too many pillows impractical?", "Yes, if moving them annoys you. Cut back until making the bed is easy."),
        ("Should pillow shams match the duvet?", "No. A related shade or a different texture looks relaxed."),
        ("How do you store extra cushions at night?", "A blanket basket, a bench at the foot of the bed or a chair all work."),
        ("How do you keep pillows looking plump?", "Fluff them each morning and use an insert slightly larger than the cover."),
    ],
    "related": ["6-ways-to-make-a-cozy-winter-bed", "7-ways-to-make-your-bed-look-like-a-hotel-bed", "5-bedroom-mistakes-that-ruin-your-sleep-space"],
}
EXTRA["7-guest-bedroom-ideas-that-feel-like-a-hotel"] = {
    "sections": [
        ("What do guests need in a spare bedroom?", [
            "Start with what they'd otherwise have to ask for: clean bedding, a towel, water, a way to charge a phone, a light they can reach from bed and somewhere to put a bag. Flowers and notes are lovely, but they come after these."]),
        ("How do you make a guest bed comfortable?", [
            "Wash the bedding, offer two pillows of different firmness if you have them and leave a spare blanket in sight. Sleep in the room once yourself. You'll notice the sagging pillow or the street light quickly."]),
        ("What should go on a guest bedside table?", [
            "A lamp, a glass or carafe of water, a charger and space left empty for their glasses and phone. Add the Wi-Fi details on a small card."]),
        ("How do you make a small guest room feel bigger?", [
            "Use hooks instead of a large wardrobe, one bedside table and a folding luggage rack. Clear one shelf or drawer. Where you can, keep about 60 cm to walk beside the bed."]),
    ],
    "table": (("Area", "Must have", "Nice to have"), [
        ("Bed", "Clean sheets, two pillows, spare blanket", "A second pillow type"),
        ("Light", "A lamp within reach", "A night light on the way to the bathroom"),
        ("Storage", "Hooks and a place for a bag", "Luggage rack, empty drawer"),
        ("Bathroom", "A bath towel and hand towel each", "Spare toothbrush and soap"),
        ("Extras", "Water and a charger", "Flowers, a short welcome note"),
    ]),
    "faq": [
        ("Should guests get new pillows?", "Not necessarily. Clean pillows that still spring back are fine. Replace flat or stained ones."),
        ("How many towels per guest?", "One bath towel and one hand towel is a sensible start for a short stay."),
        ("What if the guest room is also an office?", "Clear the desk, box up work papers and switch off blinking devices before they arrive."),
        ("How often should spare bedding be washed?", "After each guest, and again before a visit if it has been stored a while."),
    ],
    "related": ["7-ways-to-make-a-small-bathroom-feel-like-a-hotel", "6-bedding-colours-that-make-a-bedroom-feel-calm", "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom"],
}


# Three beauty guides, rewritten 19 December 2026. Source for drugstore finds: US FDA.
EXTRA["7-ways-to-make-your-lipstick-last-all-day"] = {
    "sections": [
        ("How do you make lipstick last through meals?", [
            "Build thin layers. Line and fill the lips, add one coat, blot on a tissue and add a second. Meals win in the end, especially oily food, so carry the lipstick and expect to touch up the centre."]),
        ("Should you use lip liner all over the lips?", [
            "It helps. A liner close to your lipstick shade gives the colour something to hold, and as the top coat fades you're left with tone instead of a ring around the edge."]),
        ("Matte or satin for long wear?", [
            "Matte and stain formulas usually stay put longer but can feel drying. Satin and cream feel kinder and need more touch-ups. On dry or flaky lips, comfort is worth more than an extra hour."]),
        ("How do you stop lipstick bleeding into lines?", [
            "Keep balm thin and wipe off the extra before lining. Trace just at your lip edge, fill inwards and press the lips on a tissue."]),
        ("What if your lips are dry?", [
            "Go gently. A soft damp cloth is enough to lift loose flakes, and hard scrubbing can leave lips sore. If they stay cracked or irritated, stop the long-wear formula and ask a pharmacist or doctor."]),
    ],
    "table": (("Formula", "Staying power", "Comfort", "Touching up"), [
        ("Stain", "Usually long", "Light, can dry", "Easy to layer"),
        ("Liquid matte", "Usually long", "Can feel tight", "Remove and redo if it cakes"),
        ("Bullet matte", "Medium to long", "Medium", "Easy"),
        ("Satin or cream", "Shorter", "Comfortable", "Very easy"),
        ("Gloss or tinted balm", "Short", "Most comfortable", "Reapply often"),
    ]),
    "faq": [
        ("Why does lipstick fade in the centre first?", "That's where food, drinks and lips touching wear it most. Dab colour back onto the middle and press."),
        ("Does powder over lipstick work?", "A light dust through a single ply of tissue can help set it. It also makes the finish drier."),
        ("How do you remove long wear lipstick gently?", "Hold an oil based remover or balm on the lips for a moment, then wipe softly without rubbing."),
    ],
    "related": ["7-ways-to-make-your-makeup-last-all-day", "7-ways-to-make-your-perfume-last-all-day", "6-red-lipstick-shades-for-every-skin-tone"],
}
EXTRA["7-foundation-shades-for-every-skin-tone"] = {
    "sections": [
        ("How do you find your foundation shade?", [
            "Store light lies. Put two or three close shades in stripes along your jaw, wait about ten minutes, then look by a window or outside. The one that seems to vanish into both face and neck is your best start."]),
        ("How do you know your skin undertone?", [
            "Undertone is the warm or cool cast under your skin colour. Vein colour, which jewellery flatters you and how you take the sun are only rough clues, and plenty of people get mixed answers. Trust the stripe test over any of them."]),
        ("Why does foundation look orange on you?", [
            "The shade may be too warm or too deep, or the formula may have darkened as it settled. Try a neutral version of the same depth and judge it after the wait."]),
        ("Where should you test foundation colour?", [
            "On the jaw, not the hand, which often differs from the face. If you use a shared tester, apply it with a clean new applicator."]),
    ],
    "table": (("Shade family", "Often fits", "Also try"), [
        ("Porcelain", "Very fair skin", "A cool and a neutral version"),
        ("Ivory", "Fair skin", "Neutral ivory"),
        ("Sand", "Light medium skin", "A warm and a neutral version"),
        ("Honey", "Medium skin", "Golden and neutral"),
        ("Amber", "Tan skin", "Warm or olive"),
        ("Chestnut", "Deep skin", "Red and neutral"),
        ("Espresso", "Very deep skin", "Cool and neutral"),
    ]),
    "faq": [
        ("Should foundation match your face or neck?", "Aim between the two, so there's no line at the jaw."),
        ("Can you mix two foundation shades?", "Yes, with the same base type. Mixing is handy between summer and winter."),
        ("What finish suits dry skin?", "A satin or dewy finish usually sits more smoothly than a flat matte."),
        ("Do shade names match across brands?", "No. Compare on your skin, not by name."),
    ],
    "related": ["6-red-lipstick-shades-for-every-skin-tone", "7-lipstick-shades-for-every-skin-tone", "5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each"],
}
EXTRA["7-drugstore-beauty-finds-that-look-luxe"] = {
    "sections": [
        ("Which drugstore products are worth trying first?", [
            "Mascara, micellar water, lip products and hand cream are sensible places to start, because a miss costs little and you'll know quickly whether you like the texture."]),
        ("How do you judge a budget product?", [
            "Check the shade in daylight, try the texture if there's a tester and look at how the cap and pump close. Reviews help most when they describe skin like yours. A heavy box or gold trim tells you nothing about what's inside."]),
        ("How do you read the ingredient list?", [
            "US rules require most cosmetics sold in shops to list ingredients, generally from the largest amount downwards. The first few names make up much of the product. Fragrance is often listed as a single word, so check for it if your skin reacts."]),
        ("Where do budget products usually fall short?", [
            "Often in shade range and packaging. Some have fewer deep or cool shades, and some leak or are awkward to use. Test before you buy a second one."]),
    ],
    "table": (("Product", "Check on the label", "Look for in use"), [
        ("Lipstick", "Finish name", "Even colour, no dragging"),
        ("Highlighter", "Shade and finish", "Sheen without chunky glitter"),
        ("Mascara", "Tubing or waterproof", "No clumps, easy removal"),
        ("Serum", "Where the main ingredient sits", "No stinging or stickiness"),
        ("Blush", "Shade in daylight", "Blends without patches"),
        ("Micellar water", "Fragrance", "Removes makeup without rubbing"),
        ("Hand cream", "Fragrance", "Absorbs without a greasy film"),
    ]),
    "faq": [
        ("Are expensive beauty products better?", "Not automatically. Price also pays for packaging and branding, so judge the texture, shade and how your skin responds."),
        ("When should you replace mascara?", "The US FDA says manufacturers usually recommend two to four months after purchase. Throw it out sooner if it dries, and never add water."),
        ("Is micellar water enough to remove makeup?", "For light makeup often yes. Follow with a cleanser if residue remains."),
    ],
    "related": ["6-steps-for-a-10-minute-morning-beauty-routine", "7-ways-to-make-your-eyes-look-bigger", "5-skincare-mistakes-that-age-your-skin-faster-and-the-fix-for-each"],
}
