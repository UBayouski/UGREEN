# Homeproof — Round 2 demo video (target 2:40, hard limit 3:00)

Rules recap: footage must show the Skill running in the UGREEN AI NAS test environment; English narration or full English subtitles; public YouTube; no copyrighted music; UGREEN marks are allowed.

## Scenario

A household with three rooms (Living Room, Kitchen, Office). Photos and documents are the `testkit/` set plus real room photos, uploaded to the NAS before recording. One high-value item (laptop) has a receipt and a serial plate; the sofa has a receipt but no serial; the coffee table has nothing. One document is a distractor letter.

## Shot list and narration

| Time | On screen | Narration |
|---|---|---|
| 0:00–0:15 | Title card (thumbnail), then a cut to a phone photo of a living room | "After a burglary or a flood, your insurer asks for a list of everything you owned, with proof. Almost nobody has one. Homeproof builds it from what is already on your UGREEN AI NAS." |
| 0:15–0:30 | UGOS file browser: the `Home` folder with Living Room / Kitchen / Office subfolders and the `Documents` folder with receipts | "The input is simple: one folder per room with photos and label close-ups, and a folder of receipts and warranties. No typing, no app, nothing uploaded to a cloud." |
| 0:30–0:45 | Uliya chat: type "Build my home inventory". Uliya asks for the two folders; user answers | "I ask Uliya to build my home inventory. It confirms the photo and document folders and starts." |
| 0:45–1:10 | Uliya listing photos per room, then the vision results for one photo: items with category and brand; then the OCR result of the laptop serial plate | "Step one: the local vision model detects insurable items in every photo. Step two: OCR reads brand, model, and serial from label close-ups. All of this runs on the NAS." |
| 1:10–1:25 | The candidate list grouped by room; user removes one wrong item and confirms | "Nothing is trusted blindly. I review the list, drop a wrong detection, and confirm." |
| 1:25–1:50 | Document extraction output for the TechMart invoice (two items, serial numbers, warranty line); the distractor letter reported as "no purchase information" | "Step three: the document agent extracts vendor, price, date, and warranty terms from each receipt. A letter with no purchase data is reported, not matched." |
| 1:50–2:05 | Matching summary: confirmed / probable / none counts; user confirms the probable sofa match | "Step four: items are matched to proof. Serial or model match is confirmed, brand-and-category is probable and asked about, everything else is marked as missing proof." |
| 2:05–2:25 | Approval prompt, then the Inventory folder with four files; open Claim-Pack.md and scroll one room; open Warranty-Tracker.md | "After approval it saves four files: the inventory, a claim pack with every item linked to its photo and receipt, a warranty tracker, and a CSV for the insurer." |
| 2:25–2:40 | Final report in Uliya: counts, documented total, next actions, off-site reminder | "It ends with what is still unproven and a reminder to copy the claim pack off-site. Your home, proven. Homeproof, a Uliya Skill for UGREEN AI NAS." |

## Recording plan for the test day

1. Upload `testkit/household` and `testkit/documents` first thing; verify paths in the UGOS file browser.
2. Install the Skill and run it once end to end without recording. Fix instruction wording if any expert stalls; re-run the checker; reinstall.
3. Record a full second run with screen capture at 1080p. Keep the whole session; cut later.
4. Capture extra B-roll: file browser folders, the four output files opened, the warranty tracker.
5. Record the repeat-run scenario (add one photo, run again) in case there is time; it is a strong 10-second closer if the main run goes well.
6. Back up recordings and the Inventory folder off the NAS before the access window ends; the device is reset afterwards.

## Editing notes

- Narration recorded separately over the footage; keep sentences short.
- Burn in English subtitles as a fallback for the "complete English subtitles" rule.
- No music, or only self-made or CC0 with attribution in the description.
- Show the UGREEN AI NAS and Uliya names on screen; the test data uses fictional brands (Vexa, Ambra, Nordhem, Kessler, Mixwell, Aerion, Lumen, Formwell, Orbit), so labels and receipts can be shown freely; keep real-brand items in your own room photos small or out of frame.
- Export under 3:00; put the YouTube link in the Round 2 form before Nov 30, 11:45 PM PT.
