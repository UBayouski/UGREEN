"""Export the promo end card as separate full-frame layers for the animated closer.

Each layer is a full-frame PNG drawn as tools/overlays.py draws the end card, at 2x (3840x2160) so the closer
renders sharp in 4K. anim.html shows them at 1920x1080 CSS pixels, so a 1080p render is downsampled, and its last
frame matches overlays/end-card-full.png (the overlay variant matches end-card-overlay.png).
Output: docs/video/opener-closer/animated/layers/
Run:  python tools/closer_layers.py
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = os.path.join(ROOT, "docs", "video", "refs")
OUT = os.path.join(ROOT, "docs", "video", "opener-closer", "animated", "layers")
os.makedirs(OUT, exist_ok=True)

K = 2  # layer scale: 2 = 3840x2160
W, H = 1920 * K, 1080 * K
GREEN = (46, 204, 113)
INK = (245, 247, 250)
MUTED = (175, 185, 195)
SAFE = 96
X = (SAFE + 40) * K
END_LINES = ["Photos and receipts on your UGREEN AI NAS", "become an inventory, a claim pack and a",
             "warranty tracker. Privately, at home."]


def font(size, bold=False):
    for name in (["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]):
        try:
            return ImageFont.truetype(name, size * K)
        except OSError:
            continue
    return ImageFont.load_default()


def layer(name, draw):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw(img, ImageDraw.Draw(img))
    img.save(os.path.join(OUT, name))
    print("  " + name)


# Text layers (same coordinates as end_text() in tools/overlays.py)
layer("bar.png", lambda i, d: d.rectangle([X - 34 * K, 330 * K, X - 22 * K, 520 * K], fill=GREEN))
layer("title.png", lambda i, d: d.text((X, 300 * K), "Homeproof", fill=INK, font=font(132, bold=True)))
layer("tagline.png", lambda i, d: d.text((X + 6 * K, 470 * K), "Your home, proven.", fill=INK, font=font(56)))


def body(i, d):
    for n, line in enumerate(END_LINES):
        d.text((X + 6 * K, (580 + 46 * n) * K), line, fill=MUTED, font=font(32))


layer("body.png", body)


def byline(i, d):
    d.text((X + 6 * K, 780 * K), "A Uliya Skill for UGREEN AI NAS", fill=GREEN, font=font(34, bold=True))
    d.text((X + 6 * K, 830 * K), "Built for the UGREEN Hackathon 2026", fill=MUTED, font=font(28))


layer("byline.png", byline)

# Overlay scrim (left-to-right dark gradient, as in end-card-overlay.png)
grad = Image.new("L", (W, 1))
for x in range(W):
    grad.putpixel((x, 0), max(0, 235 - int(235 * x / (W * 0.62))))
shade = Image.new("RGBA", (W, H), (8, 12, 18, 255))
shade.putalpha(grad.resize((W, H)))
shade.save(os.path.join(OUT, "scrim.png"))
print("  scrim.png")

# Opaque backdrop: dark fill, green glow, floor shadow
bg = Image.new("RGBA", (W, H), (10, 15, 22, 255))
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse([v * K for v in (1020, 220, 1900, 900)], fill=(46, 204, 113, 60))
bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(140 * K)))
floor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(floor).ellipse([v * K for v in (960, 800, 1900, 880)], fill=(0, 0, 0, 200))
bg.alpha_composite(floor.filter(ImageFilter.GaussianBlur(24 * K)))
bg.convert("RGB").save(os.path.join(OUT, "bg.png"))
print("  bg.png")

# NAS cut out of the white-background press shot, placed where the static card has it
nas = Image.open(os.path.join(REFS, "01-idx6011-pro-front.jpg")).convert("RGB")
lum = nas.convert("L")
alpha = lum.point(lambda v: 0 if v >= 250 else (255 if v <= 236 else int((250 - v) * 255 / 14)))
nas = nas.convert("RGBA")
ah, lp = alpha.load(), lum.load()
for yy in range(int(nas.height * 0.84), nas.height):
    for xx in range(nas.width):
        if lp[xx, yy] > 150:
            ah[xx, yy] = 0
for yy in range(int(nas.height * 0.62), nas.height):
    for xx in range(int(nas.width * 0.9), nas.width):
        if lp[xx, yy] > 175:
            ah[xx, yy] = 0
nas.putalpha(alpha.filter(ImageFilter.GaussianBlur(1)))
nw = 980 * K  # the press shot is 1000 px wide, so at K=2 it is upscaled
nas = nas.resize((nw, int(nas.height * nw / nas.width)), Image.LANCZOS)
frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
frame.alpha_composite(nas, (W - nw - 40 * K, 840 * K - nas.height))
frame.save(os.path.join(OUT, "nas.png"))
print("  nas.png")
