"""Assemble the Round 2 upload bundle: testkit/upload/ with the exact folder layout the Skill expects, then zip it.

Edit VIDEO_SAFE to change which room photos are included. Label images and documents are always included.
LATER holds files back from the first run, for the update tests in docs/test-day-checklist.md; copy each one into
place on the NAS only when its test says so. EDGE is a separate photo folder for the "documents none" edge test.
The expected result of every test is in docs/test-expected.md.
Run:  python tools/bundle.py
"""
import os
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOUSE = os.path.join(ROOT, "testkit", "household")
DOCS = os.path.join(ROOT, "testkit", "documents")
OUT = os.path.join(ROOT, "testkit", "upload")
ZIP = os.path.join(ROOT, "dist", "nas-upload.zip")

# Room photos cleared for the public demo video (item only, no personal details, logos small or blurrable).
VIDEO_SAFE = {
    "Living Room": ["IMG_2291.JPG", "IMG_2292.JPG", "IMG_2293.JPG", "IMG_2290.JPG"],
    "Kitchen": ["IMG_2286.JPG", "IMG_2287.JPG", "IMG_2289.JPG"],
    "Office": ["IMG_2283.JPG"],
}

# (folder in the ZIP, source file): held back from Home/ and Documents/ for the update tests.
LATER = [
    ("Later/1-photo/Living Room", os.path.join(HOUSE, "Living Room", "IMG_2293.JPG")),
    ("Later/2-photo/Kitchen", os.path.join(HOUSE, "Kitchen", "IMG_2289.JPG")),
    ("Later/3-receipt", os.path.join(DOCS, "2024-08-03-shopnow-invoice.pdf")),
    ("Later/4-label/Office", os.path.join(ROOT, "testkit", "later", "label-orbit-27u8-second.png")),
    ("Later/5-label/Living Room", os.path.join(ROOT, "testkit", "later", "label-vexa-vx55q8-again.png")),
]
# Edge test only, never filmed: one photo with items and one with none (IMG_2288 is not cleared for video).
EDGE = [
    ("Edge/Kitchen", os.path.join(HOUSE, "Kitchen", "IMG_2287.JPG")),
    ("Edge/Kitchen", os.path.join(HOUSE, "Kitchen", "IMG_2288.JPG")),
]
HELD = {os.path.normcase(src) for _f, src in LATER}


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    home = os.path.join(OUT, "Home")
    for room in sorted(os.listdir(HOUSE)):
        src = os.path.join(HOUSE, room)
        if not os.path.isdir(src) or room == "Inventory":
            continue
        dst = os.path.join(home, room)
        os.makedirs(dst, exist_ok=True)
        for name in sorted(os.listdir(src)):
            keep = name.startswith("label-") or name in VIDEO_SAFE.get(room, [])
            if keep and os.path.normcase(os.path.join(src, name)) not in HELD:
                shutil.copy2(os.path.join(src, name), os.path.join(dst, name))
                print("  Home/%s/%s" % (room, name))
    docs = os.path.join(OUT, "Documents")
    os.makedirs(docs, exist_ok=True)
    for name in sorted(os.listdir(DOCS)):
        if os.path.normcase(os.path.join(DOCS, name)) in HELD:
            continue
        shutil.copy2(os.path.join(DOCS, name), os.path.join(docs, name))
        print("  Documents/%s" % name)
    for folder, src in LATER + EDGE:
        dst = os.path.join(OUT, *folder.split("/"))
        os.makedirs(dst, exist_ok=True)
        shutil.copy2(src, dst)
        print("  %s/%s" % (folder, os.path.basename(src)))
    os.makedirs(os.path.dirname(ZIP), exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for folder, _d, files in os.walk(OUT):
            for name in files:
                full = os.path.join(folder, name)
                zf.write(full, os.path.relpath(full, OUT).replace(os.sep, "/"))
    print("wrote", ZIP, os.path.getsize(ZIP) // 1024, "KB")


if __name__ == "__main__":
    main()
