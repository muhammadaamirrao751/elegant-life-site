"""Turn one pin image into a fly-in set: cover image, emptied background ("plate") and items.

Text blocks (found with OCR) become frosted slots that their cards fly back into.
Objects (found with an AI cut-out model) become ghost silhouettes that the real objects land on.
"""
import os, json, random
import numpy as np, cv2
from PIL import Image

W, H = 760, 1140

def cover(img):
    """Resize + centre-crop to 760x1140 (what the site's 2:3 frame shows)."""
    w, h = img.size
    s = max(W / w, H / h)
    img = img.resize((max(W, round(w * s)), max(H, round(h * s))), Image.LANCZOS)
    x = (img.width - W) // 2; y = (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))

def text_blocks(bgr):
    try:
        import pytesseract
    except ImportError:
        return []
    big = cv2.resize(bgr, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    gray = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)
    mask = np.zeros((H, W), np.uint8)
    for img in (gray, 255 - gray):                       # light-on-dark and dark-on-light text
        d = pytesseract.image_to_data(img, config="--psm 11", output_type=pytesseract.Output.DICT)
        for i, txt in enumerate(d["text"]):
            t = (txt or "").strip()
            try: conf = float(d["conf"][i])
            except Exception: conf = -1
            if conf < 55 or len([c for c in t if c.isalnum()]) < 2: continue
            x, y, w, h = [v // 2 for v in (d["left"][i], d["top"][i], d["width"][i], d["height"][i])]
            if h < 6 or h > 140 or w > W * .95: continue
            mask[y:y + h, x:x + w] = 255
    if not mask.any(): return []
    merged = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (48, 15)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(merged)
    rects = []
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if a < W * H * .0012: continue
        rects.append([max(0, x - 10), max(0, y - 8), min(W, x + w + 10), min(H, y + h + 8)])
    # merge rects that overlap or nearly touch
    changed = True
    while changed:
        changed = False
        for i in range(len(rects)):
            for j in range(i + 1, len(rects)):
                a, b = rects[i], rects[j]
                if a[0] < b[2] + 4 and b[0] < a[2] + 4 and a[1] < b[3] + 4 and b[1] < a[3] + 4:
                    rects[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    rects.pop(j); changed = True; break
            if changed: break
    rects = [r for r in rects if (r[2] - r[0]) * (r[3] - r[1]) < W * H * .55]
    rects.sort(key=lambda r: (r[1] // 40, r[0]))
    return rects[:16]

_SESSION = None
def _saliency(rgb):
    global _SESSION
    from rembg import new_session, remove
    if _SESSION is None: _SESSION = new_session("u2net")
    a = np.array(remove(Image.fromarray(rgb), session=_SESSION, only_mask=True))
    return a[..., 0] if a.ndim == 3 else a

def objects(rgb, text_rects, max_objects=7):
    """Find objects one at a time: cut the most eye-catching thing, erase it, look again."""
    try:
        import rembg  # noqa
    except ImportError:
        return []
    cur = rgb.copy(); taken = np.zeros((H, W), np.uint8); out = []
    centres = [((x0 + x1) / 2, (y0 + y1) / 2) for x0, y0, x1, y1 in text_rects]
    for _ in range(max_objects + 3):
        if len(out) >= max_objects: break
        a = _saliency(cur)
        hard = (a > 128).astype(np.uint8) * 255
        for x0, y0, x1, y1 in text_rects: hard[y0:y1, x0:x1] = 0
        hard[taken > 0] = 0
        hard = cv2.morphologyEx(hard, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(hard)
        cands = sorted([k for k in range(1, n) if st[k][4] > W * H * .01], key=lambda k: -st[k][4])
        if not cands: break
        found = False
        for k in cands:
            x, y, w, h, area = st[k]
            if area > W * H * .45: continue                          # that's the whole picture, not an object
            inside = sum(1 for cx, cy in centres if x <= cx <= x + w and y <= cy <= y + h)
            if inside >= 2: continue                                 # a panel full of text, not an object
            m = cv2.dilate((lab == k).astype(np.uint8) * 255, np.ones((5, 5), np.uint8))
            alpha = np.minimum(a, m).astype(np.uint8)
            ys, xs = np.where(alpha > 10)
            r = [int(max(0, xs.min() - 2)), int(max(0, ys.min() - 2)), int(min(W, xs.max() + 3)), int(min(H, ys.max() + 3))]
            out.append((r, alpha)); taken = np.maximum(taken, (alpha > 40).astype(np.uint8) * 255); found = True
            break
        if not found: break
        # erase what we just took so the next pass sees what was behind it
        sm = cv2.resize(cur, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        mk = cv2.resize(cv2.dilate(taken, np.ones((9, 9), np.uint8)), (W // 4, H // 4), interpolation=cv2.INTER_NEAREST)
        fill = cv2.resize(cv2.inpaint(sm, mk, 5, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC)
        cur = np.where(cv2.dilate(taken, np.ones((9, 9), np.uint8))[..., None] > 0, fill, cur)
    out.sort(key=lambda o: o[0][3])          # lower on the page = nearer the viewer = lands last
    return out

def process(src_path, out_dir, url_prefix, seed=0):
    rnd = random.Random(seed)
    os.makedirs(out_dir, exist_ok=True)
    img = cover(Image.open(src_path).convert("RGB"))
    rgb = np.array(img); bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    img.save(os.path.join(out_dir, "cover.webp"), quality=84)
    texts = text_blocks(bgr)
    objs = objects(rgb, texts)

    # emptied background
    plate = bgr.astype(np.float32)
    if texts:
        tm = np.zeros((H, W), np.uint8)
        for x0, y0, x1, y1 in texts: tm[max(0, y0 - 6):y1 + 6, max(0, x0 - 6):x1 + 6] = 255
        frost = cv2.GaussianBlur(cv2.GaussianBlur(bgr, (0, 0), 26), (0, 0), 10).astype(np.float32)
        soft = cv2.GaussianBlur(tm, (0, 0), 2.5).astype(np.float32)[..., None] / 255
        plate = plate * (1 - soft) + frost * soft
    if objs:
        om = np.zeros((H, W), np.uint8)
        for r, al in objs: om = np.maximum(om, al)
        om = cv2.erode((om > 128).astype(np.uint8) * 255, np.ones((3, 3), np.uint8))
        g = cv2.GaussianBlur(bgr, (0, 0), 7).astype(np.float32)
        g = (g * .35 + g.mean(axis=2, keepdims=True) * .65) * .42
        soft = cv2.GaussianBlur(om, (0, 0), 1.5).astype(np.float32)[..., None] / 255
        plate = plate * (1 - soft) + g * soft
    cv2.imwrite(os.path.join(out_dir, "plate.webp"), np.clip(plate, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 76])

    items = []
    for i, (r, al) in enumerate(objs):
        x0, y0, x1, y1 = r
        cut = np.dstack([bgr[y0:y1, x0:x1], al[y0:y1, x0:x1]])
        name = f"cut{i}.webp"; cv2.imwrite(os.path.join(out_dir, name), cut, [cv2.IMWRITE_WEBP_QUALITY, 84])
        cx, cy = (x0 + x1) / 2 - W / 2, (y0 + y1) / 2 - H / 2
        ang = np.arctan2(cy, cx) + rnd.uniform(-.6, .6); d = rnd.uniform(520, 860)
        area = (x1 - x0) * (y1 - y0) / (W * H)
        items.append({"r": r, "src": f"{url_prefix}/{name}", "ox": round(float(np.cos(ang) * d)), "oy": round(float(np.sin(ang) * d)),
                      "rot": round(rnd.uniform(-.8, .8), 2), "s": round(rnd.uniform(1.25, 1.6), 2), "delay": round(i * .16, 2),
                      "k": round(.018 - .009 * min(1, area * 4), 4), "c": .12, "sway": 0})
    items += [list(map(int, r)) for r in texts]
    if not items:   # nothing detected: fall back to a 3x4 tile assembly
        items = [[x * W // 3, y * H // 4, (x + 1) * W // 3, (y + 1) * H // 4] for y in range(4) for x in range(3)]
    return {"image": f"{url_prefix}/cover.webp", "plate": f"{url_prefix}/plate.webp", "items": items,
            "found": {"text_blocks": len(texts), "objects": len(objs)}}

if __name__ == "__main__":
    import sys
    print(json.dumps(process(sys.argv[1], sys.argv[2], sys.argv[3]), indent=1)[:1500])
