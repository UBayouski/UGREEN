# Homeproof: 60-second promo (no voice-over)

> **IMPORTANT NOTICE (only you can do these)**
> - **Listen to the dialogue in the clips.** Clips 1, 3, 4 and 5 contain the spoken lines (the Timeline gives the
>   windows). Keep a line if every word matches its subtitle. If it doesn't, mute that window; the subtitle still
>   tells the story. You can also record the line yourself.
> - **Do not use `docs/video/01.problem.mp4`.** It has an older test edit with captions burned in. Use the raw take
>   named in row 1.
> - **Do not use these clip-3 takes:** `03.scene/03.Homeowner_builds_home_inventory_97b36d81`,
>   `Homeowner_building_home_inventory_7647d4d9`, `person's_postion_from_5_14_-_5439208b`,
>   `SAME_INTERIOR_SAME_PERSON_Shot_f3c673da`. All four show an Apple logo on the laptop. Take `2c434d50` has no logo.
> - **Scrub the final export at 0.25x** for readable fake text (the book spines and NAS logo in clip 6, the NAS logo
>   in clip 3). Blur anything that reads as a word.

The finished cut is **60.0 s** (seven rows). It is a concept promo for Devpost and social media, made of AI-generated
clips. There is **no voice-over**: each clip has to explain itself through the picture, the dialogue already in the
clip, and on-screen text (time tags, story captions, dialogue subtitles, a chat panel, a phone screen, the end card).
It does **not** replace the Round 2 demo, which must show the Skill running on the NAS (`../demo-video-script.md`).
If the cut must get shorter, trim the end of row 2 first (after the NAS appears), then the start of row 5 (before the
insurer speaks). Never cut the insurer's lines or the end card.

How to read this file: the **Summary** table is the only copy of every line of text and dialogue, and gives the
whole edit at a glance. The **Timeline** below has one block per row: the clip, what must be on screen, the
dialogue windows, each overlay with its in and out times, and the transition. File paths are relative to
`docs/video/`. Overlays are 1920x1080 transparent PNGs in `overlays/`, placed at 0,0, made by
`python tools/overlays.py` (edit the wording there and re-run). A story caption never shows at the same time as a
dialogue subtitle. `tag-concept.png` ("CONCEPT VIDEO · AI-GENERATED FOOTAGE", top centre) runs over rows 1 to 6,
0:00.0–0:55.0, and is left out of the end card. It is not repeated in the rows below. The phone and the claim pack are
a dramatization: the Skill saves the claim pack on the NAS as an index of photo and receipt paths, so the panel says
"Receipt on NAS", not "attached".

## Summary

Times are for the finished cut. The Timeline gives "in clip" times, measured inside each take.

| # | Time | Len | Clip | Dialogue and on-screen text (full) | Overlay |
|---|---|---|---|---|---|
| 1 | 0:00–0:10 | 10.0 | Leak, on the phone | CAPTION (wide shot): "Who has a list of everything they own? / With receipts? Almost nobody." · INSURER (in clip, close-up): "To open the claim, we'll need a list of everything damaged, with proof of purchase." | `cap-01-problem`, `sub-01-insurer-request` |
| 2 | 0:10–0:20 | 10.0 | Flashback: snapping things | TAG: "8 MONTHS EARLIER" · CAPTION (over the snaps, holding as the NAS appears): "Just snap your things. / Room photos and a few labels. / Your phone backs them up to your own NAS." | `tag-8-months-earlier`, `cap-02-snap` |
| 3 | 0:20–0:30 | 10.0 | Flashback: ask once | HOMEOWNER (in clip, to the laptop): "Build my home inventory." · CAPTION (over the glowing cards): "Ask once. AI on your NAS does the rest. / Suggests items, reads serial numbers, matches the receipts it finds. You review and approve." · CHAT PANEL (after the cards): Uliya, "Build my home inventory" → 3 rooms → 35 items → 7 serial numbers → 8 matched → "Waiting for your review" | `sub-03-build-inventory`, `cap-03-ask-once`, `ui-03-chat` |
| 4 | 0:30–0:40 | 10.0 | Now: sending the claim pack | TAG: "NOW" · HOMEOWNER (in clip, into the phone): "Give me a second… sending it now." · PHONE PANEL: Insurance Claim Pack (TV, soundbar, sofa, each "Receipt on NAS"; "Share claim pack") · CAPTION (on the share): "The claim pack was already there. / Items, photos and receipts, room by room." | `tag-now`, `sub-04-sending`, `ui-04-phone-in-frame`, `cap-04-already-there` |
| 5 | 0:40–0:50 | 10.0 | Now: "that's everything" | INSURER (in clip): "Sofa, TV, soundbar… receipts, serial numbers. That's everything we need." · CAPTION (as she sits down): "Minutes, not weeks. / Nothing to dig up. Nothing uploaded to a cloud." | `sub-05-everything`, `cap-05-minutes` |
| 6 | 0:50–0:55 | 5.0 | Weeks later: new sofa | TAG: "WEEKS LATER" · CAPTION (on the photo): "New sofa? Snap it. / It joins the inventory on the next run." | `tag-weeks-later`, `cap-06-snap-new` |
| C | 0:55–1:00 | 5.0 | Close: the NAS on the shelf | END CARD: "Homeproof / Your home, proven. / Photos and receipts on your UGREEN AI NAS become an inventory, a claim pack and a warranty tracker. Privately, at home. / A Uliya Skill for UGREEN AI NAS / Built for the UGREEN Hackathon 2026" | `close-overlay.webm` (animated; static fallback `end-card-overlay`) |

## Timeline

### 1. 0:00–0:10, The leak

- **Clip:** `footage/Ceiling_leakage_flow_visible_3ac5c66d_1080p.mp4`, in clip 0.0–10.0 s. It is the only 1080p take.
  Fallback: `footage/01. Person_holding_phone_on_call_aee49e87_720p.mp4`, the same shot without the visible drip.
- **Expect:** 0–3 s, wide shot: the homeowner on the phone by the mustard sofa, water dripping from the ceiling. At
  3 s, cut to a close-up; her eyes close at about 8 s. Rainy blue windows, warm lamps.
- **Dialogue:** the insurer, in the clip at 5.0–9.5 s. Nothing before it, so the caption has the first five seconds
  to itself.
- **Overlay:** `cap-01-problem.png` 0:00.3–0:04.7, lower left ("Who has a list of everything they own? / With
  receipts? Almost nobody."). `sub-01-insurer-request.png` 0:05.0–0:09.6, bottom centre.
- **Out:** 0.2 s dip to white into the flashback.

### 2. 0:10–0:20, Eight months earlier: snap

- **Clip:** `footage/02.Person_photographing_room_and_de…_f60967ad_720p.mp4`, in clip 0.0–10.0 s.
- **Expect:** sunny, warm room. She snaps the sofa at 0–1 s, the TV at 2–3 s and the serial sticker on the laptop's
  underside at 4–5 s. From 6 to 10 s, the NAS on the wall shelf, its screen lit. No speech.
- **Overlay:** `tag-8-months-earlier.png` 0:10.0–0:12.8, top left. `cap-02-snap.png` 0:12.8–0:19.6, lower left ("Just
  snap your things. / Room photos and a few labels. / Your phone backs them up to your own NAS."). The last line
  should still be on screen when the NAS fills the frame at about 0:17.
- **Out:** hard cut.

### 3. 0:20–0:30, Eight months earlier: ask once

- **Clip:** `footage/03.scene/03.Homeowner_builds_home_inventory_2c434d50_720p.mp4`, in clip 0.0–10.0 s.
- **Expect:** 0–2.5 s, the homeowner on the sofa with the laptop says the line. 3–6.8 s, the NAS on the shelf;
  item cards (sofa, TV, laptop) and receipt cards rise and connect. 7–10 s, back on the laptop, with a green check
  mark on its screen at about 8 s. Known flaw: the NAS here has five bays and a garbled logo; blur the logo if it
  reads as a word.
- **Dialogue:** the homeowner, in the clip at 1.5–3.5 s.
- **Overlay:** `sub-03-build-inventory.png` 0:21.4–0:23.8, bottom centre. `cap-03-ask-once.png` 0:24.0–0:29.8, lower
  left. `ui-03-chat.png` 0:26.8–0:29.8, top right. Start the chat panel only after the cards: from 3 to 6.8 s it would
  cover the NAS and the receipt cards on the right.
- **Out:** hard cut on the sound of rain.

### 4. 0:30–0:40, Now: it's already there

- **Clip:** `footage/05.Homeowner_sending_document_on_phone_5e7c99d0_720p.mp4`, in clip 0.0–10.0 s. The file numbered
  `05` plays fourth because the claim pack has to be sent before the insurer replies.
- **Expect:** 0–3.5 s, on the phone with eyes closed, the wet sofa behind her. 4–6.5 s, over the shoulder: a list
  with photo thumbnails scrolls. At about 7 s, a check mark (sent). 8–10 s, profile, relaxed.
- **Dialogue:** the homeowner, in the clip at 1.5–3.5 s.
- **Overlay:** `tag-now.png` 0:30.0–0:32.5, top left. `sub-04-sending.png` 0:31.4–0:33.8, bottom centre.
  `ui-04-phone-in-frame.png` 0:34.0–0:39.8, top right: the readable claim pack beside the blurred phone in the shot.
  If you can corner-pin, use `ui-04-phone-screen.png` on the phone itself from 0:34.0 to 0:36.5 instead (the phone
  moves after that). `cap-04-already-there.png` 0:35.5–0:39.8, lower left, landing near the share tap.
- **Out:** hard cut.

### 5. 0:40–0:50, Now: that's everything

- **Clip:** `footage/04.Homeowner_listens_to_phone_call_357ee84e_720p.mp4`, in clip 0.0–10.0 s.
- **Expect:** 0–5 s, on the phone by the dining table, smiling. 5–6 s, she sits down. 7–10 s, she looks at the phone.
- **Dialogue:** the insurer, in the clip at about 2.5–7.0 s.
- **Overlay:** `sub-05-everything.png` 0:42.4–0:47.2, bottom centre. `cap-05-minutes.png` 0:47.4–0:50.0, lower left.
- **Out:** 0.4 s dissolve (time passes).

### 6. 0:50–0:55, Weeks later: the loop

- **Clip:** `footage/06.Delivery_people_set_up_sofa_d3b02f47_720p.mp4`, in clip 0.0–5.0 s. The same take carries on
  into row C. Fallback take: `footage/Delivery_people_set_up_sofa_84b19b6b_720p.mp4`; its shelf has readable fake
  book titles, so blur them.
- **Expect:** 0–2 s, two movers set down the new sofa. 3–5 s, the homeowner photographs the sofa and the receipt.
  At about 5 s, the camera pans to the NAS.
- **Overlay:** `tag-weeks-later.png` 0:50.0–0:52.5, top left. `cap-06-snap-new.png` 0:52.0–0:55.2, lower left, on the
  photo moment.
- **Out:** no cut (the take continues into row C).

### C. 0:55–1:00, Close

- **Clip:** the same take, in clip 5.0–10.0 s. The pan settles on the NAS by about 6 s. Fallback: hard cut at 0:56.0
  to `overlays/end-card-full.png` (opaque, its own NAS image).
- **Expect:** the NAS on the shelf in the right half of the frame, plain wall on the left.
- **Overlay:** `opener-closer/animated/mp4/close-overlay.webm` (transparent, 4.0 s) 0:56.0–1:00.0. It animates in
  and ends on the same frame as `end-card-overlay.png`, which is the static fallback (8-frame fade in). Start either
  no earlier than 0:56: during the pan the title sits on top of the NAS. Alternative ending: cut at 0:56.0 to
  `opener-closer/animated/mp4/close-full.mp4` (6.0 s, its own NAS and proof pills), which makes the promo 62 s long.
  See `opener-closer/animated/README.md`.
- **Out:** 0.3 s fade to black at 0:59.7.

## Before editing

- Timeline 1920x1080, 24 fps. Every take except row 1 is 720p; scale it to fill the frame. If the generator offers a
  1080p export of a chosen take, use it.
- Give every overlay a 6–8 frame fade in and out. Each zone holds one kind of overlay: time tag top left, chat or
  phone top right, story caption lower left, dialogue subtitle bottom centre.
- Each caption must stay up long enough to read twice. If a row feels crowded, drop the panel (chat or phone)
  before the caption, and the caption before the subtitle.
- Grade: cool blue for rows 1, 4 and 5 (Now), warm golden for rows 2 and 3 (Before), neutral bright for rows 6 and C
  (After).
- Sound: the generated ambience (rain, drip, shutter clicks, chimes, the send whoosh) plus the dialogue that passed
  the listen check. No music, or a CC0 track with its licence saved next to the project file.

## Text and claims

Every on-screen claim about the product traces to the Skill or the dry run:

| Text | Source |
|---|---|
| "Suggests items, reads serial numbers, matches the receipts it finds" | `skill/homeproof/SKILL.md`: photo-agent vision-vlm and vision-ocr steps, document-agent extract, then matching |
| "You review and approve" | `SKILL.md`: the user corrects the candidate list; `waiting_approval` comes before any file is saved |
| "Items, photos and receipts, room by room" | `SKILL.md`: the claim pack has "one section per room with each item, its source photo paths, its proof document path" |
| Phone panel "Receipt on NAS", "Share claim pack" | The claim pack lists the paths of the receipts on the NAS; it does not embed them. Sharing from a phone is staged; the on-screen chip says "Concept video". |
| "It joins the inventory on the next run" | `SKILL.md` repeat-run mode; verified in `docs/dry-run.md`, Run 2, 2026-10-26 |
| "Nothing uploaded to a cloud" | `SKILL.md`: all experts run on the NAS; files are read and saved on the NAS |
| Chat panel: 3 rooms, 35 items, 7 serial numbers, 8 matched | Dry-run inventory `testkit/household/Inventory/Home-Inventory.csv` (read by `tools/overlays.py`) |
| "Your phone backs them up to your own NAS" | A NAS feature, not part of the Skill. The Skill reads one folder per room; photos directly in the folder go under "Unsorted" (`SKILL.md` step 1). |
| "Minutes, not weeks", the insurer's lines | Story, not product claims; no timing was measured |

## Generation prompts (for re-generating a take)

The clips in `footage/` were made with Gemini Omni Flash from these prompts. Use them only to replace a take that
fails a check. Attach the listed reference images (in `refs/`) in the order given; the prompt calls them Image 1,
Image 2, and so on. If the tool takes a start frame, use the last frame of the previous clip in the same timeline.

### Style block (paste into every prompt)

> Cinematic, photoreal, shallow depth of field, 35mm lens look. The home: a bright modern American house with white
> walls, light grey wood-look vinyl floors, a mustard-olive velvet sofa, a round glass dining table with cream
> chairs, a chrome crystal-rod chandelier, a wooden wall shelf, and dark wood kitchen cabinets. No on-screen text, no
> logos on furniture, laptops, phones or appliances, no subtitles, no music.

### Character block (paste into every prompt)

> The homeowner: a person in their early 30s, short dark hair, light grey knit sweater, dark jeans, calm and practical.

### Row 1: the leak

**Attach:** Image 1 = `11-home-dining-living.jpg`, Image 2 = `12-home-chandelier.jpg`

> [Style block] [Character block] Rainy evening, cool blue window light, warm lamps. The room is the one in Image 1,
> with the chrome chandelier from Image 2. Water drips steadily from a dark stain in the white ceiling onto a
> mustard-olive velvet sofa and a soaked rug below it; a TV on a low stand nearby is wet. The homeowner stands in the
> middle of the room holding a phone to their ear, staring at the damage. After five seconds, a muffled, polite voice
> from the phone says: "To open the claim, we'll need a list of everything damaged, with proof of purchase." The
> homeowner closes their eyes for a second. Slow handheld push-in toward the homeowner's face. Ambient sound:
> dripping water, rain outside.

### Row 2: snap

**Attach:** Image 1 = `11-home-dining-living.jpg`, Image 2 = `17-label-laptop-serial.png`, Image 3 =
`01-idx6011-pro-front.jpg`, Image 4 = `13-home-bookshelf.jpg`

> [Style block] [Character block] Sunny morning, warm golden light, relaxed mood. The same room as Image 1, dry and
> tidy, with a brand-new mustard-olive velvet sofa. The homeowner, coffee in one hand, casually snaps a phone photo of
> the sofa, then of the TV, then turns a plain silver laptop with no logo over and photographs a small white
> serial-number sticker like Image 2, with the text soft and unreadable. Each shot takes a second, no effort. Final
> beat: the grey six-bay NAS from Image 3, exactly six numbered drive bays and a small vertical screen on the right,
> sitting on the wooden wall shelf from Image 4, its screen softly lighting up. Smooth tracking shot. Ambient sound:
> shutter clicks, birdsong. No speech.

### Row 3: ask once

**Attach:** Image 1 = `01-idx6011-pro-front.jpg`, Image 2 = `13-home-bookshelf.jpg`, Image 3 = `19-receipt-photo.jpg`

> [Style block] [Character block] Same day, warm evening lamp light. The homeowner sits on the mustard-olive velvet
> sofa with a plain silver laptop with no logo on the lid and says casually: "Build my home inventory." Cut to the NAS
> from Image 1, exactly six numbered drive bays and a small vertical screen on the right, on the wooden wall shelf from
> Image 2: its drive LEDs blink, and soft translucent glowing cards rise around it: small photo cards of a sofa, a TV
> and a silver laptop, each framed by a thin teal outline, and small white paper receipt cards like Image 3 with
> unreadable text. Thin teal light lines connect each item card to a receipt card, one after another. Cut back: the
> homeowner glances over a list on the laptop, nods, and taps a key to confirm; a green check mark appears. Slow, calm
> camera. Ambient sound: low hum, soft chimes as each line connects.

### Row 4: it's already there

**Attach:** Image 1 = `11-home-dining-living.jpg`, start frame = last frame of row 1 (optional)

> [Style block] [Character block] Rainy evening again, cool blue light, water still dripping onto the wet sofa in the
> background of the room from Image 1. The homeowner, phone at their ear, opens their eyes, steadies, and says calmly
> into the phone: "Give me a second… sending it now." They lower the phone, scroll through a tidy document with small
> photo thumbnails next to rows, and tap share; a check mark appears. Their shoulders relax. Close-up over the
> shoulder, phone screen soft and out of focus. Ambient sound: dripping, rain, a soft whoosh as the file sends.

### Row 5: that's everything

**Attach:** Image 1 = `11-home-dining-living.jpg`, start frame = last frame of row 4 (optional)

> [Style block] [Character block] Same rainy evening, same room. The homeowner holds the phone to their ear and
> listens. The voice from the phone, surprised and warm: "Sofa, TV, soundbar… receipts, serial numbers. That's
> everything we need." The homeowner exhales and smiles slightly, then sits down on a dry dining chair from Image 1,
> the chandelier glowing above. Slow push-in, then hold. Ambient sound: rain easing.

### Rows 6 and C: the loop and the close

**Attach:** Image 1 = `11-home-dining-living.jpg`, Image 2 = `01-idx6011-pro-front.jpg`, Image 3 = `13-home-bookshelf.jpg`

> [Style block] [Character block] Bright daylight weeks later, the ceiling repaired, the room from Image 1 clean. Two
> delivery people set down a brand-new mustard-olive velvet sofa in its place and walk out of frame. The homeowner,
> holding a single folded paper receipt that came with the delivery, smiles, steps back, raises a phone in both hands
> and photographs that same new sofa, the one the movers just set down, framing the whole sofa on the phone screen.
> Then the homeowner holds the paper receipt flat in one hand, lowers the phone over it and takes a close-up photo of
> the receipt, with its text soft and unreadable. Two photos only: the new sofa, then its receipt; nothing else is
> photographed. The camera drifts past them to the NAS from Image 2 on the wooden wall shelf from Image 3, its small
> screen glowing softly. Plain spines on the books, no titles. The final 4 seconds hold still on the NAS and the sunny
> room, with empty wall on the left of the frame for a title. Ambient sound: room tone, two shutter clicks, no speech.

## Reference images (`refs/`)

| File | Shows | Used in |
|---|---|---|
| `01-idx6011-pro-front.jpg` | iDX6011 Pro, 3/4 front view | Rows 2, 3, 6 (**the NAS**); end card |
| `04-touch-display.jpg`, `08-idx-series-banner.jpg` | Front view with touch screen; NAS on a desk in a warm room | Extra NAS references if the shape drifts |
| `11-home-dining-living.jpg` | Glass dining table, cream chairs, grey floor | Rows 1, 2, 4, 5, 6 (**the room**) |
| `12-home-chandelier.jpg` | Chrome chandelier | Row 1 |
| `13-home-bookshelf.jpg` | Wooden wall shelf | Rows 2, 3, 6 (where the NAS sits) |
| `17-label-laptop-serial.png` | Fictional "Lumen Nova 15" serial sticker | Row 2 |
| `19-receipt-photo.jpg` | Fictional "Aerion Store" receipt | Row 3 |
| `02-…`, `03-…`, `05-…`–`09-…`, `14-…`–`16-…`, `18-…` | Spare NAS, UGOS and home images | Spare |

The UGREEN images are press images from the iDX series launch at CES 2026 (`refs/SOURCES.md`). Images `11`–`19` are
yours, from the test kit.

## Fixes for common generation problems

| Problem | Fix |
|---|---|
| NAS shape drifts (wrong bay count, no screen) | Put `01-idx6011-pro-front.jpg` first and keep "exactly six numbered drive bays, small vertical screen on the right". Keep the NAS small in frame. |
| A real logo appears (laptop, phone, TV) | Pick another take; keep "no logo" next to the object in the prompt; blur in the editor as a last resort. |
| Speech garbled or mistimed | Generate with "ambient sound only, no speech"; the subtitles carry the line. |
| Gibberish text on books or devices | Keep "plain spines, no titles"; blur whatever remains. |
| Room or person changes between clips | Always include `11-home-dining-living.jpg`; keep both blocks word for word; use start frames. |

## Do not

- Use a take with a recognisable brand mark (the Apple-logo takes listed in the notice).
- Show a story caption and a dialogue subtitle at the same moment.
- Put the chat panel over the NAS-and-cards shot in row 3.
- Add music without a licence file.
- Show "Receipt attached", or any wording that says the claim pack contains the receipts.
- Drop `tag-concept.png` from rows 1 to 6.

## Edit checklist

- [ ] Listen check of the four lines in the clips; mute any that don't match.
- [ ] Overlays placed from the Timeline; every text readable twice before it fades.
- [ ] `tag-concept.png` on screen 0:00–0:55.
- [ ] Watch once with the sound off: the story must still be clear.
- [ ] 0.25x scrub for readable fake text and logos; blur.
- [ ] Export 1080p 16:9, H.264, at most 60.5 s. A 9:16 cut needs its own overlay layout, which is not made yet.
- [ ] Upload `overlays/captions.srt` as English captions.
- [ ] Description: "Concept video. AI-generated footage; product images © UGREEN. Real NAS demo: [link]."
