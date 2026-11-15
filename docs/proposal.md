# Homeproof — Project Proposal

**Track:** Open Innovation ("Explore Your Imagination")
**Skill name:** `homeproof`
**Entrant:** Uladzislau Bayouski (individual)

## 1. One sentence: What does the Skill do?

Homeproof turns room photos, receipts, and warranty documents already on a UGREEN AI NAS into a reviewed room-by-room asset inventory, insurance claim pack, and warranty tracker, each item linked to its photo and proof of purchase.

## 2. Who is the target user and problem?

Homeowners, renters, landlords, and home-office owners. After a burglary, flood, or fire, insurers demand an itemized list with proof of ownership. Almost nobody has one: building it by hand takes hours and goes stale with every purchase, so losses are under-claimed and coverage limits are guessed.

## 3. What is your proposed solution?

The user photographs each room and the labels of valuable items. The Skill detects items with the NAS vision model, reads serial numbers by OCR, extracts purchase data from receipts and warranties, matches proof to items, and saves the documents after user review. Re-running processes only new photos and receipts.

## 4. What is the Core User Flow?

"Build my home inventory" → confirm photo and document folders → Uliya lists photos, analyzes each, and OCRs label close-ups → user corrects the candidate item list → receipts and warranties are extracted and matched; user confirms probable matches → preview and approval → four files saved (inventory, claim pack, warranty tracker, CSV) → optional "Proof of purchase" tag → report.

## 5. What substantive difference does your idea offer compared with existing tools or conventional AI solutions?

Homeproof matches the photos and receipts already on the NAS, so nothing is typed in. Typical inventory apps rely on manual entry and a vendor's cloud; chat assistants cannot see the files. Processing is local, output stays on the device, and items link to the receipts and warranties found.

## 6. Which UGREEN AI NAS capabilities will be used, and at which step in the workflow?

`ug-filesystem` list, find, mkdir (steps 1, 2, 6, 10); `ug-photo` vision-vlm (step 3) and vision-ocr (steps 4, 7); `ug-document` extract with the receipt and invoice schemas (step 7); `ug-knowledge` save-text (step 10); `ug-filemgr` tag-add-file (step 11).

## 7. What was your technical approach?

A Markdown-only orchestration Skill with twelve steps. The parent delegates to file-agent, photo-agent, document-agent, and knowledge-agent, and performs merging, matching, and composition itself using two linked reference files. Every write is behind platform approval; originals are never modified. Local models only; no network access or third-party components.

## 8. What is the current development status?

Implemented: complete SKILL.md and references, passing the official static checker with zero errors and zero warnings, plus a local dry run on 12 real room photos that yielded all four outputs and eleven workflow fixes. Pending NAS validation: vision-model item detection, serial-plate OCR accuracy, receipt extraction coverage, and save-text behavior.

## 9. What is your final validation plan?

Test 1: three rooms, photos plus label close-ups, receipts with deliberate non-matches — at least 80% of items detected, expected matches exact, no false matches. Test 2: two photo updates, then a receipt alone — only new files processed, rows kept, totals updated. Edge case: documents folder "none" plus a blank-wall photo — all items get proof "none", the photo is reported empty, and the run completes.

## 10. Are there any known limitations of your Project?

The local vision model may miss or mislabel items and misread serials, so every list is user-reviewed. Replacement estimates are unverified. Rooms above forty photos ask: all, or the newest forty. A home NAS can be destroyed with the home, so the Skill reminds the user to copy the claim pack off-site. No external dependencies.

---

*Third-party components: none. Licenses: none. AI assistance: Claude Code assisted in drafting the Skill with the official UGOS Skill Creation Tool.*
