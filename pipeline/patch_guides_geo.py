"""GEO quick fixes: add safe numbers to priority guide steps + stamp updated date.

Run once from the repo root. Edits data/guides.json in place.
Numbers are standard, safe guidance only (sizes, portions, times, counts).
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data/guides.json")

EDITS = {
    "7-steps-to-style-a-duvet-cover-like-a-luxury-hotel": [
        ("Fold the top third down",
         "Fold the top third (about 60 cm on a standard duvet) down"),
        ("Add two plump pillows",
         "Add two plump 50 x 75 cm pillows"),
        ("Layer a throw across the foot",
         "Layer a throw about 130 cm wide across the foot"),
        ("Step back and check the lines",
         "Step back 2 metres and check the lines"),
    ],
    "7-foods-that-give-you-clear-skin": [
        ("Salmon, omega 3 calms redness",
         "Salmon, omega 3 calms redness, a 100 g serving 2 times a week"),
        ("Blueberries, antioxidants fight dullness",
         "Blueberries, antioxidants fight dullness, a small handful (about 80 g) a day"),
        ("Avocado, healthy fats keep skin plump",
         "Avocado, healthy fats keep skin plump, half an avocado a day"),
        ("Walnuts, zinc helps heal breakouts",
         "Walnuts, zinc helps heal breakouts, a small handful (about 30 g) a day"),
        ("Sweet potato, beta carotene adds glow",
         "Sweet potato, beta carotene adds glow, one medium sweet potato (about 150 g)"),
        ("Green tea, calms spots and redness",
         "Green tea, calms spots and redness, 1 to 2 cups a day"),
        ("Dark chocolate, flavanols keep skin smooth",
         "Dark chocolate, flavanols keep skin smooth, 1 to 2 small squares (about 20 g)"),
    ],
    "7-smart-swaps-to-look-expensive-on-a-budget": [
        ("Swap cheap shoes for clean leather",
         "Swap cheap shoes for clean leather, polished once a week"),
    ],
    "7-ways-to-style-a-cream-sofa": [
        ("Layer cushions in three sizes",
         "Layer cushions in three sizes: 50 cm, 45 cm and 40 cm"),
        ("Mix textures not colours",
         "Mix 3 textures, not colours"),
        ("Fold a warm throw over one arm",
         "Fold a warm throw about 130 cm wide over one arm"),
        ("Ground it with a rug",
         "Ground it with a rug that runs at least 15 cm past the sofa on each side"),
    ],
    "7-hair-washing-mistakes-that-damage-your-hair": [
        ("Washing with water that is too hot",
         "Washing with water that is too hot: keep it lukewarm, around 37 °C"),
        ("Shampooing every single day",
         "Shampooing every single day: most hair only needs washing 2 to 3 times a week"),
        ("Skipping conditioner on the ends",
         "Skipping conditioner on the ends: a coin-sized amount is enough"),
    ],
    "7-ways-to-style-a-sleek-ponytail": [
        ("Brush hair back with a smoothing serum",
         "Brush hair back with a pea-sized amount of smoothing serum"),
        ("Smooth flyaways with a toothbrush and spray",
         "Smooth flyaways with a toothbrush and a light spray from 15 cm away"),
    ],
    "7-ways-to-use-a-jade-roller": [
        ("Chill it in the fridge before use",
         "Chill it in the fridge for 10 minutes before use"),
        ("Roll upwards on the cheeks",
         "Roll upwards on the cheeks, 3 to 5 slow passes"),
    ],
    "gel-vs-acrylic-nails-which-one-wins": [
        ("Removal: gel soaks off gently, acrylic needs filing",
         "Removal: gel soaks off in 10 to 15 minutes, acrylic needs filing"),
    ],
    "7-ways-to-use-a-vitamin-c-serum": [
        ("Always follow with sunscreen",
         "Always follow with sunscreen, SPF 30 or higher"),
        ("Start slowly if your skin is sensitive",
         "Start slowly if your skin is sensitive, 2 to 3 times a week, then daily"),
    ],
}

def main():
    store = json.load(open(PATH))
    by_slug = {v["slug"]: v for v in store.values()}
    changed = 0
    for slug, pairs in EDITS.items():
        g = by_slug.get(slug)
        if not g:
            print(f"MISSING GUIDE: {slug}"); sys.exit(1)
        for old, new in pairs:
            if old not in g["steps"]:
                print(f"STEP NOT FOUND in {slug}: {old!r}"); sys.exit(1)
            g["steps"][g["steps"].index(old)] = new
            changed += 1
    for v in store.values():
        v["updated"] = "2026-12-10"
    json.dump(store, open(PATH, "w"), indent=1, ensure_ascii=False)
    print(f"steps edited: {changed} across {len(EDITS)} guides")
    print(f"updated stamped on {len(store)} guides")

if __name__ == "__main__":
    main()
