# Local dry run of `homeproof`

No NAS is available before the finalist day, so the workflow is rehearsed locally. Claude Code plays Uliya and follows `skill/homeproof/SKILL.md` literally, step by step. Each `delegate` is simulated by the closest local stand-in. Nothing in a dry run counts as NAS runtime evidence.

| Delegate target | Stand-in during the dry run |
|---|---|
| file-agent (list, find, mkdir) | real directory listing and folder creation under `testkit/` |
| photo-agent vision-vlm | Claude reads the image and answers the exact prompt from Step 3 |
| photo-agent vision-ocr | Claude reads the image and transcribes the text line by line |
| document-agent extract | `pdftotext`, then Claude extracts the fields named in Step 7 |
| knowledge-agent save-text | real file write into `testkit/household/Inventory/` |
| file-agent tag-add-file | logged only (no tag system locally) |
| approval gates | Claude pauses and asks before every write |

## Test data

`python testkit/generate.py` creates the receipts, a warranty certificate, a photographed receipt, a distractor letter, and serial-plate label images per room (fictional brands). Room photos are real: 12 JPGs across Living Room, Kitchen, and Office.

Coverage built into the data:

- two items on one invoice (TV + soundbar) → quantity and multi-line extraction
- an item with only a warranty certificate (stand mixer) → warranty data without a price
- a photographed receipt (vacuum) → OCR path instead of PDF extraction
- receipts for items that are not photographed (sofa, office chair) → unmatched records
- a letter with no purchase information → must be reported, not matched
- real items with no receipt (printer, fridge, microwave, 3D printer, laptops, monitor) → proof status "none"

## Run 1 — full run, 2026-10-26

Input: 12 room photos + 7 label images, 8 PDFs + 1 receipt photo. Output: the four files in `testkit/household/Inventory/`.

Result: 32 items across 3 rooms; 7 confirmed (all via label → receipt), 0 probable, 25 none; documented 5,154 USD; estimates 8,700 USD; 2 receipts without a photographed item; 1 photo with no insurable items; 1 photo with paper receipts in view; warranty tracker found 1 expiring within 90 days and 2 expired.

Findings and fixes applied to the package:

1. **Label could attach to the wrong item.** Step 4 matched labels by "brand or product type", so the fictional Orbit monitor label would have attached to the real MSI monitor. Fixed: brand must match when the item has a readable brand; product type only when it does not.
2. **Model numbers were not requested.** Dell E525w and Bambu Lab P1S were readable on the device but the Step 3 prompt only asked for brand. Fixed: prompt asks for model name or number if printed and readable.
3. **Photos with no insurable items had no defined answer** (kitchen cabinets). Fixed: prompt allows "no items"; the parent records the photo as empty.
4. **Clutter.** A shelf niche and a bookshelf produced a dozen low-value decor entries. Fixed: prompt groups books, games, decorations, dishes, and utensils into one collection entry per shelf or counter.
5. **Partially visible items and product boxes** (ROG laptop at the frame edge, sealed TP-Link box, MacBook Pro box only). Fixed: prompt flags partial and boxed; matching rules give them an estimate only when identifiable, otherwise "confirm".
6. **Receipts with no photographed item were silently dropped** (sofa, office chair). Fixed: Step 8 keeps unmatched records, asks the user whether to add the item with confirmed proof and no photo, and the report and templates list them.
7. **Paper receipts visible in a room photo** (office desk). Fixed: prompt answers receipts-visible; the report suggests scanning them into the documents folder.
8. **Repeat-run parsing.** Reading the Markdown table back is fragile; the CSV is compact and has a source_photos column. Fixed: Step 2 reads Home-Inventory.csv.
9. **Art rule too broad.** "Appraisal needed" would have applied to mass-produced decor. Fixed: appraisal only for jewelry, watches, original artwork, and collectibles or instruments that look valuable.
10. **Layout text extraction scrambles multi-item invoices** (`pdftotext -layout` split the TechMart invoice columns). Not a Skill defect: the real document-agent uses the receipt schema. Noted as a validation point for the test day.

Not changed: item detection quality itself cannot be judged locally since Claude's vision stands in for the NAS model. The finalist day must measure it (see validation plan in the proposal).

## Runs still to perform

2. Repeat run after adding one new photo → only the new photo is processed, existing rows unchanged.
3. Edge run with the documents folder set to "none" → every item proof "none", run completes.

## Run 2 — repeat run, 2026-10-26

Input: one new photo added to Living Room (IMG_2294). Step 2 read Home-Inventory.csv, found 18 processed photos, and selected exactly the one new file. Step 3 on it: a mustard velvet 3-seat sofa (no readable brand), an air purifier (brand partly readable), a boxed Echo Show; receipts-visible yes (papers on the sofa); people and the cat ignored.

Result: the previously unmatched Nordhem sofa receipt matched the new sofa as probable (record name contains the item name, no other sofa in the home); the simulated user confirmed it. Inventory now 35 items, 8 confirmed, documented 5,753 USD. Existing rows untouched.

Findings and fixes:

11. **Empty photos were not recorded**, so the cabinets-only photo would be re-analyzed on every run. Fixed: the CSV gets one row per photo with no items or not analyzed; Step 2 skips them.
12. **Update mode did not say to retry old unmatched receipts against new items.** Fixed in Step 8.

## Run 3 — documents folder "none" (walk-through)

Steps 6 and 7 are skipped by rule; every item gets proof status none; Step 8 has no records, so no probable-match question; the four files are still produced with documented total 0 and the "Receipts without a matching item" section stating none. No delegation is needed beyond listing, vision, OCR, and saving, so the run completes. No change required.
