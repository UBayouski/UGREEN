"""Generate the Devpost thumbnail (5:3, 1500x900) for the Homeproof Skill: a flat room scene with proof tags.

Usage:
  python tools/thumbnail.py                 -> docs/thumbnail.png (1500x900)
  python tools/thumbnail.py --hero OUT.png  -> same scene on a 3:2 canvas (1500x1000) for the gallery
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "thumbnail.png")
W = 1500
SCENE_H = 900  # the scene is drawn on a 1500x900 layer; a taller canvas pushes it down
BG = (18, 26, 36)
WALL = (28, 40, 54)
FLOOR = (38, 48, 60)
GREEN = (46, 204, 113)
AMBER = (241, 196, 15)
GREY = (130, 140, 150)
INK = (245, 247, 250)


def font(size, bold=False):
    for name in (["arialbd.ttf", "segoeuib.ttf"] if bold else ["arial.ttf", "segoeui.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def render(H, out):
    oy = H - SCENE_H
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # wall and floor
    FLOOR_Y = 660 + oy
    d.rectangle([0, 0, W, FLOOR_Y], fill=WALL)
    d.rectangle([0, FLOOR_Y, W, H], fill=FLOOR)
    d.line([(0, FLOOR_Y), (W, FLOOR_Y)], fill=(60, 72, 86), width=3)
    # soft vignette on the left for the title
    glow = Image.new("RGB", (W, H), WALL)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-300, -200, 700, 500], fill=(22, 32, 44))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img.paste(glow.crop((0, 0, 650, FLOOR_Y)), (0, 0))
    d = ImageDraw.Draw(img)

    # title (stays at the top on every canvas height)
    d.rectangle([70, 80, 84, 230], fill=GREEN)
    d.text((110, 62), "Homeproof", fill=INK, font=font(104, bold=True))
    d.text((114, 182), "Your home, proven.", fill=GREEN, font=font(40))

    # ---------- scene (drawn on its own layer, then placed oy pixels down) ----------
    layer = Image.new("RGBA", (W, SCENE_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    # plant (left)
    d.rectangle([150, 560, 230, 660], fill=(120, 80, 60))
    d.polygon([(140, 560), (240, 560), (225, 600), (155, 600)], fill=(140, 95, 70))
    for cx, cy, rx, ry in [(190, 500, 40, 70), (150, 520, 35, 55), (230, 520, 35, 55), (190, 450, 28, 45)]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(52, 150, 95))

    # sofa
    SOFA = (72, 120, 160)
    SOFA_D = (58, 98, 132)
    d.rounded_rectangle([290, 440, 700, 560], radius=24, fill=SOFA_D)           # backrest
    d.rounded_rectangle([270, 540, 720, 640], radius=22, fill=SOFA)             # seat
    d.rounded_rectangle([250, 500, 310, 640], radius=22, fill=SOFA_D)           # left arm
    d.rounded_rectangle([680, 500, 740, 640], radius=22, fill=SOFA_D)           # right arm
    d.rounded_rectangle([330, 470, 490, 555], radius=16, fill=(86, 140, 184))   # cushions
    d.rounded_rectangle([505, 470, 665, 555], radius=16, fill=(86, 140, 184))
    d.rectangle([280, 640, 300, 660], fill=(40, 60, 80))
    d.rectangle([690, 640, 710, 660], fill=(40, 60, 80))

    # coffee table
    d.rounded_rectangle([370, 650, 620, 668], radius=6, fill=(150, 105, 70))
    d.rectangle([390, 668, 402, 730], fill=(120, 80, 55))
    d.rectangle([588, 668, 600, 730], fill=(120, 80, 55))

    # floor lamp
    d.rectangle([790, 330, 798, 660], fill=(170, 175, 180))
    d.ellipse([764, 648, 824, 668], fill=(150, 155, 160))
    d.polygon([(740, 330), (848, 330), (868, 420), (720, 420)], fill=(230, 200, 120))
    d.ellipse([734, 395, 854, 445], fill=(250, 225, 150))

    # TV on the wall
    d.rounded_rectangle([900, 260, 1280, 475], radius=10, fill=(12, 16, 22), outline=(70, 80, 90), width=3)
    for i in range(0, 350):
        t = i / 350
        d.line([(915 + i, 275), (915 + i, 460)], fill=(int(20 + 40 * t), int(90 + 60 * t), int(120 + 80 * t)))
    d.rectangle([1075, 475, 1105, 500], fill=(60, 70, 80))
    d.rectangle([1020, 500, 1160, 508], fill=(60, 70, 80))

    # bookshelf
    d.rectangle([1320, 300, 1460, 660], fill=(90, 62, 44))
    for y in (300, 390, 480, 570, 650):
        d.rectangle([1320, y, 1460, y + 10], fill=(120, 84, 60))
    books = [(200, 70, 70), (70, 150, 200), (240, 190, 70), (120, 190, 110), (220, 120, 170), (90, 90, 200)]
    for shelf_y in (310, 400, 490, 580):
        x = 1330
        for i, c in enumerate(books):
            hgt = 60 + (i * 7) % 18
            wdt = 16 + (i * 5) % 10
            d.rectangle([x, shelf_y + 80 - hgt, x + wdt, shelf_y + 80], fill=c)
            x += wdt + 4
            if x > 1445:
                break

    # ---------- proof tags ----------
    def tag(x, y, text, kind, anchor):
        f = font(30, bold=True)
        tw = d.textlength(text, font=f)
        w = int(tw) + 90
        d.line([anchor, (x + w // 2, y + 52)], fill=(90, 100, 110), width=2)
        d.rounded_rectangle([x, y, x + w, y + 52], radius=26, fill=(236, 240, 244))
        cx, cy = x + 28, y + 26
        if kind == "ok":
            d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=GREEN)
            d.line([(cx - 8, cy), (cx - 2, cy + 7), (cx + 9, cy - 7)], fill=INK, width=4)
        elif kind == "maybe":
            d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=AMBER)
            d.text((cx - 8, cy - 20), "~", fill=(40, 40, 40), font=font(32, bold=True))
        else:
            d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=GREY)
            d.line([(cx - 8, cy), (cx + 8, cy)], fill=INK, width=4)
        d.text((x + 56, y + 8), text, fill=(30, 36, 44), font=f)

    tag(1030, 185, "$899  · receipt", "ok", (1090, 262))
    tag(300, 370, "$599  · receipt", "maybe", (480, 445))
    tag(560, 712, "est. $120", "no", (560, 668))
    tag(990, 560, "$429  · receipt", "ok", (1330, 600))
    tag(560, 290, "$1,395  · warranty", "ok", (780, 335))

    img.paste(layer, (0, oy), layer)
    d = ImageDraw.Draw(img)

    # footer
    footer = "Uliya Skill  ·  UGREEN AI NAS  ·  Local AI"
    d.text((W - 50 - d.textlength(footer, font=font(26)), H - 60), footer, fill=(120, 130, 140), font=font(26))

    img.save(out)
    print("wrote", out)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--hero":
        render(1000, sys.argv[2])
    else:
        render(SCENE_H, OUT)
