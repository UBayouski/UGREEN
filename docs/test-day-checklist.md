# Finalist test day — checklist

You get one assigned day, 12:00 AM to 11:59 PM Pacific, of remote access to an iDX6011 Pro (64 GB). Credentials arrive by email on Nov 21 with the date, device, connection instructions, and the private Round 2 submission link. The device is reset afterwards; nothing left on it survives.

## Before the day (do by Nov 21)

- [ ] `python tools/bundle.py` → `dist/nas-upload.zip` holds `Home/<Room>/` photos + labels, `Documents/`, the held-back `Later/` files and `Edge/`. Re-run after any re-shoot. Read `docs/test-expected.md`: it is the score sheet for every run.
- [ ] `python tools/package.py` → `dist/homeproof.zip` is the Skill to install. Confirm it is the same version as the Round 1 upload or note what changed.
- [ ] Screen recorder tested at 1080p with system audio off (narration is recorded separately). Keep a second recorder ready (phone) in case of capture problems.
- [ ] Read `docs/demo-video-script.md` and `docs/narration.md` once aloud; adjust wording to your voice.
- [ ] Decide your working hours inside the Pacific window and set alarms for start and for 60 minutes before the end.

## On the day — time budget (about 6 hours of work inside the 24-hour window)

| Block | Time | What | Done |
|---|---|---|---|
| 1 | 0:00–0:30 | Connect, change nothing yet. Screenshot the home screen, UGOS version, and the Uliya assistant page for the record. | [ ] |
| 2 | 0:30–1:00 | Upload `nas-upload.zip`, extract, verify `Home/Living Room`, `Home/Kitchen`, `Home/Office`, `Documents`, `Later`, `Edge` in the file browser. Leave `Later` files where they are. Note the real NAS paths. | [ ] |
| 3 | 1:00–1:30 | Install `homeproof.zip` through Skills Hub / the Skill installer. Screenshot the install result. | [ ] |
| 4 | 1:30–3:00 | **Dry pass, not recorded, output folder `Home/Inventory-dry`** (give it when asked; never the default). Say "Build my home inventory". Watch each step. Write down: which expert stalled, which instruction was misread, how long vision took per photo, whether OCR read the fictional labels, whether extract parsed the two-item invoice, how save-text handled the file names (write down the real CSV name). Then say "Update my home inventory" with the same output folder: it must read that CSV back and answer "already up to date". If it does not, fix Step 2 first. | [ ] |
| 5 | 3:00–3:45 | Fix wording in `SKILL.md` on your PC, run `python tools/package.py`, reinstall. Only wording; no new steps on test day. | [ ] |
| 6 | 3:45–4:45 | **Recorded pass, output folder `Home/Inventory`** (fresh; the dry pass never wrote there). Full run end to end, including the two user checkpoints and the approval prompt. Keep recording through the final report. | [ ] |
| 7 | 4:45–5:15 | B-roll: file browser showing the folders; open each of the four output files; scroll the claim pack and warranty tracker; the "Proof of purchase" tag on a document if Step 11 worked. | [ ] |
| 8 | 5:15–5:45 | Updates 1–6 from `docs/test-expected.md`, in order, on `Home/Inventory`. Record Update 1 (strong closer) and Update 3 (a receipt alone fills in proof). Then the edge test if time. | [ ] |
| 9 | 5:45–6:00 | **Backup off the NAS**: recordings, screenshots, the Inventory folder, any Uliya logs. Verify the copies open on your PC. | [ ] |

## Validation plan from the proposal (record pass/fail)

Score against `docs/test-expected.md`, the detailed version of the proposal's validation plan. The upload has
3 rooms, 6 room photos and 7 labels, and its receipts include deliberate non-matches, so "all receipts matched" is
not a pass.

- Test 1: full run → 7/7 label items, ≥ 9 of 11 photo items, the proof table exact, documented total 4,725.00 USD, Nordhem and Studio Furnish listed as receipts without an item. Result: ______
- Test 2: Updates 1 and 2 → each processes only its one new photo; Update 2 reads the CSV saved by Update 1; existing rows unchanged. Result: ______
- Test 3: Update 3 (receipt only) → monitor confirmed, total 5,154.00, no photo re-read. Update 6 → "already up to date". Result: ______
- Test 4: Update 4 (same model, different serial) → two separate monitor rows, one receipt. Update 5 (new photo of a known serial) → no new row, photo added to the TV row. Result: ______
- Edge: photo folder `Edge`, documents "none" → every item proof "none", IMG_2288 reported empty, run completes. Result: ______

## After the day (by Nov 30, 11:45 PM PT)

- [ ] Edit the video to under 3:00; add burned-in English subtitles; no music unless CC0.
- [ ] Upload to the existing YouTube channel as public; title "Homeproof — Uliya Skill for UGREEN AI NAS"; put the Devpost link in the description.
- [ ] Final `python tools/package.py`; submit the ZIP and the YouTube link through the private Round 2 link.
- [ ] Update the Devpost story with a "Validated on the NAS" paragraph: what worked, what was fixed, actual numbers.
