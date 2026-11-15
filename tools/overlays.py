"""Generate the promo-video overlays (transparent PNGs, 1920x1080) and captions.srt into docs/video/overlays/.

The promo has no voice-over, so these carry the story: time tags, story captions, dialogue subtitles,
a chat panel, a claim-pack phone screen and the end card. Numbers come from the dry-run inventory CSV.
Run:  python tools/overlays.py
"""
import csv
import re
import os
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "video", "overlays")
REFS = os.path.join(ROOT, "docs", "video", "refs")
CSV = os.path.join(ROOT, "testkit", "household", "Inventory", "Home-Inventory.csv")
os.makedirs(OUT, exist_ok=True)

W, H = 1920, 1080
GREEN = (46, 204, 113)
INK = (245, 247, 250)
MUTED = (175, 185, 195)
PANEL = (18, 26, 36)
PAPER = (250, 250, 247)
PAPER_INK = (24, 30, 38)
PAPER_MUTED = (100, 110, 120)
SAFE = 96  # title-safe margin

_m = ImageDraw.Draw(Image.new("RGB", (8, 8)))
problems = []


def font(size, bold=False):
    for name in (["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def tw(s, f):
    return _m.textlength(s, font=f)


def check(s, f, limit, where):
    if tw(s, f) > limit:
        problems.append(f"{where}: {s!r} is {tw(s, f):.0f}px, limit {limit}px")


def blank():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def shadowed(img, box, radius, fill):
    """Rounded panel with a soft drop shadow, so it reads on any footage."""
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([box[0], box[1] + 8, box[2], box[3] + 8], radius, fill=(0, 0, 0, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(img).rounded_rectangle(box, radius, fill=fill)


def save(img, name):
    img.save(os.path.join(OUT, name))
    print("  " + name)


# ---------- data from the dry run ----------
with open(CSV, newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
ROOMS = len({r["room"] for r in rows})
with open(CSV.replace("Home-Inventory.csv", "Home-Inventory.md"), encoding="utf-8") as fh:
    _m_items = re.search(r"Items: (\d+)", fh.read())
ITEMS = int(_m_items.group(1)) if _m_items else len(rows)  # summary count, as shown in the inventory
SERIALS = sum(1 for r in rows if r["serial"].strip() not in ("", "—", "-"))
MATCHED = sum(1 for r in rows if r["proof_status"] == "confirmed")
LIVING = [r for r in rows if r["room"] == "Living Room" and r["proof_status"] == "confirmed"]


# ---------- building blocks ----------
def time_tag(label, name):
    img = blank()
    f = font(30, bold=True)
    w = tw(label, f)
    box = (SAFE, SAFE - 20, SAFE + 44 + w + 28, SAFE + 40)
    shadowed(img, box, 30, PANEL + (215,))
    d = ImageDraw.Draw(img)
    d.ellipse([box[0] + 22, box[1] + 22, box[0] + 38, box[1] + 38], fill=GREEN)
    d.text((box[0] + 52, box[1] + 10), label, fill=INK, font=f)
    save(img, name)


def caption(headline, sub, name):
    """Story caption, lower left, above the subtitle zone."""
    img = blank()
    fh, fs = font(58, bold=True), font(34)
    limit = W - 2 * SAFE - 60
    check(headline, fh, limit, name)
    for line in sub:
        check(line, fs, limit, name)
    width = max([tw(headline, fh)] + [tw(s, fs) for s in sub]) + 90
    top = H - 190 - 70 - 48 * len(sub)
    shadowed(img, (SAFE - 30, top - 28, SAFE - 30 + width, H - 175), 22, PANEL + (200,))
    d = ImageDraw.Draw(img)
    d.rectangle([SAFE - 4, top - 6, SAFE + 4, H - 200], fill=GREEN)
    d.text((SAFE + 30, top - 14), headline, fill=INK, font=fh)
    for i, line in enumerate(sub):
        d.text((SAFE + 32, top + 64 + 48 * i), line, fill=MUTED, font=fs)
    save(img, name)


def subtitle(speaker, lines, name):
    """Dialogue subtitle, bottom centre, with a small speaker tag."""
    img = blank()
    f, fs = font(44, bold=True), font(24, bold=True)
    for line in lines:
        check(line, f, W - 2 * SAFE - 80, name)
    width = max(tw(s, f) for s in lines) + 80
    height = 56 * len(lines) + 70
    x0, y1 = (W - width) // 2, H - 60
    y0 = y1 - height
    shadowed(img, (x0, y0, x0 + width, y1), 18, (0, 0, 0, 175))
    d = ImageDraw.Draw(img)
    d.text((x0 + 40, y0 + 16), speaker.upper(), fill=GREEN, font=fs)
    for i, line in enumerate(lines):
        d.text(((W - tw(line, f)) // 2, y0 + 50 + 56 * i), line, fill=INK, font=f)
    save(img, name)


# ---------- 1. time tags ----------
print("Time tags")
time_tag("NOW", "tag-now.png")
time_tag("8 MONTHS EARLIER", "tag-8-months-earlier.png")
time_tag("WEEKS LATER", "tag-weeks-later.png")

# Concept chip, top centre (time tags sit top left, the chat and phone panels top right), rows 1-6.
img = blank()
label = "CONCEPT VIDEO  ·  AI-GENERATED FOOTAGE"
f = font(22, bold=True)
w = tw(label, f) + 48
x0 = (W - w) // 2
shadowed(img, (x0, SAFE - 20, x0 + w, SAFE + 22), 21, PANEL + (170,))
ImageDraw.Draw(img).text((x0 + 24, SAFE - 10), label, fill=MUTED, font=f)
save(img, "tag-concept.png")

# ---------- 2. dialogue subtitles ----------
print("Subtitles")
subtitle("Insurer (on the phone)",
         ["To open the claim, we'll need a list of everything", "damaged, with proof of purchase."],
         "sub-01-insurer-request.png")
subtitle("Homeowner", ["Build my home inventory."], "sub-03-build-inventory.png")
subtitle("Homeowner", ["Give me a second… sending it now."], "sub-04-sending.png")
subtitle("Insurer (on the phone)",
         ["Sofa, TV, soundbar… receipts, serial numbers.", "That's everything we need."],
         "sub-05-everything.png")

# ---------- 3. story captions ----------
print("Captions")
caption("Who has a list of everything they own?", ["With receipts? Almost nobody."], "cap-01-problem.png")
caption("Just snap your things.", ["Room photos and a few labels.", "Your phone backs them up to your own NAS."],
        "cap-02-snap.png")
caption("Ask once. AI on your NAS does the rest.",
        ["Suggests items, reads serial numbers,", "matches the receipts it finds. You review and approve."],
        "cap-03-ask-once.png")
caption("The claim pack was already there.", ["Items, photos and receipts, room by room."],
        "cap-04-already-there.png")
caption("Minutes, not weeks.", ["Nothing to dig up. Nothing uploaded to a cloud."], "cap-05-minutes.png")
caption("New sofa? Snap it.", ["It joins the inventory on the next run."], "cap-06-snap-new.png")

# ---------- 4. chat panel (clip 3) ----------
print("Chat panel")
img = blank()
px0, py0, px1, py1 = W - SAFE - 640, 110, W - SAFE, 110 + 540
shadowed(img, (px0, py0, px1, py1), 26, PANEL + (235,))
d = ImageDraw.Draw(img)
d.ellipse([px0 + 30, py0 + 30, px0 + 62, py0 + 62], fill=GREEN)
d.text((px0 + 78, py0 + 28), "Uliya", fill=INK, font=font(30, bold=True))
d.text((px0 + 180, py0 + 36), "on your UGREEN AI NAS", fill=MUTED, font=font(22))
ub = "Build my home inventory"
fu = font(28)
bw = tw(ub, fu) + 48
d.rounded_rectangle([px1 - 30 - bw, py0 + 96, px1 - 30, py0 + 156], 22, fill=(46, 120, 80))
d.text((px1 - 30 - bw + 24, py0 + 108), ub, fill=INK, font=fu)
steps = [
    f"Looked at photos from {ROOMS} rooms",
    f"Found {ITEMS} items worth listing",
    f"Read {SERIALS} serial numbers from labels",
    f"Matched {MATCHED} items to receipts",
    "Waiting for your review",
]
fs = font(28)
for i, s in enumerate(steps):
    y = py0 + 190 + 58 * i
    last = i == len(steps) - 1
    color = (241, 196, 15) if last else GREEN
    d.ellipse([px0 + 36, y + 6, px0 + 60, y + 30], outline=color, width=3)
    if not last:
        d.line([px0 + 42, y + 18, px0 + 47, y + 24, px0 + 55, y + 11], fill=color, width=3)
    check(s, fs, px1 - px0 - 120, "chat step")
    d.text((px0 + 80, y), s, fill=INK if not last else (241, 196, 15), font=fs)
d.text((px0 + 36, py1 - 56), "Processed locally · nothing leaves your home", fill=MUTED, font=font(22))
save(img, "ui-03-chat.png")

# ---------- 5. claim-pack phone screen (clip 4) ----------
print("Phone screen")
PW, PH = 720, 1480
scr = Image.new("RGBA", (PW, PH), PAPER + (255,))
d = ImageDraw.Draw(scr)
d.text((48, 40), "9:41", fill=PAPER_INK, font=font(30, bold=True))
d.text((48, 120), "Insurance Claim Pack", fill=PAPER_INK, font=font(46, bold=True))
d.text((48, 184), "Home/Inventory · saved on your NAS", fill=PAPER_MUTED, font=font(26))
d.rectangle([48, 250, PW - 48, 252], fill=(220, 224, 228))
d.text((48, 276), "LIVING ROOM", fill=(30, 150, 85), font=font(28, bold=True))
y = 336
for r in LIVING:
    d.rounded_rectangle([48, y, PW - 48, y + 230], 20, fill=(255, 255, 255), outline=(225, 229, 233), width=2)
    d.rounded_rectangle([72, y + 26, 192, y + 146], 14, fill=(214, 220, 226))
    d.text((104, y + 66), "IMG", fill=(150, 160, 170), font=font(26, bold=True))
    name = r["item"].replace("3-seat sofa, mustard velvet", "Sofa, mustard velvet")
    check(name, font(32, bold=True), PW - 48 - 216 - 24, "phone item")
    d.text((216, y + 24), name, fill=PAPER_INK, font=font(32, bold=True))
    d.text((216, y + 70), f"{r['brand']} {r['model']}", fill=PAPER_MUTED, font=font(26))
    sn = r["serial"].strip()
    d.text((216, y + 108), f"S/N {sn}" if sn else "Receipt matched", fill=PAPER_MUTED, font=font(26))
    d.text((72, y + 172), f"{float(r['documented_value']):,.2f} {r['currency']}", fill=PAPER_INK, font=font(30, bold=True))
    badge = "Receipt on NAS"
    fb = font(24, bold=True)
    bw = tw(badge, fb) + 64
    d.rounded_rectangle([PW - 72 - bw, y + 166, PW - 72, y + 212], 23, fill=(225, 245, 233))
    d.ellipse([PW - 72 - bw + 16, y + 180, PW - 72 - bw + 34, y + 198], fill=(30, 150, 85))
    d.text((PW - 72 - bw + 46, y + 174), badge, fill=(30, 120, 70), font=fb)
    y += 256
d.text((48, y + 10), f"+ {ITEMS - len(LIVING)} more items in {ROOMS} rooms", fill=PAPER_MUTED, font=font(26))
d.rounded_rectangle([48, PH - 170, PW - 48, PH - 70], 50, fill=(30, 150, 85))
f = font(36, bold=True)
d.text(((PW - tw("Share claim pack", f)) // 2, PH - 144), "Share claim pack", fill=(255, 255, 255), font=f)
mask = Image.new("L", (PW, PH), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, PW - 1, PH - 1], 64, fill=255)
scr.putalpha(mask)
save(scr, "ui-04-phone-screen.png")

# Fallback: the same screen in a phone frame on the right of a 16:9 overlay.
img = blank()
scale = 0.47
ph = scr.resize((int(PW * scale), int(PH * scale)), Image.LANCZOS)
fx, fy = W - SAFE - ph.width - 24, 90
shadowed(img, (fx - 18, fy - 18, fx + ph.width + 18, fy + ph.height + 18), 52, (20, 20, 22, 255))
img.alpha_composite(ph, (fx, fy))
save(img, "ui-04-phone-in-frame.png")

# ---------- 6. end card ----------
print("End card")


END_LINES = ["Photos and receipts on your UGREEN AI NAS", "become an inventory, a claim pack and a", "warranty tracker. Privately, at home."]


def end_text(img):
    d = ImageDraw.Draw(img)
    x = SAFE + 40
    d.rectangle([x - 34, 330, x - 22, 520], fill=GREEN)
    d.text((x, 300), "Homeproof", fill=INK, font=font(132, bold=True))
    d.text((x + 6, 470), "Your home, proven.", fill=INK, font=font(56))
    for i, line in enumerate(END_LINES):
        check(line, font(32), 800, "end card")
        d.text((x + 6, 580 + 46 * i), line, fill=MUTED, font=font(32))
    d.text((x + 6, 760 + 20), "A Uliya Skill for UGREEN AI NAS", fill=GREEN, font=font(34, bold=True))
    d.text((x + 6, 810 + 20), "Built for the UGREEN Hackathon 2026", fill=MUTED, font=font(28))


img = blank()
grad = Image.new("L", (W, 1))
for x in range(W):
    grad.putpixel((x, 0), max(0, 235 - int(235 * x / (W * 0.62))))
shade = Image.new("RGBA", (W, H), (8, 12, 18, 255))
shade.putalpha(grad.resize((W, H)))
img.alpha_composite(shade)
end_text(img)
save(img, "end-card-overlay.png")

# Product cut out of the white-background press shot, on a dark backdrop with a soft green glow.
nas = Image.open(os.path.join(REFS, "01-idx6011-pro-front.jpg")).convert("RGB")
lum = nas.convert("L")
alpha = lum.point(lambda v: 0 if v >= 250 else (255 if v <= 236 else int((250 - v) * 255 / 14)))
nas = nas.convert("RGBA")
# The press shot has a light-grey floor shadow under the base; drop light pixels in the bottom band.
ah = alpha.load()
lp = lum.load()
for yy in range(int(nas.height * 0.84), nas.height):
    for xx in range(nas.width):
        if lp[xx, yy] > 150:
            ah[xx, yy] = 0
for yy in range(int(nas.height * 0.62), nas.height):  # shadow also trails off the right-hand corner
    for xx in range(int(nas.width * 0.9), nas.width):
        if lp[xx, yy] > 175:
            ah[xx, yy] = 0
nas.putalpha(alpha.filter(ImageFilter.GaussianBlur(1)))
nw = 980
nas = nas.resize((nw, int(nas.height * nw / nas.width)), Image.LANCZOS)
full = Image.new("RGBA", (W, H), (10, 15, 22, 255))
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse([1020, 220, 1900, 900], fill=(46, 204, 113, 60))
full.alpha_composite(glow.filter(ImageFilter.GaussianBlur(140)))
floor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(floor).ellipse([960, 800, 1900, 880], fill=(0, 0, 0, 200))
full.alpha_composite(floor.filter(ImageFilter.GaussianBlur(24)))
full.alpha_composite(nas, (W - nw - 40, 840 - nas.height))
end_text(full)
full.convert("RGB").save(os.path.join(OUT, "end-card-full.png"))
print("  end-card-full.png")

# ---------- 7. subtitles file ----------
SRT = [  # same timing as the overlay map in docs/video/promo-script.md
    ("00:00:05,000", "00:00:09,600", "INSURER (phone): To open the claim, we'll need a list\nof everything damaged, with proof of purchase."),
    ("00:00:21,400", "00:00:23,800", "HOMEOWNER: Build my home inventory."),
    ("00:00:31,400", "00:00:33,800", "HOMEOWNER: Give me a second… sending it now."),
    ("00:00:42,400", "00:00:47,200", "INSURER (phone): Sofa, TV, soundbar… receipts, serial numbers.\nThat's everything we need."),
]
with open(os.path.join(OUT, "captions.srt"), "w", encoding="utf-8") as fh:
    for i, (a, b, t) in enumerate(SRT, 1):
        fh.write(f"{i}\n{a} --> {b}\n{t}\n\n")
print("  captions.srt")

if problems:
    print("\nText overflow:\n  " + "\n  ".join(problems))
    sys.exit(1)
print(f"\nDone: {ROOMS} rooms, {ITEMS} items, {SERIALS} serials, {MATCHED} matched.")
