---
name: homeproof
description: Homeproof, a room-by-room home asset inventory, an insurance claim pack, and a warranty tracker built from the photos, receipts, and warranty documents already stored on the NAS, with every item linked to its photo and proof of purchase. Use when the user says things like "build my home inventory", "make a list of everything I own for insurance", "prepare a claim pack for my renters insurance", "which of my appliances are still under warranty", or "update my home inventory with the new photos", or asks for Homeproof by name.
---

# Goal

Produce a reviewed inventory of the physical items in the user's home from photos on the NAS, link each item to its proof of purchase found among receipts, invoices, and warranty documents on the NAS, and save three documents the user can hand to an insurer, a landlord, or a mover: a room-by-room inventory, a claim pack, and a warranty tracker. On repeat runs, only photos that are not yet in the existing inventory are processed and the documents are updated.

Supported scope: still images (JPG, PNG, HEIC) organized in one folder with one subfolder per room, plus receipts and warranties as PDF, DOCX, JPG, or PNG. Videos are not processed. People and pets visible in photos are never listed. Original photos and documents are read only and never moved, renamed, modified, or deleted by this Skill.

A short user guide is in [references/readme.md](references/readme.md); package contents, dependencies, and data handling are listed in [references/disclosures.md](references/disclosures.md). Neither is needed to run the workflow.

# Required input

Collect these values before delegating. Ask only for values that are missing; apply defaults silently.

- `{photo_folder}`: the folder on the NAS that holds the home photos. Expected layout: one subfolder per room, for example Living Room, Kitchen, Garage. If the user names a folder that does not exist or gives none, ask for it. Do not guess.
- `{documents_folder}`: the folder that holds receipts, invoices, order confirmations, and warranty documents. Default: ask the user; the user may answer "none", in which case proof matching is skipped and every item is marked as lacking proof.
- `{output_folder}`: where the generated documents are saved. Default: a subfolder named Inventory inside `{photo_folder}`.
- `{currency}`: currency label for values. Default: the currency printed on the user's receipts; if none, ask once.
- `{estimate_values}`: whether to add clearly labeled replacement-value estimates for items without proof. Default: yes. Estimates are marked as unverified and never presented as fact.
- `{language}`: language of the generated documents. Default: English.

Run-time values produced by the workflow and passed downstream: `{photo_inventory}`, `{existing_items}`, `{room_name}`, `{photo_path}`, `{detected_items}`, `{label_text}`, `{candidate_items}`, `{confirmed_items}`, `{proof_files}`, `{document_path}`, `{purchase_records}`, `{matched_items}`, `{unmatched_records}`, `{receipt_photos}`, `{inventory_document}`, `{claim_pack}`, `{warranty_tracker}`, `{inventory_csv}`, `{file_name}`, `{document_text}`.

Do not pre-collect file IDs, album IDs, or any private parameter owned by a child expert. Only paths returned by a previous delegation are passed on.

# Generation-time capability evidence

- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `ug-photo` → `photo-agent`
- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`

The parent Skill never runs `cli.invoke`. All NAS work goes through the `delegate` commands below, and the child experts choose their own CLI actions.

# Workflow

Run the steps in order. Each step uses only the real result of the previous delegations. When a required result is unavailable, stop the dependent steps and report what was skipped. Output document layouts are defined in [references/output-templates.md](references/output-templates.md); item matching and value rules are in [references/matching-rules.md](references/matching-rules.md). Read both before Step 6.

## Step 1: Build the photo inventory

delegate --target file-agent --instruction 'List the folder {photo_folder} on the NAS to a depth of 2 levels and return every image file (jpg, jpeg, png, heic) with its full path, its parent subfolder name, its size, and its modification time, grouped by subfolder. Only list; do not create, move, rename, or delete anything.'

Store the result as `{photo_inventory}`. Each subfolder name becomes `{room_name}`; images directly in `{photo_folder}` are assigned the room name Unsorted. If the folder returns no results or contains no images, tell the user that no photos were found in `{photo_folder}` and stop. If a subfolder has more than 40 images, tell the user the count and ask whether to process all of them or only the 40 newest before continuing.

## Step 2: Check for an existing inventory (repeat use)

delegate --target file-agent --instruction 'Look in the folder {output_folder} on the NAS for a file named Home-Inventory.csv. If it exists, return its full text. If the folder or file does not exist, return an empty result and do not create anything.'

If a file is returned, parse its rows into `{existing_items}` (the source_photos column lists the photos already processed) and switch to update mode: remove from `{photo_inventory}` every photo whose path already appears in `{existing_items}`, and tell the user how many new photos will be processed. If no new photos remain, report that the inventory is already up to date and stop. If nothing is returned, use full mode with an empty `{existing_items}`.

## Step 3: Detect items in each photo

For every photo in `{photo_inventory}`, with its real path as `{photo_path}` and its room as `{room_name}`:

delegate --target photo-agent --instruction 'Analyze the image at {photo_path} with the vision model. It is a photo taken in the room called {room_name} of a private home for an insurance inventory. Return a plain list of every distinct physical item worth insuring that is clearly visible: furniture, appliances, electronics, instruments, art, tools, sports gear, and similar. For each item give: a short name, a category from this list (furniture, appliance, electronics, kitchen, tool, sport, art, instrument, clothing, other), the brand if a logo or text is readable, the model name or number if it is printed on the item and readable, the color or material, the count if more than one identical item is visible, and the word partial if the item is only partly inside the frame. Group small low-value things such as books, board games, decorations, dishes, and utensils into one collection entry per shelf or counter instead of listing each one. If a sealed product box is visible, list it as boxed followed by the product name on the box. Then answer two questions: receipts-visible yes or no, meaning whether paper receipts or invoices lie in view, and label-closeup yes or no, meaning whether the photo is a close-up of a product label, serial plate, or receipt. If nothing insurable is visible, answer no items. Do not describe people, pets, or parts of the building such as cabinets, counters, doors, and walls. Do not guess brands or models that are not readable. Return only the list and the two answers.'

Append the returned items to `{detected_items}` with the photo path, room, and any partial or boxed note attached to each item. A no items answer is a valid result: record the photo as empty and continue. Record photos answered receipts-visible yes in `{receipt_photos}` for the report. If the expert reports that the image could not be analyzed, record the photo as unanalyzed and continue with the next photo.

## Step 4: Read label close-ups

For every photo that Step 3 marked as label-closeup yes:

delegate --target photo-agent --instruction 'Run OCR on the image at {photo_path} and return all readable text exactly as printed, line by line, in reading order. Include every brand name, model number, serial number, and date you can read. Do not interpret, summarize, or correct the text, and do not modify the photo or any album.'

Store the text as `{label_text}`. Attach it to an item in `{detected_items}` from the same room only when the brand in the text matches that item's readable brand, or when that item has no readable brand and its product type matches the text. Never attach a label to an item whose readable brand differs from the label. If no item qualifies, add a new item built from the label text with the note from label only. If the OCR returns no results, record the photo as unreadable and continue.

## Step 5: Confirm the candidate list with the user

Merge `{detected_items}` into `{candidate_items}`: combine entries that describe the same item in the same room (same category and brand, or same label text), keep the count as the highest observed, and keep every photo path where the item appears. Present the list to the user grouped by room, with name, category, brand, model and serial if known, count, and source photos. Ask the user to remove wrong items, add missed items, and correct names. Wait for the answer. The corrected list is `{confirmed_items}`. If the user removes everything, stop and report that no items were confirmed.

## Step 6: Find proof documents

Skip this step and Step 7 when `{documents_folder}` is "none"; in that case every confirmed item gets proof status "none".

delegate --target file-agent --instruction 'Search the folder {documents_folder} on the NAS to a depth of 3 levels and return every file of type pdf, docx, jpg, jpeg, or png with its full path, size, and modification time. Only search; do not create, move, rename, or delete anything.'

Store the result as `{proof_files}`. If there are no results, tell the user that no documents were found in `{documents_folder}`, set every item to proof status "none", and continue at Step 8.

## Step 7: Extract purchase records

For each PDF or DOCX file in `{proof_files}`, with its real path as `{document_path}`:

delegate --target document-agent --instruction 'Read the document at {document_path} and extract purchase information using the receipt or invoice schema, whichever fits. Return for each purchased product: the product name, brand, model number, serial number if present, quantity, unit price, currency, purchase date, vendor, order or invoice number, and any warranty duration or warranty expiry date printed in the document. If the document is a warranty certificate or a manual rather than a receipt, return the product, brand, model, serial number, and warranty period only. Do not save, translate, or modify any file. If the document contains no purchase information, say so explicitly.'

For each JPG or PNG file in `{proof_files}`, with its real path as `{document_path}`:

delegate --target photo-agent --instruction 'Run OCR on the image at {document_path}, which is expected to be a photographed receipt, invoice, or warranty card, and return all readable text exactly as printed, line by line, in reading order. Do not interpret or summarize, and do not modify the image or any album.'

Store the returned text as `{document_text}` and read the same purchase fields from it as for the documents above. Collect every record into `{purchase_records}` with the source document path attached. If a document fails, record it in the failures list and continue with the remaining documents. If no document yields any record, tell the user and continue with proof status "none" for all items.

## Step 8: Match items to proof and assign values

Apply the rules in [references/matching-rules.md](references/matching-rules.md) to `{confirmed_items}` and `{purchase_records}`. In update mode, also try each record against existing items whose proof status is none, and try records that were unmatched in the previous run against the new items. Each item receives a proof status of confirmed, probable, or none, a documented value when a matched record has a price, a warranty expiry when one can be derived, and, when `{estimate_values}` is yes and no price is documented, an unverified replacement estimate. The result is `{matched_items}`. Purchase records that match no item are kept as `{unmatched_records}`. Present a short summary to the user: number of items with confirmed proof, probable proof, and no proof, the documented total, and the list of receipts without a photographed item. Ask the user to confirm or correct probable matches, and for each unmatched record whether the item exists and should be added with proof status confirmed and no source photo, or be left out. Wait for the answer before continuing.

## Step 9: Draft the documents

Compose, in `{language}`, from `{matched_items}` and the templates in [references/output-templates.md](references/output-templates.md):

- `{inventory_document}`: the room-by-room inventory with item table, totals, and the list of items lacking proof.
- `{claim_pack}`: one section per room with each item, its source photo paths, its proof document path, documented value, and a claim total, plus the off-site copy reminder.
- `{warranty_tracker}`: items with warranty data, sorted by expiry date, with expired and expiring-within-90-days groups.
- `{inventory_csv}`: one row per item with the columns listed in the templates, plus one row per photo that produced no items or could not be analyzed, so that repeat runs skip it.

In update mode, merge `{existing_items}` with the new items, keeping existing rows unchanged unless the user corrected them in Step 5. Show the user a preview of the inventory table and the totals and ask for confirmation to save. Wait for the answer. If the user declines, stop and keep nothing on the NAS.

## Step 10: Save the documents (only after confirmation)

delegate --target file-agent --instruction 'Create the folder {output_folder} on the NAS if it does not exist yet, creating parent folders as needed, and return its real path. Do not create, move, rename, or delete anything else.'

Then, for each of the four documents, with its content as `{document_text}` and its name as `{file_name}` (Home-Inventory.md, Claim-Pack.md, Warranty-Tracker.md, Home-Inventory.csv):

delegate --target knowledge-agent --instruction 'Save the following text as a file named {file_name} in the folder {output_folder} on the NAS and return the real saved path. If a file with that name already exists, keep the existing file unchanged and save the new one with a version number appended to the name. Content starts after this sentence. {document_text}'

Record each returned path. Never claim that a file was saved unless the delegation returned `completed` with a real saved path.

## Step 11: Tag proof documents (optional)

Ask the user whether the matched proof documents should be tagged so they can be found quickly later. Only if the user says yes, for every document path in `{matched_items}` with proof status confirmed:

delegate --target file-agent --instruction 'Add the file tag named Proof of purchase to the file at {document_path} on the NAS, creating the tag first if it does not exist. Do not change, move, or delete the file itself.'

Report any tag that could not be added and continue with the others.

## Step 12: Report

Tell the user: the saved document paths, the number of rooms and items, how many items have confirmed, probable, and no proof, the documented total and the estimated total if enabled, the number of warranties expiring within 90 days, the receipts without a photographed item, the photos in `{receipt_photos}` with the suggestion to scan those receipts into the documents folder, the photos that could not be analyzed, and the documents that failed extraction. Finish with two next actions: photograph the serial plates of high-value items that lack proof, and copy the claim pack to an off-site location such as an email to themselves or a cloud folder, because a home NAS can be lost in the same event as the home.

# Completion and failure

Handle the five delegation states from every step like this:

- `completed`: use the real result in the next step. Treat an empty result as a real empty result and apply the empty-result rule of that step; never substitute invented items, prices, or paths.
- `failed`: report the step, the file or folder, and the reason. In Steps 3, 4, and 7 continue with the remaining photos or documents and mark the affected item or document in the report. In Steps 1, 2, 6, and 10 stop the dependent steps and report what was skipped.
- `cancelled`: stop the workflow, report which step was cancelled, and state that nothing after that step was done.
- `waiting_user`: show the expert's question to the user exactly, wait for the answer, then resume the same step.
- `waiting_approval`: tell the user that approval is needed and what will change on the NAS (folder creation, file saving, or tagging). Resume the step only after the platform reports approval; never proceed as if approval had been granted.

Empty and partial results: when a search or listing returns no results, say so and stop or skip exactly as that step describes; do not widen the search to other folders or similar data sources on your own. When some photos or documents fail, deliver the documents for the items that succeeded and list the failures.

Safety: only `{output_folder}` is created and only the four named files are written. Original photos and documents are never modified, moved, or deleted. No file content, item list, or value leaves the NAS; the parent Skill performs no network access. Values marked as estimates are clearly labeled as unverified in every document.
