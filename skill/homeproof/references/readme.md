# Homeproof — user guide

Homeproof builds a reviewed home asset inventory, an insurance claim pack, and a warranty tracker from photos and documents already stored on your UGREEN AI NAS.

## Before you start

1. Create one folder for the home with one subfolder per room, for example `Home/Living Room`, `Home/Kitchen`, `Home/Office`.
2. Put photos of each room into its subfolder. Add close-up photos of product labels or serial plates for valuable items; they can be in the same subfolder.
3. Put receipts, invoices, order confirmations, and warranty documents into one documents folder. PDF, DOCX, JPG, and PNG are supported.

## Running the Skill

Say to Uliya, for example:

- "Build my home inventory"
- "Make a list of everything I own for insurance"
- "Which of my appliances are still under warranty?"
- "Update my home inventory with the new photos"

Uliya asks for the photo folder and the documents folder, then works through the rooms. You are asked twice: once to correct the detected item list, and once to confirm probable receipt matches. Every file write waits for your approval.

## What you get

Saved into an `Inventory` subfolder of your photo folder (or a folder you choose):

| File | Purpose |
|---|---|
| `Home-Inventory.md` | Room-by-room table of items with brand, model, serial, documented value, and proof status |
| `Claim-Pack.md` | One section per item with its photos, proof document, and value, ready to hand to an insurer |
| `Warranty-Tracker.md` | Items with warranty data, expiring soonest first |
| `Home-Inventory.csv` | The same items as a spreadsheet for insurers or your own records |

Keep a copy of `Claim-Pack.md` outside your home (email it to yourself or sync it to a cloud folder). A home NAS can be lost in the same event as the home.

## Repeat runs

Run the Skill again after new purchases. Photos already listed in `Home-Inventory.md` are skipped; only new photos are processed and the documents are updated. Existing files are never overwritten; a new version is saved alongside.

## Limits

- Still images only; videos are not processed.
- Item detection and OCR run on the NAS's local models and can miss or misread. Always review the list.
- Replacement estimates are marked unverified and are not a valuation.
- Rooms with more than 40 photos are processed in batches after asking you.
