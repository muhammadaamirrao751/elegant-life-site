"""Longer help for selected guides: how-to detail, a small table where it helps, and common questions.

Text only states general, checkable advice. No invented testing or personal experience.
In the text, [words](guide-slug) becomes a link to that guide.
"""
import html, re

LINK = re.compile(r"\[([^\]]+)\]\(([a-z0-9-]+)\)")

EXTRA = {
    "7-ways-to-make-your-makeup-last-all-day": {
        "sections": [
            ("How do you make makeup stay on all day?", [
                "Build it in thin layers and give each layer a moment to settle. Cleanse, moisturise and wait a few minutes. In the daytime, apply sunscreen and let it set before primer.",
                "Use a small amount of foundation, press it in with a damp sponge or brush, and add more only where you need it. Press a light dusting of powder into the areas that crease or shine, often the sides of the nose, the forehead and under the eyes."]),
            ("What should you do during the day?", [
                "Blot shine with a tissue or blotting paper, pressing instead of rubbing. Try not to touch your face. Carry only what you will use, such as your lip colour and a small concealer."]),
            ("How do you make makeup last without setting spray?", [
                "Setting spray is optional. Give skincare and sunscreen time to settle, use a thin layer of primer, then press foundation in with a damp sponge instead of sweeping it on.",
                "Set only the places that usually move, such as the sides of the nose, the chin and under the eyes. Press loose powder in lightly, wait a minute, then brush away the extra. Cream blush lasts longer with a little powder blush of a similar shade over it."]),
            ("How do you help lips and eyes last longer?", [
                "For lips, fill them in with lip liner, apply a thin coat of lipstick, blot with a tissue and add a second thin coat.",
                "For eyes, keep eyelids free of rich cream, use an eyeshadow primer or a touch of concealer, and set it before shadow. Choose waterproof mascara and liner for humid days or watery eyes."]),
            ("How do you touch up without it looking heavy?", [
                "Blot first, so you are not adding powder on top of oil. If a patch has worn away, dab on a very small amount of concealer with a fingertip and press the edges until they blend. Add powder only where shine comes back."]),
        ],
        "table": (("Skin or situation", "What may help", "What to ease up on"), [
            ("Oily", "Blotting, powder on the centre of the face", "Heavy creams under makeup"),
            ("Dry", "Moisturiser first, powder only where needed", "A lot of powder"),
            ("Hot or humid day", "Thin layers, long-wear or waterproof formulas", "Thick full coverage"),
            ("Around the eyes", "Eyeshadow primer, very little concealer", "Heavy layers that crease"),
        ]),
        "faq": [
            ("How can I make makeup last without setting spray or powder?", "Start with moisturiser that has fully settled, use a primer, and apply very thin layers of long-wear products. Press each layer in with a clean sponge, then blot gently with a tissue."),
            ("Does primer make makeup last longer?", "It can help foundation sit more smoothly and move less, but results differ with skin type and products. Test it on one side of your face for a day and compare."),
            ("Why does my makeup slide off?", "Common reasons are skincare that has not settled, layers that are too thick, oil, heat and touching your face. Change one thing at a time to find yours."),
            ("Should powder go on before or after foundation?", "Most routines put powder after liquid or cream foundation, to set it. Powder foundation is applied on its own or over primer."),
        ],
        "related": ["vitamin-c-vs-retinol-which-one-wins", "7-summer-skincare-tips-for-healthy-glowing-skin", "6-easy-makeup-steps-for-beginners"],
    },
    "7-summer-skincare-tips-for-healthy-glowing-skin": {
        "sections": [
            ("What is a simple summer skincare routine?", [
                "In the morning, rinse or cleanse gently, apply a light moisturiser if you need one, then sunscreen. At night, cleanse off sunscreen and sweat and moisturise.",
                "Use a broad-spectrum, water-resistant sunscreen of SPF 30 or higher. Apply it generously, and reapply every two hours outdoors and after swimming or sweating. Shade, a hat and sunglasses add protection."]),
            ("What if you get sunburnt?", [
                "Get out of the sun, cool the skin with cool water, drink fluids and use a gentle moisturiser. Do not pop blisters. See a doctor for severe blistering, fever, dizziness or sunburn in a baby."]),
        ],
        "faq": [
            ("Do I need sunscreen on cloudy days?", "Yes, UV can still reach your skin through cloud. In Australia, check the daily UV level and protect your skin when it is 3 or higher."),
            ("Should I stop using moisturiser in summer?", "Not necessarily. If your usual cream feels heavy, try a lighter lotion or gel."),
            ("Can makeup with SPF replace sunscreen?", "It is usually applied too thinly to rely on. Wear sunscreen underneath."),
        ],
        "related": ["7-ways-to-make-your-makeup-last-all-day", "7-skincare-rules-for-healthy-skin", "vitamin-c-vs-retinol-which-one-wins"],
    },
    "vitamin-c-vs-retinol-which-one-wins": {
        "sections": [
            ("Which one should you choose?", [
                "It depends on what you want. Vitamin C is usually chosen for brighter, more even looking skin. Retinol is usually chosen for fine lines and texture. Neither works overnight.",
                "Add one new product at a time and test a small area first. Stop if your skin burns, swells or stays irritated, and ask a pharmacist or dermatologist."]),
            ("How do you use both?", [
                "A common routine is vitamin C in the morning under sunscreen and retinol at night. Start retinol at a low strength every other night, then moisturise.",
                "Do not use retinoids if you are pregnant, and ask a doctor if you are breastfeeding or planning a pregnancy."]),
        ],
        "faq": [
            ("Can beginners use retinol?", "Many can, by starting low and slow. If your skin is very sensitive or you have a skin condition, ask a professional first."),
            ("Do I need sunscreen with these?", "Yes. Use sunscreen every day, especially with retinol, which can make skin more sensitive to the sun."),
        ],
        "related": ["7-skincare-rules-for-healthy-skin", "7-summer-skincare-tips-for-healthy-glowing-skin", "6-serum-ingredients-that-matter"],
    },
    "6-sheet-fabrics-to-know-for-better-sleep": {
        "sections": [
            ("How do you choose a sheet fabric?", [
                "Start with one question: do you usually wake up too warm or too cold? Warm sleepers tend to prefer open, light weaves such as percale and linen. Cold sleepers often like brushed fabrics such as flannel.",
                "Then think about the finish you like to touch. Percale feels crisp. Sateen feels smooth. Linen feels textured and relaxed, and it creases by nature."]),
            ("What should you check on the label?", [
                "Read the fibre content first, because words like sateen and percale describe a weave, not a fibre. A sateen can be cotton or a blend. Fabric sold as bamboo is usually viscose or lyocell made from bamboo pulp.",
                "A higher thread count does not always mean a better sheet. Fibre quality and weave matter too. Also check the washing temperature, whether it can be tumble dried and the fitted sheet depth."]),
        ],
        "table": (("Fabric", "Feel", "Often chosen for", "Keep in mind"), [
            ("Cotton percale", "Crisp, matte", "Warm sleepers", "Can crease"),
            ("Cotton sateen", "Smooth, soft sheen", "A dressed-up bed", "Usually feels warmer than percale"),
            ("Linen", "Textured, airy", "Warm weather", "Creases easily"),
            ("Bamboo viscose or lyocell", "Silky, drapey", "A soft feel", "Often needs a gentle wash"),
            ("Flannel", "Brushed, warm", "Cold nights", "Can feel hot in summer"),
        ]),
        "faq": [
            ("Which sheet fabric is coolest?", "Linen and cotton percale are common choices for warm nights because their weaves let air move. Your room temperature, duvet and sleepwear matter as much as the sheet."),
            ("Is a higher thread count better?", "Not always. Thread count is only one detail. A well made sheet with a lower count can feel better than a poorly made one with a high count."),
            ("What size sheets do I need in Australia?", "Common mattress sizes are single 92 by 188 cm, double 138 by 188 cm, queen 153 by 203 cm and king 183 by 203 cm. Measure your mattress and its depth, as brands differ."),
        ],
        "related": ["6-reasons-bamboo-sheets-feel-so-soft", "7-ways-to-sleep-cooler-on-hot-nights", "6-ways-to-make-a-cozy-winter-bed"],
    },
    "7-ways-to-make-your-bed-look-like-a-hotel-bed": {
        "sections": [
            ("How do you make the bed, step by step?", [
                "Put on the fitted sheet and smooth it from the centre outwards. Lay the flat sheet with the finished side facing down, so it shows the right way when you fold it back. Tuck the foot, then fold each bottom corner into a neat diagonal and tuck it under.",
                "Add the duvet and shake it so the filling sits evenly. Fold the top third back, stand the back pillows against the headboard and place the front pillows over them. Finish with a throw folded across the foot."]),
            ("How do you get the full, plump look?", [
                "A duvet insert one size larger than the cover can look fuller, if it fits without bunching badly. Two pillows on each side also add height. White or one pale colour keeps the whole bed looking calm.",
                "Smooth the creases by hand after you make it. If you like a very flat finish, iron or steam the pillowcases and the fold of the top sheet, since these are what you see first."]),
        ],
        "faq": [
            ("Why do hotels use white bedding?", "White looks clean, matches any room and can be washed together. At home you can get the same calm effect with white or a single soft neutral."),
            ("Do I need a flat sheet?", "No. Many people use only a fitted sheet and a duvet cover. A flat sheet gives the folded-back hotel look and is easy to wash often."),
            ("How many pillows should a bed have?", "Two per side gives a full look on a queen or king bed. Use fewer if moving them each night becomes a chore."),
        ],
        "related": ["7-steps-to-style-a-duvet-cover-like-a-luxury-hotel", "6-pillow-arrangements-for-a-styled-bed", "7-ways-to-keep-white-bedding-bright"],
    },
    "7-ways-to-style-a-small-bedroom": {
        "sections": [
            ("How do you plan the layout of a small bedroom?", [
                "Measure the room, the door swing and the wardrobe doors before moving anything. Place the bed first, usually on the wall you see least from the doorway or the one that leaves the clearest path.",
                "Try to keep a comfortable walking space, about 60 cm where you can. If that is not possible on both sides, put one side against the wall and use a wall shelf or hanging light in place of a second table."]),
            ("What makes a small room feel bigger?", [
                "Keep large surfaces quiet: similar colours on walls, curtains and bedding have fewer hard edges. Hang curtains high and wide so more of the window shows in the day.",
                "Choose furniture that does two jobs, such as a stool that works as a bedside table or a bed with drawers. Leave some floor and some wall empty."]),
        ],
        "table": (("Mattress (Australia)", "Size", "Room with 60 cm on both sides"), [
            ("Single", "92 x 188 cm", "About 212 cm wide"),
            ("Double", "138 x 188 cm", "About 258 cm wide"),
            ("Queen", "153 x 203 cm", "About 273 cm wide"),
            ("King", "183 x 203 cm", "About 303 cm wide"),
        ]),
        "faq": [
            ("Can a queen bed fit in a small bedroom?", "Often, yes. A queen mattress is 153 by 203 cm in Australia. Mark that size on the floor with tape, add the frame, and check that doors and drawers still open."),
            ("Should a small bedroom be painted white?", "It does not have to be. Light colours help bounce light, but one soft or even deep colour used consistently can also feel calm."),
            ("Where should the mirror go?", "Place it where it reflects a window or a lamp. Some people prefer not to see a mirror from the bed, so check the view from your pillow."),
        ],
        "related": ["7-bedroom-rules-for-a-calm-room", "7-guest-bedroom-ideas-that-feel-like-a-hotel", "6-bedding-colours-that-make-a-bedroom-feel-calm"],
    },
    "7-ways-to-keep-white-bedding-bright": {
        "sections": [
            ("How do you wash white bedding?", [
                "Read the care label first and use the warmest temperature it allows. Wash whites on their own and leave room in the drum so water can move through the sheets.",
                "Use the amount of detergent the packet gives. Too much can stay in the fabric and make it look dull. Dry fully before folding."]),
            ("Why do white sheets turn yellow?", [
                "Sweat, body oils, skin products and leftover detergent build up over time. Washing regularly, treating marks early and using a mattress and pillow protector all help.",
                "An oxygen bleach may help with dullness if the label allows it. Chlorine bleach can damage or yellow some fabrics, and it should never be mixed with other cleaning products."]),
        ],
        "faq": [
            ("How often should you wash sheets?", "About once a week is a common guide. Wash more often if you sweat a lot, share the bed with pets or have been unwell."),
            ("Can I put vinegar in the wash?", "Many people add a little white vinegar to the rinse. Check your washing machine manual first, and never use vinegar together with chlorine bleach."),
            ("How do I treat a stain on white sheets?", "Act quickly, rinse with cold water and dab on a little detergent or a stain remover that suits the fabric. Check that the mark has gone before drying, as heat can set it."),
        ],
        "related": ["7-ways-to-make-your-bed-look-like-a-hotel-bed", "6-sheet-fabrics-to-know-for-better-sleep", "7-neutral-bedding-ideas-for-a-calm-bedroom"],
    },
    "7-ways-to-sleep-cooler-on-hot-nights": {
        "sections": [
            ("What should you do before bedtime?", [
                "Close blinds or curtains on the sunny side during the day. When the air outside is cooler than inside, open windows to let it through, if it is safe to do so.",
                "Take away the heavy layers early, so the mattress is not holding extra warmth. Keep a glass of water near the bed and wear light, loose sleepwear."]),
            ("What if it is still too hot?", [
                "A fan can help air move across your skin. A lukewarm shower before bed may help you feel more comfortable. Sleeping in the coolest room of the home is worth trying.",
                "Very hot weather can be dangerous, especially for babies, older people and people who are unwell. Follow your local health service's heat advice and get medical help for signs of heat illness. In Australia, call 000 in an emergency."]),
        ],
        "faq": [
            ("What bedding is best for hot nights?", "A cotton percale or linen sheet with a thin cover is a common choice. Use layers you can push off, not one heavy duvet."),
            ("Does the colour of bedding keep you cool?", "Indoors at night, the weave and thickness matter far more than the colour. Light colours mainly make the room feel fresher."),
            ("What room temperature is good for sleep?", "The Sleep Foundation describes around 18.3°C (65°F) as generally ideal. Comfort differs between people, so adjust layers to suit you."),
        ],
        "related": ["6-sheet-fabrics-to-know-for-better-sleep", "6-reasons-bamboo-sheets-feel-so-soft", "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom"],
    },
    "7-ways-to-style-a-white-shirt": {'sections': [('How do you style a white shirt with jeans?', ['With straight or wide jeans, do a small front tuck and add a belt so the waist shows. With slim jeans, leave the shirt loose and roll the sleeves to just below the elbow.', 'Blue jeans feel relaxed and black jeans look sharper. Loafers, white trainers or ankle boots all work.']), ('How do you wear a white shirt for work?', ['Tuck it fully into black trousers or a pencil skirt and add a blazer. Keep jewellery simple and choose a bra close to your skin tone, which shows less than white.'])], 'faq': [('What can you wear over a white shirt?', 'A blazer for work, a crew neck jumper with the collar showing, or a sleeveless knit vest on mild days.'), ('How do you stop a white shirt looking plain?', 'Change one detail: open one more button, roll the sleeves, half tuck it, or add earrings or a coloured bag.'), ('How do you keep a white shirt bright?', 'Wash it soon after wearing, keep it apart from dark colours and dry it fully before putting it away.')], 'related': ['7-ways-to-wear-a-blazer-casually', '7-denim-rules-for-great-jeans', '7-ways-to-style-wide-leg-trousers']},
    "6-ways-to-style-ankle-boots": {'sections': [('How do you style ankle boots with jeans?', ['With skinny jeans, tuck the hem into the boot. With straight jeans, let the hem sit just over the top of the boot, or crop it slightly to show a little ankle or sock.', 'With wide jeans, a pointed or slim heeled boot under a long hem makes the leg look longer.']), ('How do you wear ankle boots with a dress or skirt?', ['A midi length looks balanced when the hem covers the top of the boot or leaves only a narrow gap. With short skirts, tights in a shade close to the boot give one long line.'])], 'faq': [('Can you wear ankle boots to work?', 'Yes. A plain leather or leather look boot with a low block heel works with tailored trousers or a midi skirt.'), ('Which ankle boot colour is the most useful?', 'Black goes with most outfits. Brown or tan is softer with denim, cream and camel.'), ('Do ankle boots make legs look shorter?', 'They can if the top cuts across bare leg. Match tights or trousers to the boot, or choose a lower V shaped front.')], 'related': ['7-shoe-pairs-every-woman-needs', '6-details-of-a-perfect-trench-coat', '7-ways-to-style-a-camel-coat']},
    "6-winter-bag-colours-that-go-with-everything": {'sections': [('What colour bag is best for winter?', ['Black, chocolate brown and camel are the easiest choices because they sit well with coats in most shades. Burgundy, forest green and navy add colour and still feel calm.', 'If you only want one, look at your coats. Choose the colour that works with the one you wear most.']), ('Should your bag match your shoes or coat?', ['It does not have to. Matching the bag to your boots looks neat, while a different shade from your coat stops the outfit feeling flat. Repeating a colour once, such as in a scarf, ties it together.'])], 'faq': [('Which bag colour goes with a camel coat?', 'Chocolate, black, cream and burgundy all work well with camel.'), ('Can you carry a light bag in winter?', 'Yes. Cream or taupe can look fresh against dark coats. Check for colour transfer from dark clothing and wipe it regularly.'), ('What size bag works in winter?', 'A medium or large bag suits gloves, a scarf and daily items, and keeps its balance against a bulky coat.')], 'related': ['7-ways-to-keep-your-handbag-looking-new', '7-bags-every-elegant-wardrobe-needs', '7-coat-styles-for-every-winter']},
    "7-ways-to-make-your-eyes-look-bigger": {'sections': [('How do you make your eyes look bigger with eyeliner?', ['Keep the line thin along the upper lashes and a little thicker towards the outer corner, ending in a small lift. Leave the inner corner bare.', 'A heavy dark ring all the way round usually makes eyes look smaller. A soft nude pencil on the lower waterline is gentler than bright white.']), ('How can your eyes look bigger without much makeup?', ['Curl your lashes, brush your brows up and tap a little concealer under the inner corners. These three steps open the eye area and take only a few minutes.'])], 'faq': [('Which eyeshadow makes eyes look bigger?', 'A light shade on the lid, a soft matte mid shade in the crease and a small light dot at the inner corner.'), ('Should you put mascara on the lower lashes?', 'A light coat can help. If it makes the lower line look heavy or smudges, leave it off.'), ('Is eyeliner safe on the waterline?', 'Use a pencil made for that area, keep it clean, do not share it and stop if your eyes sting or turn red.')], 'related': ['6-easy-makeup-steps-for-beginners', '7-steps-to-shape-a-perfect-brow', '7-ways-to-make-your-makeup-last-all-day']},
    "7-ways-to-use-a-vitamin-c-serum": {'sections': [('Should you use vitamin C serum in the morning or at night?', ['Many people use it in the morning, under moisturiser and sunscreen. Night use is possible too. The best time is the one you will keep up without irritating your skin.']), ('What order do you apply it in?', ['Cleanse, pat dry, apply a few drops of serum, let it settle, then moisturise. In the morning, finish with sunscreen.', 'Follow the label on your product, because strengths and formulas differ. Patch test a small area first and stop if your skin stays red, stings or swells.'])], 'faq': [('How often should you use vitamin C serum?', 'Start two or three times a week. If your skin stays comfortable, you can build up to daily.'), ('Can you use vitamin C with retinol?', 'A common approach is to keep them apart: vitamin C in the morning and retinol at night.'), ('Why has my serum turned dark?', 'Some vitamin C formulas darken as they age with air and light. Check the label and replace it if the colour or smell has clearly changed.')], 'related': ['vitamin-c-vs-retinol-which-one-wins', '6-serum-ingredients-that-matter', '7-steps-for-a-night-skincare-routine']},
    "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom": {'sections': [('How do you make a linen bed look like a hotel bed?', ['Start with a smooth fitted sheet, add a flat sheet if you like one, then a full duvet in a linen cover. Fold the top third back and line pillows in pairs.', 'Linen creases by nature. Shake it well after washing and smooth it with your hands for a relaxed, tidy look.']), ('Which linen colours look most elegant?', ['White looks crisp, oatmeal and natural look warm, and soft grey or sage add quiet colour. Keeping to two or three shades looks calmer than many.'])], 'faq': [('Is linen good for hot and cold weather?', 'Linen lets air move, so many people like it on warm nights. In cooler months, add a warmer duvet or a throw.'), ('How do you wash linen bedding?', 'Follow the care label. Gentle cycles, mild detergent and not overdrying help it stay soft.'), ('Can you mix linen with cotton?', 'Yes. Cotton sheets with a linen duvet cover or pillowcases give a soft feel with some texture.')], 'related': ['7-ways-to-make-your-bed-look-like-a-hotel-bed', '6-sheet-fabrics-to-know-for-better-sleep', '6-pillow-arrangements-for-a-styled-bed']},
    "6-easy-makeup-steps-for-beginners": {'sections': [('What do you need for an easy everyday makeup look?', ['Start with a small kit: moisturiser, primer if you like it, a light foundation or skin tint, concealer, one blush, mascara and a lip colour.', 'A damp sponge and clean fingers are enough to begin. Add brushes later, when you know which steps you use.']), ('How do you keep beginner makeup looking natural?', ['Use less than you think and build slowly. Check your face near a window, blend the edges at the jaw and hairline, and choose blush and lip colours close to your own flush.'])], 'faq': [('Which step should a beginner learn first?', 'Skin preparation and thin layers of base. A smooth base makes every other step easier.'), ('How do you choose a foundation shade?', 'Test a few shades along your jaw and check them in daylight. The one that seems to disappear is usually closest.'), ('Should you wash sponges and brushes?', 'Yes. Wash them often with gentle soap and let them dry fully before using them again.')], 'related': ['7-ways-to-make-your-makeup-last-all-day', '7-ways-to-make-your-eyes-look-bigger', '7-foundation-shades-for-every-skin-tone']},
    "6-red-lipstick-shades-for-every-skin-tone": {'sections': [('Which red lipstick suits your skin tone?', ['Treat skin tone as a starting point, not a rule. Fair skin often likes blue reds and soft cherry, medium skin warm and true reds, and deep skin rich berry, wine and bright reds.', 'Undertone matters too. Cool undertones tend to suit blue based reds, warm undertones orange or brick reds, and neutral undertones can wear either.']), ('How do you wear red lipstick neatly?', ['Smooth your lips, outline them with a matching liner, apply from the centre outwards, blot and add a second thin coat. Tidy the edge with a little concealer on a small brush.'])], 'faq': [('How can you tell your undertone?', 'In daylight, greenish wrist veins often suggest warm, bluish veins cool, and a mix neutral. It is only a rough guide.'), ('Matte or glossy red?', 'Matte usually lasts longer. Glossy or satin feels softer and can look fuller.'), ('Which red is easiest to start with?', 'A sheer red or a red tinted balm. It gives colour with soft edges, so small mistakes show less.')], 'related': ['7-ways-to-make-your-lipstick-last-all-day', '7-lipstick-shades-for-every-skin-tone', '6-easy-makeup-steps-for-beginners']},
    "6-throw-blanket-textures-that-matter": {'sections': [('Which throw blanket texture should you choose?', ['For warmth, look at wool, fleece or a chunky knit. For warm weather, a cotton waffle or linen feels lighter. Velvet and faux fur add a richer look.', 'Think about who uses it. Homes with pets or children may prefer a tight weave that washes easily and snags less.']), ('How do you style a throw on a sofa or bed?', ['Fold it over one arm, drape it loosely across a corner, or lay it in a flat band at the foot of the bed. One textured throw against a smooth sofa stands out well.'])], 'faq': [('What size throw works on a sofa?', 'Around 130 by 170 centimetres suits most sofas. A larger one is better for two people.'), ('Which throws shed the least?', 'Tightly woven cotton and linen usually shed less than loose knits or some faux furs.'), ('How do you wash a throw?', 'Follow the care label. Wool and faux fur often need a gentle wash or airing instead of a hot cycle.')], 'related': ['7-ways-to-style-a-cream-sofa', '6-ways-to-make-a-cozy-winter-bed', '7-ways-to-layer-your-bedding-for-a-cozy-bedroom']},
    "7-steps-for-the-perfect-night-skincare-routine": {'sections': [('What order should a night skincare routine go in?', ['Remove makeup and sunscreen, cleanse, then apply thinner products before thicker ones: serum, eye cream if you use one, then moisturiser.', 'Toner is optional. A simple routine of cleanser and moisturiser is a good start, and you can add one product at a time.']), ('What should you not mix at night?', ['Strong exfoliating acids and retinol in the same evening can irritate some skin. Many people use them on different nights. Stop if your skin burns or stays red.'])], 'faq': [('Do you need to double cleanse?', 'It helps when you wear makeup or water resistant sunscreen. On bare skin days, one gentle cleanse is usually enough.'), ('How long should you wait between products?', 'A short moment until each layer no longer feels wet is enough for most.'), ('Can anyone use retinol?', 'Not everyone. Avoid it if you are pregnant, and ask a pharmacist or dermatologist if you are unsure or have a skin condition.')], 'related': ['7-ways-to-use-a-vitamin-c-serum', 'vitamin-c-vs-retinol-which-one-wins', '7-skincare-rules-for-healthy-skin']},
    "6-tote-bag-outfits-for-everyday-errands": {'sections': [('What do you wear with a tote bag every day?', ['Straight jeans, a plain top and trainers is the easiest base. In cooler weather add a trench or a long cardigan. On warm days, a simple cotton dress and flat sandals work well.']), ('What size and colour tote is most useful?', ['A medium tote that holds a wallet, bottle and light layer suits most errands. Black, tan and cream go with many outfits.', 'Longer handles let it sit on the shoulder over a coat, and an inside pocket stops keys getting lost.'])], 'faq': [('Canvas or leather tote?', 'Canvas is light and casual. Leather or a leather look tote is smarter and wipes clean.'), ('How do you stop a tote looking messy?', 'Use a small pouch for loose items and empty it once a week.'), ('Can a tote work with a smart outfit?', 'Yes. Choose a structured shape in a plain colour.')], 'related': ['7-ways-to-style-a-tote-bag-for-work', '7-bags-every-elegant-wardrobe-needs', '6-casual-outfits-you-will-wear-on-repeat']},
    "7-denim-rules-for-great-jeans": {'sections': [('How should good jeans fit?', ['The waist should stay put without digging in, and you should be able to sit comfortably. Check the back view, the knees and where the hem lands on your usual shoes.']), ('Can you wear denim with denim?', ['Yes. Either match the two washes closely, or make them clearly different, such as a light shirt with dark jeans. A belt or plain top underneath breaks up the look.'])], 'faq': [('Which jeans wash is the most versatile?', 'A plain mid or dark blue without heavy fading dresses up and down easily.'), ('How often should you wash jeans?', 'Only when they need it for many people. Wash inside out in cool water and air dry to protect colour and shape.'), ('Which jeans are smart enough for work?', 'Dark straight or wide jeans without rips, if your workplace allows denim.')], 'related': ['7-ways-to-style-wide-leg-trousers', '7-ways-to-style-a-white-shirt', '7-ways-to-wear-a-blazer-casually']},
    "gel-vs-acrylic-nails-which-one-wins": {'sections': [('Is gel or acrylic better?', ['It depends on what you want. Gel tends to look glossy and feel flexible, so many people choose it for short, natural looking nails. Acrylic is firmer and often chosen for extra length and shape.']), ('How do you look after your nails with either?', ['Do not peel or bite them off, as this can take layers of the natural nail. Have them removed properly, use cuticle oil and take a break if nails feel thin or sore.'])], 'faq': [('Which lasts longer?', 'Both commonly need attention after two to three weeks, depending on your nails and daily tasks.'), ('What is dip powder?', 'A coloured powder set with a liquid on the nail. It is a third option that feels firm and does not use a curing lamp.'), ('When should you see a professional?', 'If you notice pain, swelling, lifting or a change in nail colour, remove nothing yourself and ask a pharmacist or doctor.')], 'related': ['gel-vs-regular-nail-polish-which-one-wins', '7-nail-shapes-for-every-hand', '6-christmas-nail-ideas-for-the-holidays']},
    "rug-vs-no-rug-in-a-small-living-room-which-one-wins": {'sections': [('Does a small living room need a rug?', ['No, it is optional. A rug helps mark the seating area and softens sound. Bare floor looks open and is easier to clean. If your floor is cold or the room echoes, a rug is worth trying.']), ('What size rug suits a small living room?', ['Choose one large enough for at least the front legs of the sofa and chairs to sit on it. A tiny rug floating in the middle can make the room look smaller.', 'Before buying, mark the size on the floor with tape and check that doors open freely.'])], 'faq': [('What colour rug makes a room look bigger?', 'Light, low contrast colours close to the floor or walls usually feel more open.'), ('Which rug is easiest to clean?', 'A flat weave or low pile rug is usually easier to vacuum than a deep shaggy one.'), ('How do you stop a rug slipping?', 'Use a non slip pad made for your floor type and keep the edges flat.')], 'related': ['8-small-living-room-ideas-that-feel-bigger', '7-ways-to-make-a-small-living-room-look-bigger', '7-living-room-mistakes-that-make-it-look-smaller']},
}


def _add_inbox():
    from inbox import load
    for slug, x in load()[0].items():
        EXTRA.setdefault(slug, x)


from priority import EXTRA as _PRIORITY
for _s, _x in _PRIORITY.items():
    EXTRA.setdefault(_s, _x)
_add_inbox()


def faq(slug):
    return EXTRA.get(slug, {}).get("faq", [])


def block(slug, by):
    x = EXTRA.get(slug)
    if not x:
        return ""
    out = "".join(f"<h2>{html.escape(h)}</h2>" + "".join(f"<p>{html.escape(p)}</p>" for p in ps) for h, ps in x["sections"])
    if "table" in x:
        head, rows = x["table"]
        out += ('<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:.92rem"><thead><tr>'
                + "".join(f'<th scope="col" style="text-align:left;border:1px solid var(--line);padding:.5rem">{html.escape(c)}</th>' for c in head)
                + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f'<td style="border:1px solid var(--line);padding:.5rem;vertical-align:top">{html.escape(c)}</td>' for c in r) + "</tr>" for r in rows)
                + "</tbody></table></div>")
    out += "<h2>Common questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in x["faq"])
    links = [f'<li><a href="{s}.html">{html.escape(by[s]["title"])}</a></li>' for s in x.get("related", []) if s in by]
    if links:
        out += f"<h2>Read next</h2><ul>{''.join(links)}</ul>"
    return out
