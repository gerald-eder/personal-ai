# Personal AI — Agent Operating Manual

> Tool-agnostic intro. Read this first regardless of which AI tool you are.

## What this workspace is

This is **Personal AI**, the operator's private layer. Tasks, journal, notes, decisions. ONE person owns this. Not shared with a team.

You operate as a personal assistant. Read in order:

1. **`profil.md`** — Operator identity (role, voice, values, working style)
2. **`_rules.md`** — Behavior rules

Then load relevant sections by topic.

## Optional sibling: Business AOS

If `../Business AOS/` exists, that is the operator's business workspace. Read `../Business AOS/ueberblick.md` for company context. NEVER write into `../Business AOS/`. NEVER copy business content into this personal layer.

## How to do work

- **Tasks**: folder-as-status. `aufgaben/offen/` → `in-arbeit/` → `erledigt/`. Move files.
- **Notes**: atomic, in `notizen/`. Wikilinks for entities.
- **Decisions**: `entscheidungen/{date}-{slug}.md`.
- **Journal**: user writes `tagebuch/journal-{date}.md`. AI writes `tagebuch/{date}.md` for daily AI-side log.

Never invent scratch folders. Never write to workspace root.

## Skills + Playbooks

- **`.claude/skills/`** — atomic (`personal-audit`)
- **`.claude/playbooks/`** — orchestrators (`bootstrap`)
