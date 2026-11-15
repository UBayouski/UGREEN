# Finalist test day: expected results

Score every run against this file. The upload (`python tools/bundle.py` → `dist/nas-upload.zip`) has deliberate
non-matches, so "all receipts matched" is not a pass. It holds five files back in `Later/` for the update tests.
Item names from the vision model will vary. The proof column must not.

This is the detailed version of the validation plan in the proposal (`docs/proposal.md`, answer 9), which names the
same tests.

## Upload layout

| Folder | Contents | Used in |
|---|---|---|
| `Home/Living Room` | IMG_2290, 2291, 2292 + labels Vexa VX55Q8, Ambra Arc 2 | Test 1 |
| `Home/Kitchen` | IMG_2286, 2287 + labels Kessler KD-4H33, Mixwell MW-150, Aerion A11 Absolute | Test 1 |
| `Home/Office` | IMG_2283 + labels Lumen Nova 15, Orbit 27U8 | Test 1 |
| `Documents` | 5 PDF invoices: TechMart, BuildWell, Nordhem Store, Studio Furnish, Lumen Direct. Also 1 photographed receipt (Aerion Store), 1 warranty card (Mixwell) and 1 insurance letter | Test 1 |
| `Later/1-photo/Living Room` | IMG_2293 | Update 1 |
| `Later/2-photo/Kitchen` | IMG_2289 | Update 2 |
| `Later/3-receipt` | 2024-08-03-shopnow-invoice.pdf (Orbit monitor) | Update 3 |
| `Later/4-label/Office` | label-orbit-27u8-second.png: a second Orbit 27U8 with a different serial (402NTQD6B377) | Update 4 |
| `Later/5-label/Living Room` | label-vexa-vx55q8-again.png: a second photo of the TV label already in the inventory | Update 5 |
| `Edge/Kitchen` | IMG_2287 (items) + IMG_2288 (no items). Never filmed | Edge test |
## Test 1: full run (photo folder `Home`, documents `Documents`)

Detection:
- **7 of 7** label items, each with brand, model and serial.
- **At least 9 of these 11** items from the room photos:
  - Living Room: printer (Dell), mirror, decor set, dining table, 4 dining chairs (count 4)
  - Kitchen: refrigerator (Whirlpool), microwave (LG)
  - Office: 3D printer (Bambu Lab), smart display, storage drawers
  - Plus one partial "white appliance", which can go either way.

Proof (must be exact):

| Item | Proof | Document | Value USD | Warranty ends |
|---|---|---|---|---|
| Vexa VX55Q8 TV | confirmed | 2025-03-14-techmart-invoice.pdf | 899.00 | 2027-03-14 |
| Ambra Arc 2 soundbar | confirmed | the same TechMart invoice (two-item invoice) | 449.00 | 2027-03-14 |
| Kessler KD-4H33 dishwasher | confirmed | 2024-06-21-buildwell-invoice.pdf | 679.00 | 2026-06-21 (expired) |
| Aerion A11 Absolute vacuum | confirmed | 2025-01-08-aerion-store-receipt-photo.png (OCR) | 499.00 | 2027-01-08 (within 90 days) |
| Lumen Nova 15 laptop | confirmed | 2025-05-30-lumen-direct-invoice.pdf | 2,199.00 | 2028-05-30 |
| Mixwell MW-150 stand mixer | confirmed | mixwell-mw-150-warranty.pdf | none (warranty card has no price) | 2028-12-10 |
| Orbit 27U8 monitor | **none** | (receipt held back) | (none) | (none) |
| Every item from the room photos | **none** | (none) | estimate only | (none) |

- **Documented total:** 4,725.00 USD.
- **Receipts without a matching item (deliberate):**
  - Nordhem Store sofa, 599.00 (the sofa photo is not uploaded)
  - Studio Furnish Formwell Aero chair, 1,395.00
- **No purchase information:** homeowners-insurance-letter.pdf.
- **Fail:** any receipt attached to a photo item, any value counted twice, or the monitor getting any proof.

## Updates (same photo and output folder as Test 1, one after the other)

Before each update, copy its file into place with the NAS file browser. Then say "Update my home inventory".

| Run | Copy first | Must happen | Fail if |
|---|---|---|---|
| Update 1 | `Later/1-photo/Living Room/IMG_2293.JPG` → `Home/Living Room/` | Reads `Home-Inventory.csv`; 1 new photo; chandelier added with proof none; the Nordhem and Studio Furnish receipts are re-read and stay unmatched; old rows unchanged; the new CSV is saved under a new name (write the name down) | Any old photo re-analyzed, or the original CSV overwritten |
| Update 2 | `Later/2-photo/Kitchen/IMG_2289.JPG` → `Home/Kitchen/` | Reads the CSV saved by Update 1 (the newest); 1 new photo; espresso machine (KitchenAid) and coffee maker added | IMG_2293 processed again (it read the old CSV) |
| Update 3 | `Later/3-receipt/2024-08-03-shopnow-invoice.pdf` → `Documents/` | 0 new photos and 1 new document; Orbit monitor becomes confirmed, 429.00, warranty ended 2026-08-03; every earlier row still present; documented total 5,154.00 in both the inventory and the claim pack | "Already up to date", any photo or old document re-read, missing rows, or a total that covers only the monitor |
| Update 4 | `Later/4-label/Office/label-orbit-27u8-second.png` → `Home/Office/` | 1 new photo; a second Orbit 27U8 row with serial 402NTQD6B377 and proof none; the first monitor keeps its receipt; total stays 5,154.00 | The two monitors merged into one row, the second one given the ShopNow receipt, or 429.00 counted twice |
| Update 5 | `Later/5-label/Living Room/label-vexa-vx55q8-again.png` → `Home/Living Room/` | 1 new photo; no new item; the photo is added to the existing Vexa TV row as further evidence; that row still shows confirmed, 2025-03-14-techmart-invoice.pdf, 899.00, TechMart, 2025-03-14 and warranty end 2027-03-14; total stays 5,154.00 | A second TV row, 899.00 counted twice, or the TV row losing or changing its proof, value or warranty |
| Update 6 | nothing | "Already up to date", naming the newest CSV | Any photo or document processed |

## Edge test (photo folder `Edge`, documents "none", output `Edge/Inventory`)

- The microwave and any other items from IMG_2287 get proof none.
- IMG_2288 is reported as having no items.
- All four files are saved, and the run completes.
