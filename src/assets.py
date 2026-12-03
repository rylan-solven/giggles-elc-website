"""Grade the centre's photos and export web sizes + logo files.

Run: python3 src/assets.py   (from the build folder)
Reads  ../../Photos/Originals (WhatsApp 3 Dec)/*.jpg and ../../Logos/giggles logo redraw.pdf (pre-rendered PNG)
Writes assets/img/*.webp, assets/img/og.jpg, assets/logo/*, ../../Photos/Graded/*.jpg
"""
import os, sys, subprocess
from PIL import Image, ImageOps, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CLIENT = os.path.dirname(os.path.dirname(ROOT))
ORIG = os.path.join(CLIENT, "Photos", "Originals (WhatsApp 3 Dec)")
GRADED = os.path.join(CLIENT, "Photos", "Graded (web)")
OUT = os.path.join(ROOT, "assets", "img")
LOGO_OUT = os.path.join(ROOT, "assets", "logo")
for d in (GRADED, OUT, LOGO_OUT):
    os.makedirs(d, exist_ok=True)

# name -> (source file, crop box as fractions (l,t,r,b) or None, web key)
PHOTOS = {
    "sandpit":     ("GIG-01-sandpit-toys.jpg", None),
    "home-corner": ("GIG-02-home-corner-kitchen.jpg", None),
    "yard-slide":  ("GIG-03-yard-blue-slide.jpg", None),
    "bubbles":     ("GIG-04-boy-bubbles.jpg", None),
    "reading-tent":("GIG-05-reading-tent-instagram.jpg", (0.0, 0.188, 1.0, 0.6085)),
    "nature-table":("GIG-06-nature-table-bugs.jpg", None),
    "sensory-tub": ("GIG-07-sensory-tub-diggers.jpg", None),
    "fort-climb":  ("GIG-08-fort-climbing-wall.jpg", None),
    "sorting":     ("GIG-09-kids-colour-sorting.jpg", None),
    "yard-wide":   ("GIG-10-yard-wide-sandpit.jpg", None),
    "fort-slides": ("GIG-11-fort-two-slides.jpg", None),
}

def curve_lut():
    # gentle film curve: lifted blacks, soft S, rolled-off highlights
    lut = []
    for i in range(256):
        x = i / 255
        y = 0.035 + 0.94 * x                      # lift blacks, pull whites a touch
        s = y + 0.10 * (y - 0.5) * (1 - abs(2 * y - 1))  # soft S
        lut.append(max(0, min(255, round(s * 255))))
    return lut

LUT = curve_lut()

def _tone(i):
    x = i / 255
    x = x + 0.22 * (1 - x) ** 3 * (1 - x)       # lift shadows (opens up the black fences)
    x = x ** 0.9                                  # brighten mids
    x = x + 0.16 * (x - 0.5) * (1 - abs(2 * x - 1))  # S-curve contrast
    return max(0, min(255, round(x * 255)))

TONE = [_tone(i) for i in range(256)]
VIB = [max(0, min(255, round(s * (1 + 0.42 * (1 - s / 255) + 0.12)))) for s in range(256)]

def grade(im):
    """Punchy, warm, bright 'sunny day' grade (Pillow only)."""
    im = ImageOps.exif_transpose(im).convert("RGB")
    r, g, b = im.split()
    r = r.point(lambda v: min(255, round(v * 1.035)))
    g = g.point(lambda v: min(255, round(v * 1.015)))
    b = b.point(lambda v: round(v * 0.945))
    im = Image.merge("RGB", (r, g, b)).point(TONE * 3)
    h, s_, v = im.convert("HSV").split()
    im = Image.merge("HSV", (h, s_.point(VIB), v)).convert("RGB")
    im = im.filter(ImageFilter.UnsharpMask(radius=24, percent=22, threshold=0))
    return im

def export(key, im):
    w, h = im.size
    for target in (640, 1200, 1920):
        if target > w and target != 640:
            continue
        t = min(target, w)
        r = im.resize((t, round(h * t / w)), Image.LANCZOS)
        r = r.filter(ImageFilter.UnsharpMask(radius=1.1, percent=60, threshold=2))
        r.save(os.path.join(OUT, f"{key}-{target}.webp"), "WEBP", quality=80, method=6)
    return w, h

sizes = {}
for key, (fname, crop) in PHOTOS.items():
    im = Image.open(os.path.join(ORIG, fname))
    im = ImageOps.exif_transpose(im)
    if crop:
        W, H = im.size
        im = im.crop((round(crop[0] * W), round(crop[1] * H), round(crop[2] * W), round(crop[3] * H)))
    im = grade(im)
    im.save(os.path.join(GRADED, fname.replace(".jpg", "-graded.jpg")), quality=90)
    sizes[key] = export(key, im)

# Open Graph image 1200x630 from the fort photo
og = grade(ImageOps.exif_transpose(Image.open(os.path.join(ORIG, PHOTOS["fort-slides"][0]))))
W, H = og.size
th = round(W * 630 / 1200)
top = round((H - th) * 0.55)
og.crop((0, top, W, top + th)).resize((1200, 630), Image.LANCZOS).save(os.path.join(OUT, "og.jpg"), quality=84)

# ---------------------------------------------------------------- logo
src = sys.argv[1] if len(sys.argv) > 1 else None
if src:
    im = Image.open(src).convert("RGB")
    px = im.load()
    W, H = im.size
    out = Image.new("RGBA", (W, H))
    op = out.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            d = max(255 - r, 255 - g, 255 - b)
            a = min(1.0, d / 150)
            if a <= 0.01:
                op[x, y] = (0, 0, 0, 0)
                continue
            c = tuple(max(0, min(255, round(255 - (255 - v) / a))) for v in (r, g, b))
            op[x, y] = c + (round(a * 255),)
    out = out.crop(out.getbbox())
    out.save(os.path.join(LOGO_OUT, "giggles-logo.png"))
    # dark-background version: near-black tagline turns cream
    dark = out.copy()
    dp = dark.load()
    for y in range(dark.size[1]):
        for x in range(dark.size[0]):
            r, g, b, a = dp[x, y]
            if a and max(r, g, b) < 90 and max(r, g, b) - min(r, g, b) < 30:
                dp[x, y] = (251, 246, 236, a)
    dark.save(os.path.join(LOGO_OUT, "giggles-logo-on-dark.png"))
    for name, img in (("giggles-logo", out), ("giggles-logo-on-dark", dark)):
        for w in (360, 720):
            img.resize((w, round(img.size[1] * w / img.size[0])), Image.LANCZOS).save(
                os.path.join(LOGO_OUT, f"{name}-{w}.webp"), "WEBP", quality=92, method=6)
            img.resize((w, round(img.size[1] * w / img.size[0])), Image.LANCZOS).save(
                os.path.join(LOGO_OUT, f"{name}-{w}.png"), optimize=True)
    # favicon: the "G" plus the sun, square
    bw, bh = out.size
    mark = out.crop((0, round(bh * 0.22), round(bw * 0.205), round(bh * 0.72)))
    mark = mark.crop(mark.getbbox())
    side = max(mark.size) + 40
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(mark, ((side - mark.size[0]) // 2, (side - mark.size[1]) // 2), mark)
    for s in (32, 180, 192, 512):
        bg = Image.new("RGBA", (s, s), (255, 255, 255, 255) if s >= 180 else (0, 0, 0, 0))
        m = sq.resize((round(s * 0.86), round(s * 0.86)), Image.LANCZOS)
        bg.paste(m, ((s - m.size[0]) // 2, (s - m.size[1]) // 2), m)
        bg.save(os.path.join(LOGO_OUT, f"icon-{s}.png"), optimize=True)

print({k: v for k, v in sizes.items()})
