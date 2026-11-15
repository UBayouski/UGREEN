"""Generate a fake household for dry-running the Homeproof Skill.

Creates:
  testkit/household/<Room>/        -> drop your own room photos here (JPG/PNG)
  testkit/household/<Room>/label-*.png  -> synthetic serial-plate close-ups (generated)
  testkit/documents/               -> receipt/invoice PDFs, one warranty certificate,
                                      one photographed receipt (PNG)
Run:  python testkit/generate.py      (needs: pip install pillow reportlab)
"""
import os
import random
import re
import sys
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.abspath(__file__))
HOUSE = os.path.join(ROOT, "household")
DOCS = os.path.join(ROOT, "documents")
random.seed(7)

ROOMS = ["Living Room", "Kitchen", "Office"]

# item, brand, model, serial, price, vendor, date, warranty, room, proof kind
ITEMS = [
    ("55-inch QLED TV", "Vexa", "VX55Q8", "0CRM3HBT500214V", 899.00, "TechMart", "2025-03-14", "24 months", "Living Room", "pdf"),
    ("Soundbar", "Ambra", "Arc 2", "SN-7B2K9Q4W1", 449.00, "TechMart", "2025-03-14", "24 months", "Living Room", "pdf"),
    ("3-seat sofa", "Nordhem", "Lund", "", 599.00, "Nordhem Store", "2024-11-02", "", "Living Room", "pdf"),
    ("Dishwasher", "Kessler", "KD-4H33", "FD 0412 00519", 679.00, "BuildWell", "2024-06-21", "24 months", "Kitchen", "pdf"),
    ("Stand mixer", "Mixwell", "MW-150", "W12345678", 549.00, "ShopNow", "2023-12-10", "60 months", "Kitchen", "warranty"),
    ("Cordless vacuum", "Aerion", "A11 Absolute", "A1B-EU-NFK1234A", 499.00, "Aerion Store", "2025-01-08", "24 months", "Kitchen", "image"),
    ("Laptop", "Lumen", "Nova 15", "7XK2P93", 2199.00, "Lumen Direct", "2025-05-30", "36 months", "Office", "pdf"),
    ("Office chair", "Formwell", "Aero", "", 1395.00, "Studio Furnish", "2024-02-17", "12 years", "Office", "pdf"),
    ("Monitor", "Orbit", "27U8", "402NTQD6A921", 429.00, "ShopNow", "2024-08-03", "24 months", "Office", "pdf"),
]
# Items the user will photograph but which have NO receipt on purpose (proof = none)
NO_PROOF = ["coffee table", "bookshelf", "printer", "microwave"]


def font(size):
    for name in ["arial.ttf", "DejaVuSans.ttf", "segoeui.ttf"]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def label_image(path, brand, model, serial, extra):
    img = Image.new("RGB", (900, 500), (235, 235, 230))
    d = ImageDraw.Draw(img)
    d.rectangle([20, 20, 880, 480], outline=(60, 60, 60), width=4)
    d.text((50, 50), brand.upper(), fill=(20, 20, 20), font=font(60))
    d.text((50, 140), f"MODEL: {model}", fill=(20, 20, 20), font=font(40))
    d.text((50, 210), f"S/N: {serial}", fill=(20, 20, 20), font=font(40))
    y = 290
    for line in extra:
        d.text((50, y), line, fill=(40, 40, 40), font=font(28))
        y += 40
    img = img.rotate(random.uniform(-2.5, 2.5), fillcolor=(200, 200, 195), expand=False)
    img.save(path)


def receipt_pdf(path, vendor, date, lines, order_no, warranty_note):
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4
    y = h - 70
    c.setFont("Helvetica-Bold", 18)
    c.drawString(60, y, vendor)
    c.setFont("Helvetica", 10)
    y -= 20
    c.drawString(60, y, f"Invoice / Receipt No. {order_no}")
    y -= 14
    c.drawString(60, y, f"Date: {date}")
    y -= 14
    c.drawString(60, y, "Customer: Sample Household, 12 Example St, Austin, TX 78701")
    y -= 30
    c.setFont("Helvetica-Bold", 10)
    c.drawString(60, y, "Qty")
    c.drawString(100, y, "Description")
    c.drawString(380, y, "Model")
    c.drawString(500, y, "Price USD")
    y -= 6
    c.line(60, y, 550, y)
    c.setFont("Helvetica", 10)
    total = 0
    for qty, desc, model, serial, price in lines:
        y -= 18
        c.drawString(60, y, str(qty))
        c.drawString(100, y, desc)
        c.drawString(380, y, model)
        c.drawRightString(550, y, f"{price:,.2f}")
        if serial:
            y -= 12
            c.setFont("Helvetica-Oblique", 8)
            c.drawString(100, y, f"Serial no. {serial}")
            c.setFont("Helvetica", 10)
        total += qty * price
    y -= 10
    c.line(60, y, 550, y)
    y -= 18
    c.setFont("Helvetica-Bold", 11)
    c.drawRightString(550, y, f"Total USD {total:,.2f}")
    y -= 30
    c.setFont("Helvetica", 9)
    if warranty_note:
        c.drawString(60, y, warranty_note)
        y -= 14
    c.drawString(60, y, "Paid by card. Thank you for your purchase.")
    c.save()


def warranty_pdf(path, brand, product, model, serial, date, period):
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4
    c.setFont("Helvetica-Bold", 20)
    c.drawString(60, h - 80, f"{brand} Limited Warranty Certificate")
    c.setFont("Helvetica", 11)
    y = h - 130
    for line in [
        f"Product: {product}",
        f"Model: {model}",
        f"Serial number: {serial}",
        f"Date of purchase: {date}",
        f"Warranty period: {period} from the date of purchase",
        "",
        "This certificate confirms that the product above is covered by the manufacturer's",
        "limited warranty against defects in materials and workmanship. Keep this document",
        "together with your proof of purchase.",
    ]:
        c.drawString(60, y, line)
        y -= 18
    c.save()


def receipt_image(path, vendor, date, desc, model, serial, price):
    img = Image.new("RGB", (700, 900), (250, 250, 245))
    d = ImageDraw.Draw(img)
    y = 40
    for line, size in [
        (vendor, 44), ("", 10), (f"Date: {date}", 28), ("Receipt 2025-000418", 28), ("", 10),
        (f"1 x {desc}", 30), (f"   Model {model}", 26), (f"   S/N {serial}", 26), ("", 10),
        (f"TOTAL  USD {price:,.2f}", 36), ("", 10), ("Warranty: 24 months", 26), ("Thank you!", 26),
    ]:
        d.text((40, y), line, fill=(30, 30, 30), font=font(size))
        y += size + 12
    img = img.rotate(random.uniform(-3, 3), fillcolor=(190, 185, 180))
    img.save(path)


def main():
    for room in ROOMS:
        os.makedirs(os.path.join(HOUSE, room), exist_ok=True)
    os.makedirs(DOCS, exist_ok=True)

    # labels: one serial-plate close-up for every item that has a serial
    for name, brand, model, serial, price, vendor, date, warranty, room, kind in ITEMS:
        if serial:
            slug = model.lower().replace(" ", "-")
            label_image(
                os.path.join(HOUSE, room, f"label-{brand.lower().replace(' ', '-')}-{slug}.png"),
                brand, model, serial,
                [f"Made in 2024   120V ~ 60Hz", "Type: " + name],
            )

    # receipts grouped by vendor+date so some PDFs contain two items
    groups = {}
    for name, brand, model, serial, price, vendor, date, warranty, room, kind in ITEMS:
        if kind == "pdf":
            groups.setdefault((vendor, date), []).append((1, f"{brand} {name}", model, serial, price))
    n = 1001
    for (vendor, date), lines in groups.items():
        slug = re.sub(r"[^a-z0-9]+", "-", vendor.lower()).strip("-")
        electrical = any(any(b in l[1] for b in ("Vexa", "Kessler", "Orbit", "Ambra")) for l in lines)
        if electrical:
            note = "Manufacturer warranty: 24 months on electrical appliances."
        elif vendor == "Lumen Direct":
            note = "Lumen Care 36 months included."
        else:
            note = ""
        receipt_pdf(os.path.join(DOCS, f"{date}-{slug}-invoice.pdf"), vendor, date, lines, f"INV-{n}", note)
        n += 1

    # a warranty certificate with no receipt
    for name, brand, model, serial, price, vendor, date, warranty, room, kind in ITEMS:
        if kind == "warranty":
            warranty_pdf(os.path.join(DOCS, f"{brand.lower()}-{model.lower()}-warranty.pdf"), brand, name, model, serial, date, warranty)
        if kind == "image":
            receipt_image(os.path.join(DOCS, f"{date}-{re.sub(r'[^a-z0-9]+', '-', vendor.lower()).strip('-')}-receipt-photo.png"), vendor, date, f"{brand} {name}", model, serial, price)

    # a distractor document with no purchase info
    c = canvas.Canvas(os.path.join(DOCS, "homeowners-insurance-letter.pdf"), pagesize=A4)
    c.setFont("Helvetica", 11)
    c.drawString(60, 760, "Dear customer, your homeowners insurance policy has been renewed for another year.")
    c.drawString(60, 740, "No action is required. Kind regards, Example Insurance.")
    c.save()

    print("Generated. Now add your own room photos:")
    for room in ROOMS:
        print("  ", os.path.join(HOUSE, room))
    print("Suggested items to photograph (no receipt on purpose):", ", ".join(NO_PROOF))


def extras():
    """Two more labels for the update tests, written to testkit/later/ (see docs/test-expected.md)."""
    later = os.path.join(os.path.dirname(HOUSE), "later")
    os.makedirs(later, exist_ok=True)
    random.seed(11)
    # A second monitor of the same model with a different serial: must stay a separate unit.
    label_image(os.path.join(later, "label-orbit-27u8-second.png"), "Orbit", "27U8", "402NTQD6B377",
                ["Made in 2024   120V ~ 60Hz", "Type: Monitor"])
    # A second photo of the TV label already in the inventory: must add evidence, not a new row.
    label_image(os.path.join(later, "label-vexa-vx55q8-again.png"), "Vexa", "VX55Q8", "0CRM3HBT500214V",
                ["Made in 2024   120V ~ 60Hz", "Type: 55-inch QLED TV"])
    print("Extras written to", later)


if __name__ == "__main__":
    if "--extras" in sys.argv:
        extras()
    else:
        main()
