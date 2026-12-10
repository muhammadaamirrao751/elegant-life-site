"""Homepage questions and answers: question headings, short direct answers, a list, a table and definitions."""

QA = [
    ("what-is-elegant-life", "What is Elegant Life?",
     "Elegant Life is a free library of step-by-step guides for home decor, fashion and beauty. Each guide gives a short numbered list and one rule to remember, so you can try an idea the same day. The guides are written out in full here and saved on Pinterest."),
    ("how-to-use-a-guide", "How do you use an Elegant Life guide?",
     "Pick one guide that matches something you want to change this week, such as a sofa, an outfit or a morning routine. Read the numbered steps once, gather what you already own, then try them in order. Keep the final rule in mind the next time you shop or tidy."),
    ("how-to-make-a-bedroom-calm", "How do you make a bedroom feel calm?",
     'Start with light and clutter: use a warm lamp, clear the bedside tables and move laundry out of sight. Then choose one main colour with one or two quiet partners, and keep the bed to a few soft layers. Our <a href="topics/bedroom-ideas.html">calm bedroom ideas page</a> explains each part.'),
    ("do-shop-links-earn-money", "Does Elegant Life earn money from shop links?",
     "Yes. The shop links on this site are affiliate links, so Elegant Life may earn a small commission if you buy through them. You pay no extra cost. The guides are free to read, and you can follow most steps with things you already have at home."),
]
HOWTO = ["Start with crisp, clean sheets", "Add a plump duvet in a smooth cover", "Fold the top of the bedding back neatly",
         "Place two pillows on each side", "Lay a folded throw across the foot", "Tuck the corners for clean lines"]
FABRICS = [("Cotton percale", "Crisp and cool", "Warm sleepers"), ("Linen", "Airy and relaxed", "Warm weather"),
           ("Sateen cotton", "Smooth with a soft sheen", "A dressed-up bed"), ("Flannel", "Brushed and warm", "Cold nights")]
TERMS = [("Guide", "A guide is a short numbered list of steps on one topic."),
         ("Rule", "The rule is the one line to remember from a guide."),
         ("Look", "A look is one styling idea shown in a picture, with links to shop or read more.")]

CSS = ('<style>.answers h3{margin:1.6rem 0 .4rem;font-size:1.1rem}.answers summary h3{display:inline;margin:0;font:inherit}'
       '.answers table{border-collapse:collapse;width:100%;margin-top:.6rem}.answers th,.answers td{border:1px solid var(--line);padding:.55rem .6rem;text-align:left;vertical-align:top}'
       '.answers dt{color:var(--gold);margin-top:.7rem}</style>')


def block():
    qa = "".join(f'<h3 id="{i}">{q}</h3><p>{a}</p>' for i, q, a in QA)
    steps = "".join(f"<li>{s}</li>" for s in HOWTO)
    rows = "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td><td>{c}</td></tr>" for a, b, c in FABRICS)
    terms = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in TERMS)
    return (CSS + qa
            + '<h3 id="how-to-make-a-hotel-bed">How to make a bed look like a hotel bed</h3>'
            + '<p>A hotel bed is a bed made with smooth, layered bedding, plump pillows and a folded throw. Use clean layers and keep the lines straight. Work from the sheet upward, add the pillows, then finish with a throw. Six small steps are enough for most beds at home, and the <a href="guides/7-ways-to-make-your-bed-look-like-a-hotel-bed.html">full hotel bed guide</a> has more detail.</p>'
            + f"<ol style=\"padding-left:1.2rem\">{steps}</ol>"
            + '<h3 id="which-sheet-fabric">Which sheet fabric should you choose?</h3>'
            + '<p>Percale is a plain cotton weave that feels crisp and cool, and linen is airy and relaxed, so both suit warmer nights. Sateen is a smooth cotton weave with a soft sheen, and flannel adds warmth in winter. Check the care label before buying, because washing needs differ between fabrics and brands.</p>'
            + f'<table><thead><tr><th scope="col">Fabric</th><th scope="col">Feel</th><th scope="col">Suits</th></tr></thead><tbody>{rows}</tbody></table>'
            + '<h3 id="how-to-choose-a-colour-palette">How to choose a bedroom colour palette</h3>'
            + '<p>A colour palette is a small set of colours that you repeat around a room. Choosing it before you shop makes it easier to say no to things that will not match. Start with one main colour, add one or two quiet partners, then repeat them on bedding and curtains.</p>'
            + '<ol style="padding-left:1.2rem"><li>Pick one main colour you already like</li><li>Add one or two quiet partner colours</li><li>Test fabric in daylight and lamp light</li><li>Repeat the colours on bedding and curtains</li></ol>'
            + '<h3 id="how-to-save-a-guide-on-pinterest">How to save a guide on Pinterest</h3>'
            + '<p>Every guide on this site has a save button that opens its Pinterest pin, so you can keep it on one of your boards and come back to it later. Saving takes a few seconds, costs nothing, and keeps the full steps one tap away whenever you need them.</p>'
            + '<ol style="padding-left:1.2rem"><li>Open the guide you want to keep</li><li>Tap the Save this guide on Pinterest button</li><li>Choose a board, or make a new one for it</li><li>Add a short note if it helps you find it later</li><li>Open your board any time to read the full guide again</li></ol>'
            + f'<h3 id="words-we-use">What do the words on this site mean?</h3><dl>{terms}</dl>')
