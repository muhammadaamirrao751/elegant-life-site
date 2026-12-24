"""Named sources and quick-reference tables for guides (22 December 2026).

Each source page was opened and read on the date in CHECKED; the note says only what that page says.
Tables are our own planning guides: starting points, not rules or measurements from a study."""
import html

CHECKED = "December 2026"
_A = "https://www.aad.org/public/everyday-care/"
_F = "https://www.fda.gov/cosmetics/"
AAD, FDA, HD = "American Academy of Dermatology", "US Food and Drug Administration", "Healthdirect Australia"
SUN = ("Cancer Council Australia", "All about sunscreen and sun safety", "https://www.cancer.org.au/cancer-information/causes-and-prevention/sun-safety/sunscreen",
       "When the UV level is 3 or above, use a broad-spectrum, water-resistant sunscreen rated SPF50 or SPF50+.")
DRY = (AAD, "Dermatologists' tips for relieving dry skin", _A + "skin-care-basics/dry/dermatologists-tips-relieve-dry-skin",
       "Wash with a gentle cleanser, without building a thick lather, and protect skin from the sun.")
HAIR = (AAD, "Tips for healthy hair", _A + "hair-scalp-care/hair/healthy-hair-tips",
        "Apply shampoo to the scalp rather than the whole length, and limit heat styling. When you use heat, choose a low or medium setting and a heat protectant.")
EYE = (FDA, "Eye cosmetic safety", _F + "cosmetic-products/eye-cosmetic-safety",
       "Do not use eye cosmetics while you have an eye infection or inflamed skin around the eye. Manufacturers usually recommend discarding mascara two to four months after purchase.")
DYE = (FDA, "Hair dyes", _F + "cosmetic-products/hair-dyes",
       "Keep hair dye away from your eyes, do not dye eyebrows or eyelashes, and do not leave it on longer than the directions say.")
SCENT = (FDA, "Fragrances in cosmetics", _F + "cosmetic-ingredients/fragrances-cosmetics",
         "Some fragrance ingredients can cause allergic reactions in some people. If you are sensitive, check the ingredient list or choose fragrance free.")
NAIL = (FDA, "Nail care products", _F + "cosmetic-products/nail-care-products", "Follow the directions on nail products and pay attention to their warning statements.")
GEL = (AAD, "Gel manicures: tips for healthy nails", _A + "nail-care-secrets/basics/pedicures/gel-manicures",
       "If you have repeated nail problems, or react to acetone, which is needed to remove gel, consider traditional polish instead.")
LED = (AAD, "Tips for reducing nail damage from artificial nails", _A + "nail-care-secrets/basics/pedicures/reduce-artificial-nail-damage",
       "For gel nails, an LED curing light gives off less ultraviolet light than a UV lamp and cures faster.")
FOOT = (HD, "Foot care", "https://www.healthdirect.gov.au/foot-care", "Wear well-fitted shoes, cut toenails straight across, and wash, dry and moisturise your feet daily.")
SLEEP = (HD, "Sleep", "https://www.healthdirect.gov.au/sleep", "Good sleep habits can help you get more sleep and sleep better. See a doctor about ongoing sleep problems.")
MOULD = ("US Environmental Protection Agency", "A brief guide to mold, moisture and your home", "https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home",
         "If mould is a problem, clean it up promptly and fix the water problem that feeds it.")
TRIP = ("US Centers for Disease Control and Prevention", "Survival guide to safe and healthy travel", "https://wwwnc.cdc.gov/travel/page/survival-guide",
        "Before you travel, check your destination for health risks and safety concerns, and know your own health status.")
SCREEN = ("Australian Department of Home Affairs", "TravelSECURE", "https://www.homeaffairs.gov.au/travelsecure",
          "Learn how airport security screening works before you fly, so you pass through more quickly.")

NSW = "NSW Government"
USING = (FDA, "Using cosmetics safely", _F + "resources-consumers-cosmetics/using-cosmetics-safely",
         "Read the whole label, wash your hands before you use a product, and do not share makeup.")
ROLLER = ("Cleveland Clinic", "Face rolling: how to do it and its many benefits", "https://health.clevelandclinic.org/face-roller-benefits/",
          "Results from face rolling are temporary and usually fade within a few hours. Clean the roller after each use, and do not press hard on mature or fragile skin.")
ALOE = ("US National Center for Complementary and Integrative Health", "Aloe vera: usefulness and safety", "https://www.nccih.nih.gov/health/aloe-vera",
        "Aloe gel on the skin is generally well tolerated, but burning, itching, rash and eczema have been reported now and then.")
PIERCE = (AAD, "Caring for new piercings", _A + "skin-care-basics/tattoos/caring-for-pierced-ears",
          "Leave the first earring in for six weeks or more, wash a new piercing at least once a day with a mild, fragrance-free cleanser, and avoid hydrogen peroxide.")
WHITES = ("American Cleaning Institute", "Laundry basics", "https://www.cleaninginstitute.org/cleaning-tips/clothes/laundry-basics",
          "Wash all whites separately and follow the fabric care label. Whites slowly turn grey or yellow when loads are mixed.")
LIGHT = ("ENERGY STAR", "Color and mood", "https://www.energystar.gov/node/5794",
         "Lower Kelvin numbers look warmer: about 2200 to 3000 K is warm, 3500 to 4100 K is whiter, and 5000 to 6500 K looks bluer.")
CANDLE = ("US Fire Administration", "Candle fire safety", "https://www.usfa.fema.gov/prevention/home-fires/prevent-fires/candle/",
          "Keep candles in stable holders, at least 12 inches (about 30 cm) from anything that burns, and blow them out when you leave the room or go to bed.")
TOPPLE = (NSW, "Toppling furniture and televisions", "https://www.nsw.gov.au/legal-and-justice/consumer-rights-and-protection/safety/other-consumer-products/toppling-furniture-and-televisions",
          "Secure tall furniture and TVs to the wall, and choose low furniture or pieces with a stable, deep base. If you rent, ask permission before fixing an anchor.")
BALCONY = ("Sydney Children's Hospitals Network", "Balconies, windows and railing safety", "https://www.schn.health.nsw.gov.au/kids-health-hub/safety-and-injury-prevention/home/balconies-windows-and-railing",
           "Keep chairs, tables and anything else a child could climb away from the railing, and always watch young children on a balcony.")
ROAM = ("Australian Communications and Media Authority", "Using your mobile or smart device overseas", "https://www.acma.gov.au/use-your-mobile-or-smart-device-overseas",
        "Plan ahead, ask your phone company about travel packs, and download maps before you leave so you can use them offline.")
CARE = (NSW, "Clothing and textiles", "https://www.nsw.gov.au/legal-and-justice/consumer-rights-and-protection/shopping/clothing-and-textiles",
        "Clothing and most textiles sold in Australia must have a care label covering washing, drying, ironing and dry cleaning. Check it before you clean the item.")
SHOWER = (NSW, "BASIX: showerheads", "https://www.planningportal.nsw.gov.au/basix-water/fixtures/showerheads",
          "In new developments a showerhead may use no more than 9 litres a minute. A 3 star WELS rating means 7.5 to 9 litres a minute.")

_WHO = {
    SUN: "7-packing-tips-for-a-beach-holiday 7-affordable-swaps-for-glowing-skin 7-ways-to-get-glowing-skin-without-makeup sweat-proof-makeup-products-summer-routine self-care-rituals-cooling-daily-reset 6-steps-for-a-10-minute-morning-beauty-routine",
    DRY: "6-travel-skincare-tips-for-long-flights 7-skincare-mistakes-that-dry-out-your-skin",
    HAIR: "7-hair-rules-for-healthy-hair 7-hair-products-for-every-hair-type 7-ways-to-make-your-hair-grow-faster 7-ways-to-style-curly-hair 7-ways-to-style-a-sleek-ponytail low-ponytail-hairstyles-how-to messy-bun-hairstyles-for-long-hair french-twist-hairstyle-tutorial how-to-use-hair-texture-spray-for-men keratin-hair-mask-at-home",
    EYE: "6-easy-makeup-steps-for-beginners cheap-vs-expensive-mascara-which-one-wins 7-ways-to-make-your-eyes-look-bigger shimmer-eyeshadow-looks-for-golden-summer-evenings",
    DYE: "6-hair-color-ideas-for-brunettes 7-steps-to-shape-a-perfect-brow tinted-brow-styling-gel-how-to-use",
    NAIL: "7-nail-shapes-for-every-hand 6-christmas-nail-ideas-for-the-holidays",
    GEL: "gel-vs-regular-nail-polish-which-one-wins",
    LED: "gel-vs-acrylic-nails-which-one-wins",
    FOOT: "comfortable-walking-shoes-for-dresses heels-vs-flats-for-a-wedding-which-one-wins 7-shoe-pairs-every-woman-needs",
    SLEEP: "7-ways-to-layer-your-bedding-for-a-cozy-bedroom 7-linen-bedding-ideas-for-a-luxury-hotel-bedroom 6-ways-to-make-a-cozy-winter-bed 6-bedding-colours-that-make-a-bedroom-feel-calm 5-bedroom-mistakes-that-ruin-your-sleep-space 7-ways-to-style-a-bedroom-for-better-sleep 7-bedroom-rules-for-a-calm-room",
    MOULD: "6-ways-to-add-warmth-to-a-white-bathroom 7-ways-to-make-a-small-bathroom-feel-like-a-hotel 7-ways-to-make-your-bathroom-look-expensive 7-calm-touches-for-a-spa-bathroom-at-home 7-bathroom-storage-ideas-that-hide-clutter 7-ways-to-update-a-rental-bathroom-without-renovating 7-smart-ways-to-add-a-basement-bathroom-anywhere",
    USING: "7-ways-to-make-your-makeup-last-all-day 7-ways-to-make-your-lipstick-last-all-day 7-foundation-shades-for-every-skin-tone 7-lipstick-shades-for-every-skin-tone 6-red-lipstick-shades-for-every-skin-tone cream-blush-vs-powder-blush-which-one-wins 7-spots-to-perfect-a-flawless-base glossy-lip-looks-for-fresh-summer-shine",
    ROLLER: "7-ways-to-use-a-jade-roller",
    ALOE: "aloe-vera-gel-skincare-routine",
    PIERCE: "earring-stack-ideas-whole-ear",
    WHITES: "7-ways-to-keep-white-bedding-bright 7-ways-to-style-a-white-shirt white-shirt-vs-black-shirt-which-one-wins",
    LIGHT: "7-ways-to-light-a-living-room-like-a-designer 7-bathroom-lighting-tips-for-a-flattering-glow 6-features-of-a-perfect-reading-lamp 7-lighted-mirror-cabinet-ideas-for-a-luxe-bathroom 7-details-of-a-cozy-reading-nook rattan-pendant-light-for-dining-room",
    CANDLE: "7-ways-to-style-a-dining-table-daily 7-details-of-a-perfect-dining-table 7-steps-for-a-calm-living-room-day 7-steps-to-refresh-your-home-for-the-weekend 7-kitchen-rules-for-a-calm-kitchen",
    TOPPLE: "7-ways-to-style-a-bookshelf-that-looks-curated 7-entryway-decor-ideas-for-a-great-first-impression 7-living-room-mistakes-that-make-it-look-smaller 7-ways-to-style-a-small-bedroom 8-small-living-room-ideas-that-feel-bigger",
    BALCONY: "7-ways-to-style-a-small-balcony",
    ROAM: "6-ways-to-stay-connected-when-you-travel-abroad",
    CARE: "7-ways-to-style-a-linen-dress 7-ways-to-wear-a-silk-scarf 7-ways-to-style-a-camel-coat 7-coat-styles-for-every-winter 7-denim-rules-for-great-jeans 6-details-of-a-perfect-trench-coat 6-throw-blanket-textures-that-matter 7-things-to-check-before-buying-a-sofa 7-ways-to-style-a-cream-sofa 7-steps-to-style-a-duvet-cover-like-a-luxury-hotel 7-neutral-bedding-ideas-for-a-calm-bedroom",
    SHOWER: "6-curbless-walk-in-shower-looks-with-frameless-glass 6-small-bathroom-ideas-that-save-space-and-look-luxe",
    SCREEN: "7-carry-on-essentials-for-stress-free-flights 7-airport-outfits-that-look-effortless",
    TRIP: "7-hotel-room-hacks-for-a-better-stay 7-tips-for-your-first-solo-trip-abroad 7-things-to-do-before-an-international-trip 7-packing-tips-for-a-week-in-europe 7-ways-to-pack-for-a-chic-city-break 6-ways-to-pack-light-for-a-winter-trip",
    SCENT: "6-affordable-scents-that-smell-expensive 7-ways-to-make-your-perfume-last-all-day",
}
SOURCES = {slug: src for src, slugs in _WHO.items() for slug in slugs.split()}

# slug: (caption, column heads, rows); cells are separated by |
TABLES = {
    "6-red-lipstick-shades-for-every-skin-tone": ("Which red to try first", "Red|Suits", ["True red|most skin tones", "Blue red|fair skin", "Orange red|medium skin", "Deep red|deep skin", "Berry red|cool undertones", "Brick red|warm undertones"]),
    "7-foundation-shades-for-every-skin-tone": ("Shade names and depth", "Shade|Skin", ["Porcelain|very fair", "Ivory|fair", "Sand|light medium", "Honey|medium", "Amber|tan", "Chestnut|deep", "Espresso|very deep"]),
    "6-throw-blanket-textures-that-matter": ("Throw textures at a glance", "Texture|Choose it for", ["Chunky knit|winter warmth", "Faux fur|softness", "Cotton waffle|summer", "Wool|breathable warmth", "Velvet|rich colour", "Linen|a light drape"]),
    "7-ways-to-use-a-jade-roller": ("Which way to roll", "Area|Direction", ["Cheeks|upwards, 3 to 5 slow passes", "Whole face|outwards from the centre", "Around the eyes|small end, light pressure", "Neck|downwards"]),
    "7-shoe-pairs-every-woman-needs": ("Which shoe for which day", "Shoe|Best for", ["White trainers|every day", "Black heels|evenings", "Nude flats|work", "Ankle boots|autumn", "Sandals|summer", "Loafers|smart days", "Statement heels|special nights"]),
    "6-winter-bag-colours-that-go-with-everything": ("Winter bag colours and what to wear with them", "Bag|Goes with", ["Black|every outfit", "Camel|warm neutrals", "Burgundy|dark outfits", "Forest green|neutrals", "Chocolate brown|black and cream", "Navy|grey and cream"]),
    "6-kitchen-ideas-that-refresh-your-space": ("Kitchen updates by result", "Update|What it gives you", ["Painted cabinets|the biggest change", "New handles|a quick win", "Under-cabinet lights|warmth", "Fresh fruit bowl|colour", "Matching jars|a tidy finish"]),
    "7-steps-for-a-calm-living-room-day": ("The day by the clock", "Time|Job", ["7 am|open the curtains", "8 am|fluff the cushions", "9 am|clear the coffee table", "5 pm|light a candle", "7 pm|dim the lights", "9 pm|fold the throw", "10 pm|tidy for tomorrow"]),
    "6-serum-ingredients-that-matter": ("Serum ingredients at a glance", "Ingredient|Used for", ["Vitamin C|brightness", "Hyaluronic acid|hydration", "Niacinamide|calm-looking skin", "Retinol|smoother texture", "Peptides|firmness", "Squalane|softness"]),
    "keratin-hair-mask-at-home": ("Keratin mask timing at a glance", "Step|What to do", ["Before|shampoo and squeeze out water", "Apply|mid-lengths and ends, comb through", "Wait|the minutes printed on the jar", "After|rinse well", "Next time|weekly, or every second week for fine hair"]),
    "7-ways-to-use-a-vitamin-c-serum": ("Where vitamin C serum goes in a morning routine", "Step|Apply", ["1|cleanser", "2|vitamin C serum", "3|moisturiser", "4|sunscreen"]),
    "6-ways-to-style-a-crossbody-bag": ("Crossbody strap length by look", "Strap|Bag sits|Suits", ["Long|at the hip|casual days", "Medium|at the waist|coats and dresses", "Short|under the arm|evenings"]),
    "7-ways-to-make-your-eyes-look-bigger": ("Small changes and their effect", "Do this|Effect", ["Light shade at the inner corner|brighter", "Curl the lashes|more open", "Nude pencil on the waterline|wider white of the eye", "Liner thicker at the outer edge|longer shape"]),
    "7-hair-products-for-every-hair-type": ("Product by hair type", "Hair|Often suits", ["Fine|light mousse, volumising spray", "Thick|cream, hair oil", "Curly|leave-in conditioner, curl cream", "Coloured|colour-safe shampoo, mask"]),
    "7-steps-to-style-a-duvet-cover-like-a-luxury-hotel": ("Duvet and insert sizing", "Aim|Choose", ["Flat, neat look|insert the same size as the cover", "Plump hotel look|insert one size up", "Easy washing|cover with ties or a zip"]),
    "7-ways-to-make-a-small-living-room-look-bigger": ("Small living room sizes to aim for", "Item|Starting point", ["Walkway|about 75 to 90 cm", "Sofa to coffee table|about 40 cm", "Curtain rod|10 to 20 cm above the window", "Rug|front sofa legs sit on it"]),
    "8-small-living-room-ideas-that-feel-bigger": ("Choose the fix for your problem", "Problem|Try first", ["Room feels dark|a mirror facing the window", "Floor looks crowded|furniture on legs", "Ceiling feels low|curtains hung high", "Too much to look at|one large artwork, fewer small ones"]),
    "living-room-wall-art-ideas-large-abstract-art": ("Art size above a sofa", "Sofa width|Art width, about two thirds", ["150 cm|100 cm", "180 cm|120 cm", "210 cm|140 cm", "240 cm|160 cm"]),
    "rattan-pendant-light-for-dining-room": ("Pendant size for your table", "Table width|Shade width to try", ["80 cm|40 to 55 cm", "90 cm|45 to 60 cm", "100 cm|50 to 65 cm", "Height above table|75 to 90 cm"]),
    "7-ways-to-light-a-living-room-like-a-designer": ("The three layers of light", "Layer|What it does|Examples", ["Ambient|lights the whole room|ceiling light, large shade", "Task|helps you read or work|floor lamp beside a chair", "Accent|draws the eye|lamp on a shelf, picture light"]),
    "6-features-of-a-perfect-reading-lamp": ("What to check on a reading lamp", "Feature|Look for", ["Shade bottom|about eye level when you sit", "Colour of light|warm white, about 2700 to 3000 K", "Switch|reachable from the chair", "Position|beside and slightly behind you"]),
    "7-things-to-check-before-buying-a-sofa": ("Measure before you buy", "Measure|Why", ["Doorways and stairs|the sofa has to get in", "Seat depth|deep for lounging, shallower for upright sitting", "Seat height|feet should rest on the floor", "Room footprint|mark it with tape on the floor"]),
    "7-ways-to-style-a-cream-sofa": ("Cushion colours with cream", "Mood|Colours", ["Calm|oat, sand, soft white", "Warm|rust, terracotta, caramel", "Fresh|sage, olive", "Sharp|black, deep brown"]),
    "7-details-of-a-perfect-dining-table": ("Dining space guide", "Item|Starting point", ["Width per person|about 60 cm", "Chair pull-back space|about 90 cm", "Chair seat to tabletop|25 to 30 cm", "Centrepiece|low enough to talk over"]),
    "7-ways-to-make-your-kitchen-look-expensive": ("Low cost to higher cost changes", "Change|Effort", ["Clear the benchtop|free", "Swap handles|small cost, a screwdriver", "Add warm under-cabinet light|small cost", "Replace the tap|plumber needed"]),
    "open-shelves-vs-closed-cabinets-which-one-wins": ("Open shelves or closed cabinets", "Question|Open shelves|Closed cabinets", ["Shows clutter|yes|no", "Needs dusting|more often|less often", "Reach for daily items|quick|one extra step", "Makes a small room feel|more open|tidier"]),
    "7-ways-to-make-your-bathroom-look-expensive": ("Quick bathroom upgrades", "Change|Renter friendly", ["Matching towels|yes", "Decant soaps into one bottle style|yes", "Larger mirror|yes, if free standing or hung with care", "New tapware|ask the owner first"]),
    "6-freestanding-tub-ideas-for-a-spa-feel": ("Check before buying a freestanding tub", "Check|Why", ["Floor strength|a full tub is very heavy", "Space around it|room to step in and clean", "Plumbing position|moving drains adds cost", "Hot water capacity|tubs use a lot of water"]),
    "6-double-vanity-ideas-for-a-shared-bathroom": ("Double vanity planning", "Item|Starting point", ["Overall width|150 cm or more", "Basin centre to centre|75 cm or more", "Storage|one drawer set each", "Mirror|one wide or two matched"]),
    "7-ways-a-floating-vanity-makes-a-small-bathroom-feel-bigger": ("Floating vanity checks", "Item|Starting point", ["Benchtop height|about 85 to 90 cm", "Gap under cabinet|20 to 30 cm", "Wall|needs solid fixing points", "Waterproofing|use a licensed trade"]),
    "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom": ("Linen, cotton percale and sateen", "Fabric|Feel|Good for", ["Linen|textured, airy|warm nights", "Cotton percale|crisp, cool|hot sleepers", "Cotton sateen|smooth, warmer|cooler nights"]),
    "7-ways-to-layer-your-bedding-for-a-cozy-bedroom": ("Bed layers from bottom to top", "Layer|Job", ["Fitted sheet|covers the mattress", "Flat sheet|easy to wash", "Blanket or coverlet|light warmth", "Quilt|main warmth", "Throw|colour and texture"]),
    "7-ways-to-keep-white-bedding-bright": ("White bedding care", "Do|Avoid", ["Wash whites together|mixing with colours", "Follow the care label|water hotter than it allows", "Dry fully before storing|putting it away damp", "Treat marks early|leaving stains to set"]),
    "6-bedding-colours-that-make-a-bedroom-feel-calm": ("Calm bedding colours", "Colour|Pairs with", ["Warm white|oak, rattan", "Oat|brown, black accents", "Sage|cream, timber", "Dusty blue|white, grey", "Clay|cream, brass"]),
    "7-steps-to-build-a-capsule-wardrobe-in-a-week": ("A seven day plan", "Day|Job", ["1|empty and sort", "2|try on", "3|choose three colours", "4|pick the base pieces", "5|add layers and shoes", "6|make ten outfits", "7|list the real gaps"]),
    "7-denim-rules-for-great-jeans": ("Jean cut and shoe pairing", "Cut|Shoes that work", ["Straight|loafers, sneakers", "Wide leg|pointed flats, heels", "Slim|ankle boots", "Cropped|sandals, ballet flats"]),
    "7-ways-to-style-wide-leg-trousers": ("Balance the shape", "Top|Result", ["Tucked fitted tee|clean and long", "Cropped knit|shows the waist", "Fitted blazer|office ready", "Loose shirt, half tucked|relaxed"]),
    "7-coat-styles-for-every-winter": ("Which coat for which job", "Coat|Best for", ["Trench|mild, showery days", "Wool wrap|office and dinners", "Puffer|very cold days", "Leather jacket|cool evenings"]),
    "7-bags-every-elegant-wardrobe-needs": ("Bag sizes and uses", "Bag|Holds|Use", ["Tote|laptop and lunch|work", "Crossbody|phone, cards, keys|errands", "Clutch|phone and lipstick|evenings", "Bucket or shoulder|daily items|weekends"]),
    "gold-vs-silver-jewellery-which-one-wins": ("Choosing a metal", "You wear mostly|Try", ["Cream, camel, olive|gold", "Black, navy, grey|silver", "Both|mixed metal pieces", "Sensitive skin|check the metal is nickel free"]),
    "7-outfit-mistakes-that-make-you-look-shorter": ("Swap for a longer line", "Instead of|Try", ["Ankle strap on bare leg|low-cut shoe near skin tone", "Long top over long bottom|tuck the top", "Trousers bunching at the hem|hem them", "Contrasting waist belt|belt in the same colour"]),
    "7-nail-shapes-for-every-hand": ("Nail shape guide", "Shape|Look|Upkeep", ["Round|soft, short|easy", "Square|bold|corners can catch", "Squoval|balanced|easy", "Oval|lengthens fingers|medium", "Almond|elegant|needs length"]),
    "gel-vs-regular-nail-polish-which-one-wins": ("Gel or regular polish", "Point|Gel|Regular", ["Drying|cured under a lamp|air dries", "Wear|often about two weeks|often a few days", "Removal|acetone soak|ordinary remover"]),
    "7-lipstick-shades-for-every-skin-tone": ("Shade finder", "Skin|Everyday|Evening", ["Fair|nude pink|classic red", "Warm|coral|terracotta", "Olive|terracotta|berry", "Deep|berry|plum or oxblood"]),
    "6-affordable-scents-that-smell-expensive": ("Scent families", "Family|Smells like|Often worn", ["Citrus|lemon, bergamot|day, summer", "Floral|rose, jasmine|any time", "Woody|cedar, sandalwood|office, evening", "Warm|vanilla, amber|night, winter"]),
    "7-ways-to-make-your-perfume-last-all-day": ("Where to apply perfume", "Spot|Why", ["Wrists|easy, do not rub", "Sides of neck|warm skin", "Inner elbows|protected from washing", "Clothes, from a distance|holds scent, test for marks"]),
    "7-hair-washing-mistakes-that-damage-your-hair": ("Washing habits", "Instead of|Try", ["Shampoo through all lengths|shampoo the scalp", "Very hot water|warm water", "Rubbing with a towel|wrap and press", "Brushing from the roots when wet|detangle from the ends"]),
    "7-packing-tips-for-a-beach-holiday": ("Five day beach packing list", "Item|How many", ["Swimsuits|2", "Cover-up|1", "Light outfits|4", "Sandals|2 pairs", "Hat, sunglasses, sunscreen|1 of each"]),
    "6-ways-to-pack-light-for-a-winter-trip": ("Winter layers", "Layer|Take", ["Base tops|3", "Warm mid layers|2", "Outer coat|1", "Trousers|2", "Shoes|2 pairs, wear the heavier"]),
    "7-carry-on-essentials-for-stress-free-flights": ("Carry-on checklist", "Keep with you|Why", ["Passport and bookings|needed at every step", "Medicines|bags can be delayed", "Phone charger|long waits", "One change of top|spills and delays", "Liquids in small containers|check your airline's limits"]),
}


def table_html(slug):
    if slug not in TABLES:
        return ""
    caption, head, rows = TABLES[slug]
    e = html.escape
    return (f'<div style="overflow-x:auto"><table class="ex" style="border-collapse:collapse;width:100%" cellpadding="8" border="1"><caption><b>{e(caption)}</b></caption><tr>'
            + "".join(f'<th scope="col">{e(x)}</th>' for x in head.split("|")) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{e(x)}</td>" for x in r.split("|")) + "</tr>" for r in rows)
            + "</table></div><p class=\"muted\">A planning guide from Elegant Life: starting points, not rules.</p>")


def source_html_for(slug):
    """The same note that article guides show, for the single pages."""
    if slug not in SOURCES:
        return ""
    org, title, url, note = SOURCES[slug]
    return (f'<p class="rule"><b>What the experts say:</b> {html.escape(note)}<br><span class="muted">Source: '
            f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(org)}: {html.escape(title)}</a> (read {CHECKED})</span></p>')
