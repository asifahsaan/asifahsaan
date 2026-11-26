"""Procedurally generated, ORIGINAL illustrations for the two imaging projects
(histopathology-style tissue patch, retinal-fundus-style image). They are artwork,
not patient data. Each is embedded in an animated SVG (scan line / highlight box).
Needs Pillow + numpy.   python tools/gen_art.py"""
import base64, io, math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "projects")
os.makedirs(OUT, exist_ok=True)
W, H = 640, 330
FONT = "Segoe UI,Helvetica Neue,Arial,sans-serif"
rng = np.random.default_rng(11)
random.seed(11)

def noise(w, h, scale, amp=1.0):
    small = rng.normal(0, 1, (max(2, h // scale), max(2, w // scale)))
    im = Image.fromarray(((small - small.min()) / (np.ptp(small) + 1e-9) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)
    return (np.asarray(im, dtype=float) / 255 - .5) * amp

def histo():
    w, h = W, H
    n = noise(w, h, 40, 1) * .7 + noise(w, h, 9, 1) * .5 + noise(w, h, 3, 1) * .25
    base = np.zeros((h, w, 3))
    pink = np.array([238, 176, 205]); mauve = np.array([205, 130, 175])
    t = (n - n.min()) / np.ptp(n)
    for c in range(3):
        base[..., c] = pink[c] * (1 - t) + mauve[c] * t
    img = Image.fromarray(base.astype("uint8"))
    big = img.resize((w * 2, h * 2), Image.BICUBIC)
    d = ImageDraw.Draw(big, "RGBA")
    # lumina (glands) with rings of nuclei
    glands = [(130, 120, 46), (330, 210, 58), (500, 100, 42), (90, 260, 34), (560, 270, 40)]
    for gx, gy, r in glands:
        rr = r * 2
        d.ellipse([gx * 2 - rr, gy * 2 - rr * .75, gx * 2 + rr, gy * 2 + rr * .75], fill=(250, 238, 245, 255))
        for k in range(int(r * .9)):
            a = random.random() * math.tau
            px, py = gx * 2 + math.cos(a) * (rr + 8), gy * 2 + math.sin(a) * (rr * .75 + 8)
            nr = random.uniform(9, 15)
            d.ellipse([px - nr, py - nr * .8, px + nr, py + nr * .8], fill=(88, 42, 128, 235))
    # scattered nuclei clusters
    for cx, cy, spread, cnt in [(220, 70, 60, 70), (420, 150, 70, 90), (60, 160, 50, 50), (280, 285, 60, 60), (590, 190, 40, 40)]:
        for _ in range(cnt):
            px, py = rng.normal(cx, spread) * 2, rng.normal(cy, spread * .8) * 2
            nr = random.uniform(8, 17)
            col = random.choice([(78, 36, 120, 240), (96, 48, 140, 240), (70, 30, 105, 240)])
            d.ellipse([px - nr, py - nr * random.uniform(.6, .95), px + nr, py + nr * random.uniform(.6, .95)], fill=col)
            d.ellipse([px - nr * .35, py - nr * .3, px + nr * .1, py + nr * .1], fill=(150, 100, 190, 120))
    big = big.filter(ImageFilter.GaussianBlur(1.6))
    img = big.resize((w, h), Image.LANCZOS)
    arr = np.asarray(img, dtype=float) + rng.normal(0, 3, (h, w, 3))
    return Image.fromarray(np.clip(arr, 0, 255).astype("uint8"))

def fundus():
    w, h = W, H
    R = 150
    cx, cy = w // 2, h // 2
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.hypot(xx - cx, yy - cy) / R
    base = np.zeros((h, w, 3))
    inner = np.array([226, 112, 52]); outer = np.array([120, 34, 14])
    t = np.clip(dist, 0, 1) ** 1.6
    for c in range(3):
        base[..., c] = inner[c] * (1 - t) + outer[c] * t
    nz = noise(w, h, 14, 1) * 26 + noise(w, h, 4, 1) * 10
    base += nz[..., None]
    big = Image.fromarray(np.clip(base, 0, 255).astype("uint8")).resize((w * 2, h * 2), Image.BICUBIC)
    d = ImageDraw.Draw(big, "RGBA")
    ox, oy = cx + 62, cy - 6
    # macula
    d.ellipse([(cx - 52) * 2 - 30, (cy + 8) * 2 - 24, (cx - 52) * 2 + 30, (cy + 8) * 2 + 24], fill=(120, 36, 14, 150))
    # vessels: random branching curves from the optic disc
    def vessel(x, y, ang, length, wd, depth):
        if depth == 0 or wd < 1.0:
            return
        pts = [(x, y)]
        for _ in range(int(length / 6)):
            ang += random.uniform(-.16, .16)
            x += math.cos(ang) * 6; y += math.sin(ang) * 6
            pts.append((x, y))
        for i in range(len(pts) - 1):
            ww = max(1, wd * (1 - i / len(pts) * .5))
            d.line([(pts[i][0] * 2, pts[i][1] * 2), (pts[i + 1][0] * 2, pts[i + 1][1] * 2)], fill=(104, 14, 12, 235), width=int(ww * 2))
        for _ in range(random.randint(1, 3)):
            k = random.randint(len(pts) // 3, len(pts) - 1)
            vessel(pts[k][0], pts[k][1], ang + random.uniform(-.9, .9), length * .62, wd * .62, depth - 1)
        vessel(x, y, ang + random.uniform(-.25, .25), length * .6, wd * .75, depth - 1)
    for a in (math.pi * 1.0, math.pi * 1.15, math.pi * .88, math.pi * 1.3, math.pi * .72, math.pi * 1.42, math.pi * .6):
        vessel(ox, oy, a + random.uniform(-.1, .1), 120, 5.0, 4)
    # optic disc
    for rr, col in ((30, (236, 170, 90, 255)), (22, (248, 208, 140, 255)), (10, (255, 236, 190, 255))):
        d.ellipse([ox * 2 - rr * 2, oy * 2 - rr * 2.1, ox * 2 + rr * 2, oy * 2 + rr * 2.1], fill=col)
    # a few bright exudates and dark microaneurysm dots (illustrative)
    for _ in range(14):
        a, r = random.random() * math.tau, random.random() * 100
        px, py = (cx - 30 + math.cos(a) * r) * 2, (cy + math.sin(a) * r * .8) * 2
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(250, 226, 150, 190))
    for _ in range(18):
        a, r = random.random() * math.tau, random.random() * 120
        px, py = (cx - 20 + math.cos(a) * r) * 2, (cy + math.sin(a) * r * .85) * 2
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(80, 8, 8, 220))
    big = big.filter(ImageFilter.GaussianBlur(2.0))
    img = big.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2))
    bg = Image.new("RGB", (w, h), (5, 9, 20))
    return Image.composite(img, bg, mask)

def b64(im, q=82):
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=q, optimize=True)
    return base64.b64encode(buf.getvalue()).decode()

def wrap(name, im, overlay, title, caption):
    body = (f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="12"/></clipPath></defs>'
            f'<g clip-path="url(#r)"><image width="{W}" height="{H}" href="data:image/jpeg;base64,{b64(im)}"/>{overlay}'
            f'<rect y="{H-30}" width="{W}" height="30" fill="#050914" opacity=".78"/>'
            f'<text x="16" y="{H-11}" fill="#A8B8CD" font-family="{FONT}" font-size="11.5">{caption}</text></g>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="#27384E"/>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)
    print(name, round(len(s) / 1024), "KB")

if __name__ == "__main__":
    scan = ('<rect x="0" width="2" height="{H}" fill="#38BDF8" opacity=".9"><animate attributeName="x" values="0;{W};0" dur="9s" repeatCount="indefinite"/></rect>'
            '<rect x="0" width="60" height="{H}" fill="url(#sg)" opacity=".18"><animate attributeName="x" values="-60;{Wm};-60" dur="9s" repeatCount="indefinite"/></rect>').format(H=H, W=W, Wm=W - 60)
    grad = '<defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="#38BDF8" stop-opacity="0"/><stop offset="1" stop-color="#38BDF8"/></linearGradient></defs>'
    box = ('<g fill="none" stroke="#38BDF8" stroke-width="2"><rect x="270" y="120" width="120" height="90" opacity="0">'
           '<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.3;.4;.85;1" dur="9s" repeatCount="indefinite"/></rect></g>'
           '<text x="270" y="112" fill="#38BDF8" font-family="' + FONT + '" font-size="11" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.3;.4;.85;1" dur="9s" repeatCount="indefinite"/>patch under analysis</text>')
    wrap("histopathology.svg", histo(), grad + scan + box, "Illustration of a stained histopathology tissue patch being scanned",
         "Illustration: procedurally generated, not patient data")
    wrap("retina.svg", fundus(), grad + scan, "Illustration of a retinal fundus image being scanned",
         "Illustration: procedurally generated, not patient data")
