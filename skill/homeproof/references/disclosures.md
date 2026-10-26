# Disclosures

## Package contents

- `SKILL.md` — the only required entry point. Its frontmatter (`name`, `description`) is the manifest.
- `references/readme.md` — user guide.
- `references/matching-rules.md` — how items are matched to proof and valued.
- `references/output-templates.md` — layouts of the four generated files.
- `references/disclosures.md` — this file.

The package contains no code, scripts, binaries, models, credentials, personal data, or downloads.

## Dependencies

- UGREEN AI NAS running UGOS with the Uliya assistant and the registered experts `file-agent`, `photo-agent`, `document-agent`, and `knowledge-agent`.
- Capabilities used, as published in the UGOS capability catalog version 2.0.0: `ug-filesystem`, `ug-filemgr`, `ug-photo`, `ug-document`, `ug-knowledge`.
- No third-party SDKs, APIs, services, or data. No network access is made by the Skill.

## Third-party components and licenses

None.

## AI models

The Skill is designed for the NAS's local models (vision, OCR, document extraction). No external model service is required or called.

## Development tools

- UGOS Skill Creation Tool (uliya-skill-kit, capability catalog 2.0.0), provided by UGREEN for the Hackathon, used for the capability catalog and the static checker.
- Claude Code (Anthropic) was used as the AI assistant to draft and revise the Markdown, as the Starter Kit describes.
- Synthetic test data (sample invoices, a warranty certificate, label images) was generated locally for rehearsal and is not part of this package.

## Data handling

- Original photos and documents are read only; they are never moved, renamed, modified, or deleted.
- Only the `Inventory` output folder is created and only the four named files are written, each after platform approval.
- All processing and all output stay on the NAS.

## Status

Passes the official static checker (uliya-skill-kit) with 0 errors and 0 warnings. Rehearsed in a local dry run with real room photos and synthetic receipts. Not yet validated on a UGREEN AI NAS; validation is planned for the finalist test day.
