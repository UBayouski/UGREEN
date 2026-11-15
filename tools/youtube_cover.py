"""Generate YouTube cover variations (1280x720, JPEG under 2 MB) for the Homeproof promo.

Usage:
  python tools/youtube_cover.py        -> docs/video/cover/cover-a-question.jpg, cover-b-claim-pack.jpg, cover-c-nas.jpg

Base frames are pulled from the promo clips with ffmpeg (must be on PATH). Style follows tools/overlays.py:
Segoe UI, green accent bar, dark panel colour. Nothing important sits in the bottom-right corner, where YouTube
draws the duration badge.
"""
import os
import subprocess
import sys
import tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO = os.path.join(ROOT, "docs", "video")
OUT = os.path.join(VIDEO, "cover")
W, H = 1280, 720
GREEN = (46, 204, 113)
INK = (245, 247, 250)
MUTED = (200, 208, 216)
PANEL = (18, 26, 36)
M = 64  # left margin

_m = ImageDraw.Draw(Image.new("RGB", (8, 8)))
problems = []


def font(size, bold=False):
    for name in (["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def check(s, f, limit, where):
    w = _m.textlength(s, font=f)
    if w > limit:
        problems.append(f"{where}: {s!r} is {w:.0f}px, limit {limit}px")


def frame(rel, t):
    """One frame of a clip under docs/video at t seconds, as an RGB image."""
    src = os.path.join(VIDEO, rel)
    fd, tmp = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", tmp], check=True)
        return Image.open(tmp).convert("RGB").copy()
    finally:
        os.remove(tmp)


def fit(img, box=None):
    """Crop to box (fractions l, t, r, b of the frame), then scale to cover 1280x720."""
    if box:
        w, h = img.size
        img = img.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
    w, h = img.size
    s = max(W / w, H / h)
    img = img.resize((round(w * s), round(h * s)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))


def shade(img, solid, fade_to, alpha=235):
    """Dark panel-colour gradient from the left: full strength until `solid`, gone at `fade_to`."""
    mask = Image.new("L", (W, 1))
    for x in range(W):
        k = 1.0 if x <= solid else max(0.0, 1 - (x - solid) / (fade_to - solid))
        mask.putpixel((x, 0), int(alpha * k ** 1.4))
    img = img.convert("RGBA")
    layer = Image.new("RGBA", (W, H), PANEL + (255,))
    layer.putalpha(mask.resize((W, H)))
    img.alpha_composite(layer)
    return img


def headline(img, lines, y, size, limit, where, accent_last=False):
    """Bold headline with a green bar on its left. Returns the y below it."""
    d = ImageDraw.Draw(img)
    f = font(size, bold=True)
    lh = int(size * 1.12)
    d.rectangle([M, y + int(size * 0.18), M + 10, y + lh * len(lines) + int(size * 0.02)], fill=GREEN)
    for i, s in enumerate(lines):
        check(s, f, limit, where)
        colour = GREEN if accent_last and i == len(lines) - 1 else INK
        d.text((M + 34, y + i * lh), s, fill=colour, font=f)
    return y + lh * len(lines)


def lockup(img, y):
    """Product name and the one-line context under the headline."""
    d = ImageDraw.Draw(img)
    d.text((M + 34, y), "Homeproof", fill=INK, font=font(46, bold=True))
    x = M + 34 + d.textlength("Homeproof", font=font(46, bold=True)) + 18
    d.text((x, y + 17), "Uliya Skill for UGREEN AI NAS", fill=MUTED, font=font(27))
    check("Homeproof" + " " * 6 + "Uliya Skill for UGREEN AI NAS", font(36), 760, "lockup")


def chip(img, x, y, bold, rest):
    """White proof chip with a green tick, as on the end card."""
    fb, fr = font(27, bold=True), font(27)
    w = int(64 + _m.textlength(bold, font=fb) + _m.textlength(rest, font=fr) + 24)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x, y + 6, x + w, y + 58], 26, fill=(0, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y, x + w, y + 52], 26, fill=(248, 250, 252))
    cx, cy = x + 28, y + 26
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=GREEN)
    d.line([(cx - 8, cy), (cx - 2, cy + 7), (cx + 9, cy - 7)], fill=INK, width=4)
    d.text((x + 56, y + 7), bold, fill=(24, 30, 38), font=fb)
    d.text((x + 56 + _m.textlength(bold, font=fb), y + 7), rest, fill=(90, 100, 110), font=fr)
    if x + w > W - 20:
        problems.append(f"chip {bold!r} runs off the right edge")


def save(img, name):
    path = os.path.join(OUT, name)
    img.convert("RGB").save(path, quality=92, optimize=True)
    kb = os.path.getsize(path) / 1024
    if kb > 2000:
        problems.append(f"{name} is {kb:.0f} KB, over YouTube's 2 MB limit")
    print(f"  {name}  {kb:.0f} KB")


def cover_a():
    """The problem: the homeowner on the call, with the question the video opens on."""
    base = fit(frame("ready/01.problem.mp4", 7.0), box=(0.0, 0.0, 0.75, 0.75))  # crop keeps the baked subtitle out
    img = shade(base, 420, 800)
    y = headline(img, ["Could you prove", "what you own?"], 206, 78, 640, "cover a", accent_last=True)
    lockup(img, y + 34)
    save(img, "cover-a-question.jpg")


def cover_b():
    """The answer: the claim pack on the phone."""
    base = fit(frame("footage/04.Homeowner_sending_document_on_phone_5e7c99d0_720p.mp4", 5.5))
    base = base.filter(ImageFilter.GaussianBlur(3))
    img = shade(base, 560, 1280, alpha=240)
    y = headline(img, ["The claim pack", "was already there."], 196, 80, 720, "cover b", accent_last=True)
    lockup(img, y + 34)
    # phone with the claim pack screen, kept above the duration badge
    screen = Image.open(os.path.join(VIDEO, "overlays", "ui-04-phone-screen.png")).convert("RGBA")
    ph = 604
    pw = round(screen.width * ph / screen.height)
    screen = screen.resize((pw, ph), Image.LANCZOS)
    px, py, b = 900, 34, 12
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([px - b, py - b + 14, px + pw + b, py + ph + b + 14], 46, fill=(0, 0, 0, 170))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    ImageDraw.Draw(img).rounded_rectangle([px - b, py - b, px + pw + b, py + ph + b], 46, fill=(12, 16, 22))
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw, ph], 36, fill=255)
    img.paste(screen, (px, py), mask)
    save(img, "cover-b-claim-pack.jpg")


def cover_c():
    """The product: the NAS on the shelf with proof chips, title-card style."""
    base = fit(frame("footage/01.mp4", 8.5), box=(0.06, 0.12, 1.0, 1.0))  # crop drops the books' garbled spines
    img = shade(base, 420, 800, alpha=240)
    d = ImageDraw.Draw(img)
    d.rectangle([M, 232, M + 10, 384], fill=GREEN)
    check("Homeproof", font(88, bold=True), 490, "cover c")
    d.text((M + 34, 214), "Homeproof", fill=INK, font=font(88, bold=True))
    d.text((M + 38, 322), "Your home, proven.", fill=GREEN, font=font(44))
    d.text((M + 38, 412), "Uliya Skill for UGREEN AI NAS", fill=MUTED, font=font(28))
    chip(img, 620, 92, "TV", "  · photo + receipt")
    chip(img, 850, 150, "Laptop", "  · serial + receipt")
    chip(img, 760, 580, "Sofa", "  · photo + receipt")
    save(img, "cover-c-nas.jpg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    print("covers ->", OUT)
    cover_a()
    cover_b()
    cover_c()
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  " + p)
        sys.exit(1)
