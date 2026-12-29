# Homeproof

A Uliya Skill for UGREEN AI NAS. It turns the room photos, receipts and warranty documents already on your NAS into a reviewed home inventory, an insurance claim pack and a warranty tracker. Every item is linked to its photo and its proof of purchase. All processing runs on the NAS.

**Status:** the Skill passes UGREEN's official static checker with 0 errors and 0 warnings and was rehearsed locally with real room photos and synthetic receipts. It has **not yet been run on a real AI NAS**. If you try it, please open an issue and say what worked and what did not.

## What you get

Saved into an `Inventory` folder, each file only after you approve it:

| File | Purpose |
|---|---|
| `Home-Inventory.md` | Room-by-room table of items with brand, model, serial, documented value and proof status |
| `Claim-Pack.md` | One section per item with its value and the NAS paths of its photos and proof document |
| `Warranty-Tracker.md` | Items with warranty data, expiring soonest first |
| `Home-Inventory.csv` | The same items as a spreadsheet |

Your original photos and documents are only read. They are never moved, renamed, changed or deleted.

## Install

The Skill is Markdown only: `skill/homeproof/SKILL.md` plus four reference files. There are no scripts and nothing to configure.

1. Download this repository and zip the `skill/homeproof` folder, so that the ZIP contains `homeproof/SKILL.md`.
2. Import the ZIP as a Skill in Uliya on your UGREEN AI NAS.

Homeproof is not listed on UGREEN SkillHub yet.

## Use

1. Create one folder for the home with a subfolder per room, for example `Home/Living Room`, `Home/Kitchen`, `Home/Office`.
2. Put photos of each room into its subfolder. Add close-ups of labels or serial plates for valuable items.
3. Put receipts, invoices, order confirmations and warranty documents into one documents folder (PDF, DOCX, JPG or PNG).
4. Say to Uliya: "Build my home inventory".

Uliya asks for the two folders and works through the rooms. You are asked twice: once to correct the list of detected items, and once to confirm receipt matches it is not sure about. Run it again after new purchases and it processes only the new photos and documents.

The full guide is in [skill/homeproof/references/readme.md](skill/homeproof/references/readme.md).

## Limits

- Still images only; videos are not processed.
- Item detection and OCR run on the NAS's local models and can miss or misread. Always review the list.
- Replacement estimates are marked unverified. They are not a valuation and not insurance advice.
- Keep a copy of `Claim-Pack.md` and the files it lists outside your home. A NAS can be lost in the same event as the home.

## Repository layout

- `skill/homeproof/`: the Skill package. This is what gets zipped.
- `testkit/generate.py`: generates a synthetic household (invoices, a warranty certificate, label images with fictional brands) for rehearsal.
- `notes/catalog-compact.txt`: working notes on the capability catalog.

## Background

Homeproof was built for the [UGREEN Hackathon 2026 on AI NAS](https://ugreenhackathon.devpost.com/) (Open Innovation track). The submission page is on [Devpost](https://devpost.com/software/homeproof-2n1rgy).

## License

[MIT](LICENSE). UGREEN's Skill Developer Package and capability catalog are UGREEN's own and are not part of this repository.
