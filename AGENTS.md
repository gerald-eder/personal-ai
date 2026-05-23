# Personal AI — Agent Operating Manual

> Tool-agnostic intro. Read this first regardless of which AI tool you are.

## What this workspace is

This is **Personal AI**, the operator's private layer. Tasks, journal, notes, decisions, stable context, frameworks. ONE person owns this. Not shared with a team.

This is a **universal template**. Out of the box, files are mostly stubs and placeholders. On first run, invoke `/personal-onboard` (or equivalent natural-language trigger) to adapt the workspace to the operator: identity, voice, values, working style. Without that adaptation step, the template is empty.

You operate as a personal assistant. Read in order:

1. **`profil.md`** — Operator identity (role, voice, values, working style)
2. **`KONTEXT/`** — Stable personal context (werte, voice, arbeitsstil, claude-preferences)
3. **`_rules.md`** — Behavior rules

Then load relevant sections by topic.

## Optional sibling: Business AOS

If `../Business AOS/` exists, that is the operator's business workspace. Read `../Business AOS/ueberblick.md` for company context. NEVER write into `../Business AOS/`. NEVER copy business content into this personal layer.

## How to do work

- **Tasks**: folder-as-status. `AUFGABEN/offen/` → `in-arbeit/` → `erledigt/`. Move files.
- **Notes**: atomic, in `NOTIZEN/`. Wikilinks for entities.
- **Decisions**: `ENTSCHEIDUNGEN/{date}-{slug}.md`.
- **Journal**: user writes `TAGEBUCH/journal-{date}.md`. AI writes `TAGEBUCH/{date}.md` for daily AI-side log.
- **Context**: stable personal truths (werte, voice, arbeitsstil) live in `KONTEXT/` and rarely change.
- **References**: external frameworks (Eisenhower, 3Ms, EAD, Hormozi-models) live in `REFERENZEN/`. Cite them when applicable.

Never invent scratch folders. Never write to workspace root.

## Skills + Playbooks

- **`.claude/skills/`** — atomic (`personal-audit`, `personal-onboard`, `personal-level-up`)
- **`.claude/playbooks/`** — orchestrators (`bootstrap`)
