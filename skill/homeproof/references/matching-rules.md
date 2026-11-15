# Matching and value rules

Apply these rules in Step 8 to the confirmed items and the purchase records. Use only values that were actually returned by the experts or corrected by the user.

## Proof status

Serial conflict comes first: when the item and a record both have a serial number and the serials differ, that record can never confirm or probably match the item, even when brand and model agree. Show each such conflict to the user in Step 8.

Then check the rules in order and stop at the first that applies.

1. **confirmed**: the item and a purchase record share the same serial number, or the same brand and model number with no serial conflict.
2. **confirmed**: the user attached the record to the item explicitly in Step 5 or Step 8.
3. **probable**: the item and a record share the same brand and the same category, and the record is the only one of that brand and category. Also probable when the record product name contains the item name and no other item of that category exists in the home.
4. **none**: no record matches, or more than one record matches and the user did not choose one.

A record may be matched to several items only when its quantity covers them. Never match one record to more items than its quantity.

## Documented value

- Use the unit price multiplied by the units the record covers for this item: the item count or the record quantity not yet given to other items, whichever is smaller. Never value more units than the record covers.
- When the record covers fewer units than the item count, note "receipt covers N of M". The uncovered units get no documented value; when estimates are enabled they get a separate unverified estimate.
- When a record has a total but no unit price, use the total divided by its quantity.
- Convert nothing. If a record uses a different currency than the user's, keep the record currency and flag the item.

## Replacement estimate (unverified)

Only when estimates are enabled and the item, or some of its units, has no documented value:

- Give a single rounded number in the user's currency, based on the item's category, brand, and visible condition.
- Label it "estimate, unverified" everywhere it appears and keep it in a separate column from documented values.
- Never total estimates together with documented values without stating both numbers separately.
- Skip the estimate for jewelry, watches, original artwork, and collectibles or instruments that look valuable; write "appraisal needed" instead. Mass-produced decor, furniture, and household electronics get an estimate.
- Items noted as boxed or partial get an estimate only if the product is identifiable; otherwise write "confirm".

## Warranty expiry

- If the record states an expiry date, use it.
- If the record states a duration and a purchase date, add the duration to the purchase date.
- If only the purchase date is known, do not invent a duration; write "unknown".

## Records without an item

A purchase record that matches no item is never discarded. List it under "Receipts without a matching item" with product, price, vendor, date, and document path. When the user confirms the item exists, add it to the inventory with proof status confirmed, the documented value from the record, and no source photo. When the user says it is gone, leave it out of the inventory but keep it in the report.
