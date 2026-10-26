"""Generate the Devpost gallery images (3:2, 1500x1000) for Homeproof into docs/gallery/."""
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "gallery")
os.makedirs(OUT, exist_ok=True)
W, H = 1500, 1000
BG = (18, 26, 36)
PANEL = (28, 40, 54)
PANEL2 = (36, 50, 66)
GREEN = (46, 204, 113)
AMBER = (241, 196, 15)
GREY = (130, 140, 150)
INK = (245, 247, 250)
MUTED = (160, 170, 180)
BLUE = (86, 140, 184)


def font(size, bold=False):
    for name in (["arialbd.ttf", "segoeuib.ttf"] if bold else ["arial.ttf", "segoeui.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def canvas(title, subtitle):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([70, 60, 82, 150], fill=GREEN)
    d.text((104, 52), title, fill=INK, font=font(60, bold=True))
    d.text((106, 122), subtitle, fill=MUTED, font=font(28))
    d.text((70, H - 50), "Homeproof  ·  Uliya Skill for UGREEN AI NAS  ·  illustration, not a NAS screenshot",
           fill=(110, 120, 130), font=font(22))
    return img, d


def box(d, x, y, w, h, title, lines, color=PANEL, accent=None, tf=30, lf=24):
    d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=color, outline=(60, 75, 90), width=2)
    if accent:
        d.rounded_rectangle([x, y, x + 10, y + h], radius=5, fill=accent)
    d.text((x + 26, y + 18), title, fill=INK, font=font(tf, bold=True))
    yy = y + 18 + tf + 14
    for line in lines:
        d.text((x + 26, yy), line, fill=MUTED, font=font(lf))
        yy += lf + 10


def arrow(d, p1, p2, color=(120, 135, 150)):
    d.line([p1, p2], fill=color, width=4)
    x, y = p2
    dx, dy = x - p1[0], y - p1[1]
    n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    d.polygon([(x, y), (x - 18 * ux + 9 * px, y - 18 * uy + 9 * py), (x - 18 * ux - 9 * px, y - 18 * uy - 9 * py)], fill=color)


# ---------- 1. hero (letterboxed thumbnail) ----------
subprocess.run([sys.executable, os.path.join(ROOT, "tools", "thumbnail.py")], check=True, capture_output=True)
thumb = Image.open(os.path.join(ROOT, "docs", "thumbnail.png"))
hero = Image.new("RGB", (W, H), (38, 48, 60))
hero.paste(thumb, (0, 0))
hero.save(os.path.join(OUT, "01-hero.png"))

# ---------- 2. workflow ----------
img, d = canvas("How Homeproof works", "Twelve orchestration steps, four NAS experts, two user checkpoints, one approval gate")
lanes = [("You", 70), ("Uliya (parent Skill)", 430), ("NAS experts", 790), ("Result", 1150)]
for name, x in lanes:
    d.text((x, 190), name.upper(), fill=GREEN, font=font(22, bold=True))
    d.line([(x, 222), (x + 280, 222)], fill=(60, 75, 90), width=2)

box(d, 70, 250, 280, 120, "Point to folders", ["room photos", "receipts + warranties"], accent=BLUE)
box(d, 430, 250, 280, 120, "1–2  List photos", ["per room; detect", "an earlier inventory"], accent=GREEN)
box(d, 790, 250, 280, 120, "file-agent", ["ls / find", "read only"], color=PANEL2)
arrow(d, (350, 310), (430, 310)); arrow(d, (710, 310), (790, 310))

box(d, 430, 400, 280, 120, "3–4  See + read", ["items per photo", "serials from labels"], accent=GREEN)
box(d, 790, 400, 280, 120, "photo-agent", ["vision-vlm", "vision-ocr"], color=PANEL2)
arrow(d, (570, 370), (570, 400)); arrow(d, (710, 460), (790, 460))

box(d, 70, 550, 280, 120, "Review list", ["drop wrong items,", "add missed ones"], accent=AMBER)
arrow(d, (430, 520), (350, 600))

box(d, 430, 550, 280, 120, "6–7  Find proof", ["receipts, invoices,", "warranty documents"], accent=GREEN)
box(d, 790, 550, 280, 120, "document-agent", ["extract (receipt /", "invoice schema)"], color=PANEL2)
arrow(d, (350, 610), (430, 610)); arrow(d, (710, 610), (790, 610))

box(d, 430, 700, 280, 120, "8  Match + value", ["confirmed / probable /", "none; warranty expiry"], accent=GREEN)
arrow(d, (570, 670), (570, 700))
box(d, 70, 700, 280, 120, "Confirm + approve", ["probable matches,", "then the save"], accent=AMBER)
arrow(d, (430, 760), (350, 760))

box(d, 790, 700, 280, 120, "knowledge-agent", ["save-text (4 files)", "file-agent: tag proof"], color=PANEL2)
arrow(d, (710, 760), (790, 760))
box(d, 1150, 250, 280, 570, "Saved on the NAS", ["Home-Inventory.md", "Claim-Pack.md", "Warranty-Tracker.md", "Home-Inventory.csv", "", "+ report:", "  items without proof", "  warranties ending", "  off-site reminder"], accent=GREEN)
arrow(d, (1070, 760), (1150, 760))
d.text((70, 870), "Originals are never moved or modified.  Every write waits for platform approval.  Nothing leaves the NAS.",
       fill=MUTED, font=font(24))
img.save(os.path.join(OUT, "02-workflow.png"))

# ---------- 3. capability map ----------
img, d = canvas("Built on real UGOS capabilities", "Every step maps to a published CLI action in the capability catalog, delegated to its registered expert")
rows = [
    ("Step", "What happens", "CLI → action", "Expert"),
    ("1, 2, 6", "List room photos, find receipts, read an earlier inventory", "ug-filesystem → ls, find, cat", "file-agent"),
    ("3", "Detect insurable items in each photo", "ug-photo → vision-vlm", "photo-agent"),
    ("4, 7", "Read serial plates and photographed receipts", "ug-photo → vision-ocr", "photo-agent"),
    ("7", "Extract vendor, price, date, warranty from PDFs", "ug-document → extract", "document-agent"),
    ("10", "Create the Inventory folder (approval)", "ug-filesystem → mkdir", "file-agent"),
    ("10", "Save inventory, claim pack, tracker, CSV (approval)", "ug-knowledge → save-text", "knowledge-agent"),
    ("11", "Tag matched documents \"Proof of purchase\" (approval)", "ug-filemgr → tag-add-file", "file-agent"),
]
cols = [70, 190, 800, 1200]
y = 200
for i, r in enumerate(rows):
    if i == 0:
        for c, t in zip(cols, r):
            d.text((c, y), t.upper(), fill=GREEN, font=font(22, bold=True))
        y += 44
        d.line([(70, y - 8), (1430, y - 8)], fill=(60, 75, 90), width=2)
        continue
    if i % 2 == 0:
        d.rectangle([60, y - 10, 1440, y + 62], fill=PANEL)
    d.text((cols[0], y + 8), r[0], fill=INK, font=font(26, bold=True))
    d.text((cols[1], y + 8), r[1], fill=INK, font=font(24))
    d.text((cols[2], y + 8), r[2], fill=AMBER, font=font(24))
    d.text((cols[3], y + 8), r[3], fill=MUTED, font=font(24))
    y += 76
d.text((70, 850), "Markdown-only package: SKILL.md + two references.  No scripts, binaries, or network.  Official static checker: 0 errors, 0 warnings.",
       fill=MUTED, font=font(22))
img.save(os.path.join(OUT, "03-capabilities.png"))

# ---------- 4. sample output ----------
img, d = canvas("What you get", "Illustrative Home-Inventory.md from the test household; estimates are labeled unverified")
d.rounded_rectangle([70, 190, 1430, 900], radius=18, fill=(236, 240, 244))
d.text((100, 212), "Home Inventory", fill=(30, 36, 44), font=font(40, bold=True))
d.text((100, 262), "Rooms: 3  ·  Items: 11  ·  Proof: confirmed 7 · probable 2 · none 2  ·  Documented: $7,697  ·  Estimates (unverified): $260",
       fill=(90, 100, 110), font=font(22))
d.text((100, 312), "Living Room", fill=GREEN, font=font(30, bold=True))
hdr = ["Item", "Brand / Model", "Serial", "Qty", "Documented", "Estimate", "Proof"]
cx = [100, 370, 660, 880, 950, 1100, 1270]
y = 360
for c, t in zip(cx, hdr):
    d.text((c, y), t, fill=(90, 100, 110), font=font(22, bold=True))
d.line([(100, y + 34), (1400, y + 34)], fill=(200, 205, 210), width=2)
table = [
    ("55-inch QLED TV", "Vexa VX55Q8", "0CRM3HBT500214V", "1", "$899.00", "", "confirmed"),
    ("Soundbar", "Ambra Arc 2", "SN-7B2K9Q4W1", "1", "$449.00", "", "confirmed"),
    ("3-seat sofa", "Nordhem Lund", "—", "1", "$599.00", "", "probable"),
    ("Coffee table", "—", "—", "1", "—", "$120 est.", "none"),
    ("Bookshelf", "—", "—", "1", "—", "$140 est.", "none"),
]
y += 50
for r in table:
    for c, t in zip(cx, r):
        color = (30, 36, 44)
        if c == cx[-1]:
            color = GREEN if t == "confirmed" else (200, 150, 0) if t == "probable" else GREY
        d.text((c, y), t, fill=color, font=font(22, bold=(c == cx[-1])))
    y += 44
d.text((100, y + 30), "Kitchen  ·  Office  …", fill=GREEN, font=font(30, bold=True))
d.text((100, y + 90), "Items without proof of purchase", fill=(30, 36, 44), font=font(26, bold=True))
d.text((100, y + 128), "• Living Room: Coffee table  →  find receipt or photograph a label      • Living Room: Bookshelf  →  find receipt", fill=(60, 70, 80), font=font(22))
d.text((100, y + 190), "Also saved: Claim-Pack.md (photos + proof + value per item)  ·  Warranty-Tracker.md (expiring soonest first)  ·  Home-Inventory.csv",
       fill=(90, 100, 110), font=font(22))
img.save(os.path.join(OUT, "04-sample-output.png"))

print("wrote", OUT)
