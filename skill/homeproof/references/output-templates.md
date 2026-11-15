# Output templates

Compose the four documents in Step 9 from these layouts. Replace the braces with real values. Omit a section only when it would be empty, and say so in one line.

## Home-Inventory.md

```text
# Home Inventory
Generated: {date} · Photos: {photo_folder} · Documents: {documents_folder}

## Summary
- Rooms: {room_count} · Items: {item_count}
- Proof of purchase: confirmed {n_confirmed} · probable {n_probable} · none {n_none}
- Documented value: {documented_total} {currency}
- Replacement estimates (unverified): {estimate_total} {currency}

## {room_name}
| # | Item | Category | Brand / Model | Serial | Qty | Documented value | Estimate (unverified) | Proof | Notes | Source photos |
|---|------|----------|---------------|--------|-----|------------------|-----------------------|-------|-------|---------------|
| 1 | {name} | {category} | {brand} {model} | {serial} | {count} | {value} | {estimate} | {proof_status} | {partial, boxed, collection, from label only} | {photo_paths} |

## Receipts without a matching item
- {product}, {value} {currency}, {vendor}, {purchase_date} ({document_path}) → photograph the item or confirm it is gone

## Items without proof of purchase
- {room_name}: {name} ({brand}) · suggested action: find receipt, photograph serial plate, or appraisal

## Not processed
- Photos with no insurable items: {list}
- Photos where paper receipts were visible: {list} → scan them into the documents folder
- Photos that could not be analyzed: {list}
- Documents with no purchase information: {list}
- Documents that failed extraction: {list}
```

## Claim-Pack.md

```text
# Insurance Claim Pack
Owner: {user_name_if_given} · Property: {address_if_given} · Prepared: {date}

This pack is an index: it names the photos and proof documents stored on the NAS. Keep a copy outside the home (email, cloud folder, printed copy), together with the photos and documents it lists.

## {room_name}
### {name}
- Brand / model / serial: {brand} / {model} / {serial}
- Quantity: {count}
- Purchased: {purchase_date} from {vendor} for {value} {currency}
- Proof document: {document_path} (proof status: {proof_status})
- Photos: {photo_paths}

## Receipts without a photographed item
- {product}, {value} {currency}, {purchase_date} — {document_path}

## Claim total
- Documented: {documented_total} {currency}
- Estimates (unverified, not for claim): {estimate_total} {currency}
```

## Warranty-Tracker.md

```text
# Warranty Tracker
Prepared: {date}

## Expiring within 90 days
| Item | Brand / Model | Purchased | Warranty ends | Proof document |

## Active
| Item | Brand / Model | Purchased | Warranty ends | Proof document |

## Expired
| Item | Brand / Model | Purchased | Warranty ended | Proof document |

## Unknown warranty
- {name}: purchase date {purchase_date}, duration unknown
```

## Home-Inventory.csv

One header row, then one row per item. Columns, in this order:

`room,item,category,brand,model,serial,quantity,documented_value,currency,estimate_unverified,proof_status,purchase_date,vendor,warranty_end,proof_document,notes,source_photos`

Quote any field that contains a comma. Separate multiple photo paths with a semicolon.

Add one row per photo that produced no items or could not be analyzed: item set to `(no items)` or `(not analyzed)`, proof_status set to `n-a`, source_photos set to the photo path, and the other fields empty. Repeat runs read this column to skip photos already processed.

Add one row per document that matched no item or held no purchase information: item set to `(receipt without item)` or `(no purchase record)`, proof_status set to `n-a`, proof_document set to the document path, product, price, and date in notes for a receipt, and the other fields empty. Repeat runs read the proof_document column to skip documents already processed.
