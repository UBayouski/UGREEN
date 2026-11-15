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
LINE = (60, 75, 90)

_measure = ImageDraw.Draw(Image.new("RGB", (8, 8)))
overflows = []


def font(size, bold=False):
    for name in (["arialbd.ttf", "segoeuib.ttf"] if bold else ["arial.ttf", "segoeui.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def fit(s, f, max_w, where):
    """Record any text that would run past the space reserved for it."""
    w = _measure.textlength(s, font=f)
    if w > max_w:
        overflows.append(f"{where}: {s!r} is {w:.0f}px, limit {max_w}px")
    return w


def text(d, xy, s, fill, f, max_w=None, where=""):
    if max_w is not None:
        fit(s, f, max_w, where or s)
    d.text(xy, s, fill=fill, font=f)


def canvas(title, subtitle):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([70, 60, 82, 150], fill=GREEN)
    text(d, (104, 52), title, INK, font(60, bold=True), W - 104 - 50, "title")
    text(d, (106, 122), subtitle, MUTED, font(28), W - 106 - 50, "subtitle")
    text(d, (70, H - 50), "Homeproof  ·  Uliya Skill for UGREEN AI NAS  ·  illustration, not a NAS screenshot",
         (110, 120, 130), font(22))
    return img, d


# Workflow boxes: 300 wide, 110 high, 26 px inner padding, title 26 px, two 22 px lines.
BOX_W, BOX_H, PAD = 300, 110, 26


def box(d, x, y, title, lines, color=PANEL, accent=None, w=BOX_W, h=BOX_H, tf=26, lf=22):
    d.rounded_rectangle([x, y, x + w, y + h], radius=16, fill=color, outline=LINE, width=2)
    if accent:
        d.rounded_rectangle([x, y, x + 10, y + h], radius=5, fill=accent)
    inner = w - 2 * PAD
    text(d, (x + PAD, y + 12), title, INK, font(tf, bold=True), inner, f"box {title!r} title")
    yy = y + 12 + tf + 8
    for line in lines:
        text(d, (x + PAD, yy), line, MUTED, font(lf), inner, f"box {title!r} line")
        yy += lf + 6
    bottom = (yy - 6) if lines else (y + 12 + tf)
    assert bottom + 4 <= y + h, f"box {title!r} text runs past its bottom edge"


def arrow(d, p1, p2, color=(120, 135, 150), head=16):
    d.line([p1, p2], fill=color, width=4)
    x, y = p2
    dx, dy = x - p1[0], y - p1[1]
    n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    hw = head / 2
    d.polygon([(x, y), (x - head * ux + hw * px, y - head * uy + hw * py),
               (x - head * ux - hw * px, y - head * uy - hw * py)], fill=color)


# ---------- 1. hero (same scene as the thumbnail, rendered natively at 3:2) ----------
subprocess.run([sys.executable, os.path.join(ROOT, "tools", "thumbnail.py")], check=True, capture_output=True)
subprocess.run([sys.executable, os.path.join(ROOT, "tools", "thumbnail.py"), "--hero", os.path.join(OUT, "01-hero.png")],
               check=True, capture_output=True)

# ---------- 2. workflow ----------
img, d = canvas("How Homeproof works",
                "Twelve steps, four NAS experts, three user checkpoints, every write behind platform approval")
LX = {"you": 70, "uliya": 430, "exp": 790, "res": 1150}          # lane x; 300 wide, 60 px gutters
for name, x in [("You", LX["you"]), ("Uliya (parent Skill)", LX["uliya"]), ("NAS experts", LX["exp"]), ("Result", LX["res"])]:
    text(d, (x, 178), name.upper(), GREEN, font(22, bold=True))
    d.line([(x, 208), (x + BOX_W, 208)], fill=LINE, width=2)
R = [222, 358, 494, 630, 766]                                     # row tops; 110 high, 26 px gaps


def mid(r):
    return R[r] + BOX_H // 2


GAP_HEAD = 12                                                     # arrow head for the short vertical hops

# row 1
box(d, LX["you"], R[0], "Point to folders", ["room photos,", "receipts + warranties"], accent=BLUE)
box(d, LX["uliya"], R[0], "1–2  List photos", ["per room; detect", "an earlier inventory"], accent=GREEN)
box(d, LX["exp"], R[0], "file-agent", ["ls / find / cat", "read only"], color=PANEL2)
arrow(d, (LX["you"] + BOX_W, mid(0)), (LX["uliya"], mid(0)))
arrow(d, (LX["uliya"] + BOX_W, mid(0)), (LX["exp"], mid(0)))
# row 2
box(d, LX["uliya"], R[1], "3–4  See + read", ["items per photo,", "serials from labels"], accent=GREEN)
box(d, LX["exp"], R[1], "photo-agent", ["vision-vlm", "vision-ocr"], color=PANEL2)
arrow(d, (LX["uliya"] + 150, R[0] + BOX_H), (LX["uliya"] + 150, R[1]), head=GAP_HEAD)
arrow(d, (LX["uliya"] + BOX_W, mid(1)), (LX["exp"], mid(1)))
# row 3
box(d, LX["you"], R[2], "5  Review list", ["drop wrong items,", "add missed ones"], accent=AMBER)
box(d, LX["uliya"], R[2], "6–7  Find proof", ["receipts, invoices,", "warranty documents"], accent=GREEN)
box(d, LX["exp"], R[2], "document-agent", ["extract (receipt /", "invoice schema)"], color=PANEL2)
arrow(d, (LX["uliya"], R[1] + BOX_H - 20), (LX["you"] + BOX_W, R[2] + 30))   # 3–4 hands the candidate list to you
arrow(d, (LX["you"] + BOX_W, mid(2)), (LX["uliya"], mid(2)))
arrow(d, (LX["uliya"] + BOX_W, mid(2)), (LX["exp"], mid(2)))
# row 4 (step 8 is parent-only: no NAS call)
box(d, LX["you"], R[3], "Confirm matches", ["probable matches,", "receipts without photo"], accent=AMBER)
box(d, LX["uliya"], R[3], "8  Match + value", ["confirmed / probable /", "none; warranty expiry"], accent=GREEN)
text(d, (LX["exp"] + PAD, R[3] + 30), "no NAS call:", (110, 120, 130), font(22))
text(d, (LX["exp"] + PAD, R[3] + 58), "matching-rules.md", (110, 120, 130), font(22))
arrow(d, (LX["uliya"] + 150, R[2] + BOX_H), (LX["uliya"] + 150, R[3]), head=GAP_HEAD)
arrow(d, (LX["uliya"], mid(3)), (LX["you"] + BOX_W, mid(3)))
# row 5
box(d, LX["you"], R[4], "9  Approve preview", ["see the 4 drafted files,", "say yes to save"], accent=AMBER)
box(d, LX["uliya"], R[4], "10–11  Save + tag", ["4 files via save-text,", "tag proof (optional)"], accent=GREEN)
box(d, LX["exp"], R[4], "knowledge-agent", ["save-text (4 files)"], color=PANEL2, h=72, tf=24)
# one-line box for the optional tagging expert
tb = R[4] + 80
d.rounded_rectangle([LX["exp"], tb, LX["exp"] + BOX_W, tb + 30], radius=12, fill=PANEL2, outline=LINE, width=2)
text(d, (LX["exp"] + PAD, tb + 4), "file-agent", INK, font(20, bold=True))
text(d, (LX["exp"] + PAD + 110, tb + 4), "tag-add-file", MUTED, font(20), BOX_W - PAD - 110 - PAD, "tag box")
arrow(d, (LX["you"] + 150, R[3] + BOX_H), (LX["you"] + 150, R[4]), head=GAP_HEAD)
arrow(d, (LX["you"] + BOX_W, mid(4)), (LX["uliya"], mid(4)))
arrow(d, (LX["uliya"] + BOX_W, mid(4)), (LX["exp"], mid(4)))
# result
box(d, LX["res"], R[0], "12  Report + files",
    ["Home-Inventory.md", "Claim-Pack.md", "Warranty-Tracker.md", "Home-Inventory.csv", "",
     "the report lists:", "  items without proof", "  receipts without photo", "  warranties ending soon", "  off-site copy reminder"],
    accent=GREEN, h=R[4] + BOX_H - R[0])
arrow(d, (LX["exp"] + BOX_W, mid(4)), (LX["res"], mid(4)))
text(d, (70, 898), "Originals are never moved or modified.  Every write waits for platform approval.  Nothing leaves the NAS.",
     MUTED, font(24), W - 120, "workflow note")
img.save(os.path.join(OUT, "02-workflow.png"))

# ---------- 3. capability map ----------
img, d = canvas("Built on real UGOS capabilities",
                "Every NAS call is a published CLI action from the capability catalog, run by its registered expert")
rows = [
    ("Step", "What happens", "CLI → action", "Expert"),
    ("1, 2, 6", "List room photos, find receipts, read an earlier inventory", "ug-filesystem → ls, find, cat", "file-agent"),
    ("3", "Detect insurable items in each photo", "ug-photo → vision-vlm", "photo-agent"),
    ("4, 7", "Read serial plates and photographed receipts", "ug-photo → vision-ocr", "photo-agent"),
    ("7", "Extract vendor, price, date, warranty from PDFs", "ug-document → extract", "document-agent"),
    ("10", "Create the Inventory folder (approval)", "ug-filesystem → mkdir", "file-agent"),
    ("10", "Save inventory, claim pack, tracker, CSV (approval)", "ug-knowledge → save-text", "knowledge-agent"),
    ("11", "Tag matched documents \"Proof of purchase\" (approval)", "ug-filemgr → tag-add-file", "file-agent"),
    ("5, 8, 9, 12", "User review, matching rules, document drafting, report", "no NAS call", "parent Skill only"),
]
cols = [70, 195, 810, 1200]
y = 200
for i, r in enumerate(rows):
    if i == 0:
        for c, t in zip(cols, r):
            text(d, (c, y), t.upper(), GREEN, font(22, bold=True))
        y += 44
        d.line([(70, y - 8), (1430, y - 8)], fill=LINE, width=2)
        continue
    if i % 2 == 0:
        d.rectangle([60, y - 10, 1440, y + 62], fill=PANEL)
    parent_only = r[2] == "no NAS call"
    text(d, (cols[0], y + 8), r[0], INK, font(24, bold=True), cols[1] - cols[0] - 12, "step")
    text(d, (cols[1], y + 8), r[1], INK, font(24), cols[2] - cols[1] - 24, "what happens")
    text(d, (cols[2], y + 8), r[2], MUTED if parent_only else AMBER, font(24), cols[3] - cols[2] - 24, "cli")
    text(d, (cols[3], y + 8), r[3], MUTED, font(24), 1430 - cols[3], "expert")
    y += 72
text(d, (70, 862), "Markdown only: SKILL.md + four references.  No scripts, binaries, or network.  Official static checker: 0 errors, 0 warnings.",
     MUTED, font(24), W - 120, "capability footer")
img.save(os.path.join(OUT, "03-capabilities.png"))

# ---------- 4. sample output ----------
img, d = canvas("What you get",
                "Illustrative Home-Inventory.md; the claim pack, warranty tracker and CSV are saved alongside")
CARD_B = 920
PAPER_INK = (30, 36, 44)
PAPER_MUTED = (90, 100, 110)
d.rounded_rectangle([70, 190, 1430, CARD_B], radius=18, fill=(236, 240, 244))

# rows: (item, brand/model, serial, documented, estimate, proof, source photo)
rooms = [
    ("Living Room", [
        ("55-inch QLED TV", "Vexa VX55Q8", "0CRM3HBT500214V", 899.00, None, "confirmed", "label-vexa-tv.png"),
        ("Floor lamp", "Halden Pillar", "—", 1395.00, None, "confirmed", "IMG_2293.JPG"),
        ("3-seat sofa", "Nordhem Lund", "—", 599.00, None, "probable", "IMG_2294.JPG"),
        ("Coffee table", "—", "—", None, 120, "none", "IMG_2292.JPG"),
        ("Bookshelf", "Nordhem Hylla", "—", 429.00, None, "confirmed", "IMG_2291.JPG"),
    ]),
    ("Kitchen", [
        ("Dishwasher", "Kessler KD-4H33", "FD 0412 00519", 679.00, None, "confirmed", "label-kessler.png"),
        ("Espresso machine", "—", "—", None, 400, "none", "IMG_2289.JPG"),
    ]),
    ("Office", [
        ("Laptop", "Lumen Nova 15", "7XK2P93", 2199.00, None, "confirmed", "label-lumen.png"),
        ("Gaming monitor", "—", "—", None, 350, "none", "IMG_2284.JPG"),
    ]),
]
all_rows = [r for _, rs in rooms for r in rs]
n = len(all_rows)
counts = {k: sum(1 for r in all_rows if r[5] == k) for k in ("confirmed", "probable", "none")}
documented = sum(r[3] for r in all_rows if r[3])
estimates = sum(r[4] for r in all_rows if r[4])
assert sum(counts.values()) == n

text(d, (100, 208), "Home Inventory", PAPER_INK, font(36, bold=True))
summary = (f"Rooms: {len(rooms)}  ·  Items: {n}  ·  Proof: confirmed {counts['confirmed']} · probable {counts['probable']} · none {counts['none']}"
           f"  ·  Documented: ${documented:,.0f}  ·  Estimates (unverified): ${estimates:,.0f}")
text(d, (100, 250), summary, PAPER_MUTED, font(22), 1300, "summary")

hdr = ["Item", "Brand / Model", "Serial", "Documented", "Estimate", "Proof", "Source photo"]
cx = [100, 300, 500, 730, 880, 1010, 1150]
limits = [cx[i + 1] - cx[i] - 14 for i in range(len(cx) - 1)] + [1400 - cx[-1]]
PROOF_COLOR = {"confirmed": GREEN, "probable": (200, 150, 0), "none": (100, 108, 116)}

y = 292
first = True
for room, rs in rooms:
    text(d, (100, y), room, GREEN, font(26, bold=True))
    y += 36
    if first:
        for c, t, lim in zip(cx, hdr, limits):
            text(d, (c, y), t, PAPER_MUTED, font(20, bold=True), lim, "column header")
        d.line([(100, y + 27), (1400, y + 27)], fill=(200, 205, 210), width=2)
        y += 34
        first = False
    for item, brand, serial, doc, est, proof, photo in rs:
        cells = [item, brand, serial, f"${doc:,.2f}" if doc else "—", f"${est} est." if est else "", proof, photo]
        for i, (c, t, lim) in enumerate(zip(cx, cells, limits)):
            color = PROOF_COLOR[t] if i == 5 else PAPER_INK
            text(d, (c, y), t, color, font(22, bold=(i == 5)), lim, f"row {item!r} col {hdr[i]}")
        y += 36
    y += 6

NOTES_Y = 790
assert y <= NOTES_Y - 10, f"table ran to {y}, into the notes at {NOTES_Y}"
text(d, (100, NOTES_Y), "Receipts without a matching item", PAPER_INK, font(22, bold=True))
text(d, (100, NOTES_Y + 28), "• Formwell Aero office chair (Studio Furnish, 2024-02-17)  →  photograph the chair or confirm it is gone",
     (60, 70, 80), font(22), 1300, "unmatched receipt")
text(d, (100, NOTES_Y + 60), "Items without proof of purchase", PAPER_INK, font(22, bold=True))
text(d, (100, NOTES_Y + 88), "• Coffee table  ·  Espresso machine  ·  Gaming monitor  →  find a receipt or photograph the serial plate",
     (60, 70, 80), font(22), 1300, "no proof")
img.save(os.path.join(OUT, "04-sample-output.png"))

if overflows:
    print("TEXT OVERFLOW:")
    for o in overflows:
        print("  " + o)
    sys.exit(1)
print("wrote", OUT)
