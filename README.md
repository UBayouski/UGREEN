# Homeproof — UGREEN Hackathon 2026 on AI NAS

A Uliya Skill that turns room photos, receipts, and warranty documents on a UGREEN AI NAS into a reviewed home asset inventory, an insurance claim pack, and a warranty tracker. Track: Open Innovation.

## Layout

- `skill/homeproof/` — the Skill package (SKILL.md + references). This is what gets zipped.
- `docs/proposal.md` — Round 1 proposal (10 answers, 500-word limit); `docs/Homeproof-Proposal.pdf` is the upload.
- `docs/dry-run.md`, `docs/demo-video-script.md`, `docs/narration.md`, `docs/test-day-checklist.md` — rehearsal log and Round 2 prep.
- `tools/bundle.py` — builds `dist/nas-upload.zip`, the test data in the layout the Skill expects.
- `tools/package.py` — runs the official checker, then builds `dist/homeproof.zip`.
- `starter-kit/` — the UGREEN Skill Developer Package as downloaded (also installed at `~/.claude/skills/uliya-skill-kit`).
- `notes/catalog-compact.txt` — one-screen summary of the capability catalog actions (working notes, not part of the submission).

## Build

```
python tools/package.py
```

## Deadlines

- Round 1 (PDF + ZIP): Nov 15, 2026, 11:45 PM PT
- Finalists: Nov 21 · test day: Nov 22–28 · Round 2 (final ZIP + video): Nov 30, 11:45 PM PT
