# Changelog

## [1.2.0] — 2026-05-23

### Changed — UPPERCASE root folders + universal-template framing

- Renamed lowercase folders to UPPERCASE for visual consistency with Business AOS: `aufgaben/` → `AUFGABEN/`, `notizen/` → `NOTIZEN/`, `tagebuch/` → `TAGEBUCH/`, `entscheidungen/` → `ENTSCHEIDUNGEN/`. Sub-folder casing (offen/in-arbeit/erledigt/abgebrochen) bleibt lowercase.
- Reframed repo as **Universal Template + Adaptation Skill**. Out-of-box files are stubs; `/second-brain-onboard` adapts the template to the operator.
- Updated all path references in README, AGENTS.md, CLAUDE.md, _rules.md, bootstrap PLAYBOOK, and audit SKILL.

### Added — KONTEXT/ and REFERENZEN/

- **`KONTEXT/`** — stable personal truth (werte, voice, arbeitsstil, claude-preferences). Filled by `/second-brain-onboard`.
- **`REFERENZEN/`** — external frameworks that shape thinking (3Ms, EAD, Eisenhower, Hormozi-models). Cited by Claude when applicable.
- Both folders ship with a `CLAUDE.md` describing intended contents.

### Added + Renamed — Skills now `second-brain-*` prefixed

- **`second-brain-onboard`** (new) — adaptation workshop. 7-section intake → writes `profil.md` + `KONTEXT/*` + up to 3 `REFERENZEN/*` seeds. Idempotent.
- **`second-brain-audit`** (renamed from `personal-audit`) — health check now scores 5 dimensions (Profile + Kontext + Tasks + Journal + Notes). Max raised from 8 to 10. Profile dimension now detects `{{PLACEHOLDER}}` tokens. Python audit script + pytest suite updated to UPPERCASE paths and new dimension.
- Skill prefix `second-brain-` (vs Company Brain `aos-*`) mirrors the repo folder name for clear layer separation.

### Branding

- README and footer now attribute to skalierer.com (AgenticOS is a Skalierer product).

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
- `personal-audit` skill for layer health-check (renamed to `second-brain-audit` in v1.2.0).
- `bootstrap` playbook with folder-auto-rename.
- Optional sibling detection for `../Business AOS/`.
