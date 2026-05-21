# Changelog

## [1.1.0] — 2026-05-22

### Added — Universal Frontmatter Convention (synced mit Business AOS v4.1)

- `_rules.md` §1a — Core 9 Properties (note-type, status, business, area, tags, topics, projects, processed, note-to-ai).
- `.obsidian/types.json` — Property-Type-Mapping (19 Properties).
- `note-type` Wertebereich fuer Personal-Layer: task / note / decision / journal / meeting / habit / klarheitspause / synthesis / review / web-clip / inbox-item.

### Why

Shared Frontmatter-Convention zwischen Personal-AI (v1.1.0) und Business AOS (v4.1.0). Single Source of Truth: `business-aos/_system/_templates/frontmatter.md`. Damit funktionieren Web-Clipper-Templates und AOS-Skills konsistent ueber beide Workspaces.

## [1.0.0] — 2026-05-19

### Added

- Initial release. Personal layer extracted from `gerald-eder/agentic-os` v2.0.0 split.
- Folders: `profil.md`, `aufgaben/`, `notizen/`, `entscheidungen/`, `tagebuch/`.
- `personal-audit` skill for layer health-check.
- `bootstrap` playbook with folder-auto-rename.
- Optional sibling detection for `../Business AOS/`.
