"""Awin product cards on existing guides (owner approved 29 December 2026; order in muse/report.md, 25 December).

One card per product. Keep the product links exactly as Awin gave them. No prices, codes, sale words or promises.
The line on each card says only what the shop's own page or product name says."""
import html

NOTE = "Some links on this page are affiliate links. Elegant Life may earn a small commission if you buy through them, at no extra cost to you."
MID = {"Simple Project": (99013, "simpleprojectus.com"), "Ecosusi": (23275, "www.ecosusi.com"), "Sleep Zone": (79814, "sleepzonelife.com"),
       "Simpletics": (117109, "simpletics.com"), "CozySpiritStudio": (130331, "cozyspiritstudio.com")}

CARDS = {  # guide: [(shop, product, page on the shop, what it is)]
    "7-ways-to-make-your-bathroom-look-expensive": [
        ("Simple Project", "24 inch bathroom vanity with vessel sink", "24-inch-bathroom-vanity-with-vessel-sink", "A compact vanity with a ceramic vessel sink and faucet.")],
    "6-small-bathroom-ideas-that-save-space-and-look-luxe": [
        ("Simple Project", "30 inch floating bathroom vanity", "30-inch-floating-bathroom-vanity", "Wall mounted, so more of the floor stays in view.")],
    "7-calm-touches-for-a-spa-bathroom-at-home": [
        ("Simple Project", "Freestanding tub faucet with hand shower", "freestanding-tub-faucet-with-hand-shower", "Floor mounted, with a hand shower on a hose for rinsing.")],
    "6-double-vanity-ideas-for-a-shared-bathroom": [
        ("Simple Project", "48 inch bathroom vanity with vessel sink and side cabinet", "48-inch-bathroom-vanity-with-vessel-sink-side-cabinet", "One vessel sink with side storage, for rooms where a second basin will not fit.")],
    "7-elegant-work-totes-for-the-office": [
        ("Ecosusi", "Olivia classic PU leather handbag for 15.6 inch laptop tote", "olivias-classic-pu-leather-handbag-for-15-6-inch-laptop-tote", "A structured work tote for 13 to 15.6 inch laptops.")],
    "6-tote-bag-outfits-for-everyday-errands": [
        ("Ecosusi", "Olivia canvas vegan leather tote", "olivias-canvas-13-vegan-leather-tote", "The 13 inch tote in canvas and vegan leather.")],
    "7-ways-to-style-a-tote-bag-for-work": [
        ("Ecosusi", "Evelyn retro PU leather tote", "evelyn-retro-pu-leather-tote", "A retro style tote in PU leather.")],
    "cheap-vs-expensive-handbag-which-look-wins": [
        ("Ecosusi", "Clara vintage shoulder camera bag", "clara-vintage-shoulder-camera-bag", "A vintage style shoulder bag in a camera bag shape.")],
    "7-ways-to-layer-your-bedding-for-a-cozy-bedroom": [
        ("Sleep Zone", "Cool Zone reversible cooling comforter set", "cool-zone-reversible-cooling-comforter-set-for-hot-sleepers", "A reversible comforter with a lightweight fill and matching shams.")],
    "7-linen-bedding-ideas-for-a-luxury-hotel-bedroom": [
        ("Sleep Zone", "European linen duvet cover set", "european-linen-duvet-cover-set", "A duvet cover set in European linen.")],
    "7-neutral-bedding-ideas-for-a-calm-bedroom": [
        ("Sleep Zone", "European linen sheet set", "european-linen-sheet-set", "A sheet set in European linen.")],
    "7-ways-to-keep-white-bedding-bright": [
        ("Sleep Zone", "Cotton jersey duvet cover set", "cotton-jersey-duvet-cover-set", "100% cotton jersey knit. White is one of the colours.")],
    "how-to-use-hair-texture-spray-for-men": [
        ("Simpletics", "Sea Salt Spray", "salt-spray", "A spray for loose texture before you shape the style."),
        ("Simpletics", "Texture Powder", "texture-powder", "A styling powder for texture and volume.")],
    "7-hair-products-for-every-hair-type": [
        ("Simpletics", "Hair Clay", "clay", "A matte finish clay for shaping."),
        ("Simpletics", "Full Styling Kit", "full-styling-kit", "Sea salt spray, texture powder and hair clay together.")],
    "7-ways-to-style-curly-hair": [
        ("Simpletics", "Curl Mousse", "curl-mousse", "A mousse made for wavy and curly hair.")],
    "living-room-wall-art-ideas-large-abstract-art": [
        ("CozySpiritStudio", "Abstract shapes gallery poster wall art", "abstract-shapes-gallery-poster-wall-art", "Abstract shapes in a gallery poster style."),
        ("CozySpiritStudio", "Abstract landscape river poster wall art", "abstract-landscape-river-poster-wall-art", "An abstract river landscape."),
        ("CozySpiritStudio", "Abstract grid and color blocks poster", "abstract-grid-and-color-blocks-poster", "A grid of colour blocks.")],
}


def link(shop, page):
    mid, site = MID[shop]
    return f"https://www.awin1.com/cread.php?awinmid={mid}&awinaffid=3177781&ued=https%3A%2F%2F{site}%2Fproducts%2F{page}"


def cards(slug):
    """The product cards alone; the affiliate note goes above them."""
    e = html.escape
    items = "".join(
        '<div class="product-card" style="flex:1 1 240px;border:1px solid var(--line);border-radius:12px;padding:14px 16px">'
        f'<b>{e(name)}</b><p class="muted" style="margin:4px 0 10px">{e(shop)}. {e(line)}</p>'
        f'<a class="btn" href="{e(link(shop, page))}" target="_blank" rel="sponsored nofollow noopener">Shop {e(name)} - affiliate link</a></div>'
        for shop, name, page, line in CARDS.get(slug, []))
    return f'<div style="display:flex;flex-wrap:wrap;gap:12px;margin:12px 0">{items}</div>' if items else ""


def box(slug, others=()):
    """The whole shop box for a guide with cards; other shop links stay, with the same label."""
    if slug not in CARDS:
        return ""
    e = html.escape
    more = "".join(f'<a class="btn" href="{e(u)}" target="_blank" rel="sponsored nofollow noopener">{e(t)} - affiliate link</a>' for t, u in others)
    return (f'<b>Shop the look</b><p class="muted"><small>Affiliate note: {NOTE}</small></p>{cards(slug)}'
            + (f'<div class="shop-links">{more}</div>' if more else ""))
