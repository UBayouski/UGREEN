# Finalist test day — checklist

You get one assigned day, 12:00 AM to 11:59 PM Pacific, of remote access to an iDX6011 Pro (64 GB). Credentials arrive by email on Nov 21 with the date, device, connection instructions, and the private Round 2 submission link. The device is reset afterwards; nothing left on it survives.

## Before the day (do by Nov 21)

- [ ] `python tools/bundle.py` → `dist/nas-upload.zip` holds `Home/<Room>/` photos + labels and `Documents/`. Re-run after any re-shoot.
- [ ] `python tools/package.py` → `dist/homeproof.zip` is the Skill to install. Confirm it is the same version as the Round 1 upload or note what changed.
- [ ] Screen recorder tested at 1080p with system audio off (narration is recorded separately). Keep a second recorder ready (phone) in case of capture problems.
- [ ] Read `docs/demo-video-script.md` and `docs/narration.md` once aloud; adjust wording to your voice.
- [ ] Decide your working hours inside the Pacific window and set alarms for start and for 60 minutes before the end.

## On the day — time budget (about 6 hours of work inside the 24-hour window)

| Block | Time | What | Done |
|---|---|---|---|
| 1 | 0:00–0:30 | Connect, change nothing yet. Screenshot the home screen, UGOS version, and the Uliya assistant page for the record. | [ ] |
| 2 | 0:30–1:00 | Upload `nas-upload.zip`, extract, verify `Home/Living Room`, `Home/Kitchen`, `Home/Office`, `Documents` in the file browser. Note the real NAS paths. | [ ] |
| 3 | 1:00–1:30 | Install `homeproof.zip` through Skills Hub / the Skill installer. Screenshot the install result. | [ ] |
| 4 | 1:30–3:00 | **Dry pass, not recorded.** Say "Build my home inventory". Watch each step. Write down: which expert stalled, which instruction was misread, how long vision took per photo, whether OCR read the fictional labels, whether extract parsed the two-item invoice, how save-text handled the file names. | [ ] |
| 5 | 3:00–3:45 | Fix wording in `SKILL.md` on your PC, run `python tools/package.py`, reinstall. Only wording; no new steps on test day. | [ ] |
| 6 | 3:45–4:45 | **Recorded pass.** Full run end to end, including the two user checkpoints and the approval prompt. Keep recording through the final report. | [ ] |
| 7 | 4:45–5:15 | B-roll: file browser showing the folders; open each of the four output files; scroll the claim pack and warranty tracker; the "Proof of purchase" tag on a document if Step 11 worked. | [ ] |
| 8 | 5:15–5:45 | If time: repeat run with one extra photo uploaded, recorded (strong closer). | [ ] |
| 9 | 5:45–6:00 | **Backup off the NAS**: recordings, screenshots, the Inventory folder, any Uliya logs. Verify the copies open on your PC. | [ ] |

## Validation plan from the proposal (record pass/fail)

- Test 1: 3 rooms, 12 photos, 6 PDF receipts → at least 80% of items detected; all 6 receipts matched. Result: ______
- Test 2: re-run after adding photos → only the new photos processed, existing rows unchanged. Result: ______
- Edge: documents folder "none" + a blank-wall photo → every item proof "none", run completes. Result: ______

## After the day (by Nov 30, 11:45 PM PT)

- [ ] Edit the video to under 3:00; add burned-in English subtitles; no music unless CC0.
- [ ] Upload to the existing YouTube channel as public; title "Homeproof — Uliya Skill for UGREEN AI NAS"; put the Devpost link in the description.
- [ ] Final `python tools/package.py`; submit the ZIP and the YouTube link through the private Round 2 link.
- [ ] Update the Devpost story with a "Validated on the NAS" paragraph: what worked, what was fixed, actual numbers.
