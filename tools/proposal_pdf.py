"""Render docs/proposal.md to docs/Homeproof-Proposal.pdf (Letter, under 1 MB)."""
import os
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

FONTS = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Body", os.path.join(FONTS, "arial.ttf")))
pdfmetrics.registerFont(TTFont("Body-Bold", os.path.join(FONTS, "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Body-Italic", os.path.join(FONTS, "ariali.ttf")))
pdfmetrics.registerFont(TTFont("Mono", os.path.join(FONTS, "consola.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold", italic="Body-Italic", boldItalic="Body-Bold")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "proposal.md")
OUT = os.path.join(ROOT, "docs", "Homeproof-Proposal.pdf")

GREEN = colors.HexColor("#1e8f55")
INK = colors.HexColor("#1b2430")
MUTED = colors.HexColor("#5a6673")

base = getSampleStyleSheet()
styles = {
    "title": ParagraphStyle("title", parent=base["Title"], fontName="Body-Bold", fontSize=22, leading=26,
                            textColor=INK, alignment=TA_LEFT, spaceAfter=4),
    "meta": ParagraphStyle("meta", parent=base["Normal"], fontName="Body", fontSize=10, leading=14, textColor=MUTED),
    "h2": ParagraphStyle("h2", parent=base["Heading2"], fontName="Body-Bold", fontSize=11.5, leading=14,
                         textColor=GREEN, spaceBefore=10, spaceAfter=3),
    "body": ParagraphStyle("body", parent=base["Normal"], fontName="Body", fontSize=10.5, leading=14.5, textColor=INK),
    "foot": ParagraphStyle("foot", parent=base["Normal"], fontName="Body-Italic", fontSize=9, leading=12, textColor=MUTED),
}


def inline(md):
    """Convert the small Markdown subset used in the proposal to reportlab markup."""
    s = md.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<font face='Mono' size='9.5'>\1</font>", s)
    return s


def build():
    lines = open(SRC, encoding="utf-8").read().splitlines()
    story = []
    para = []

    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), styles["body"]))
            para.clear()

    for line in lines:
        if line.startswith("# "):
            story.append(Paragraph(inline(line[2:]), styles["title"]))
        elif line.startswith("## "):
            flush()
            story.append(Paragraph(inline(line[3:]), styles["h2"]))
        elif line.startswith("**") and ":**" in line:
            flush()
            story.append(Paragraph(inline(line), styles["meta"]))
        elif line.strip() == "---":
            flush()
            story.append(Spacer(1, 8))
            story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#c9d1d9")))
            story.append(Spacer(1, 4))
        elif line.startswith("*") and line.endswith("*") and not line.startswith("**"):
            flush()
            story.append(Paragraph(inline(line.strip("*")), styles["foot"]))
        elif line.strip() == "":
            flush()
        else:
            para.append(line.strip())
    flush()

    doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.9 * inch, rightMargin=0.9 * inch,
                            topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                            title="Homeproof — Project Proposal", author="Uladzislau Bayouski",
                            subject="UGREEN Hackathon 2026 on AI NAS — Round 1 proposal")
    doc.build(story)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
