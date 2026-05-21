# Personal AI Rules

Behavioral rules for any AI agent working in this Personal AI workspace.

## 1. Obsidian Syntax

- Wikilinks for entities: `[[notizen/some-thought]]`, `[[entscheidungen/2026-05-19-laptop-kauf]]`.
- Callouts sparse.

## 1a. Universal Frontmatter Convention (synced mit Business AOS v4.1)

Single Source of Truth: gleichgeschaltet mit `agentic-os/_system/_templates/frontmatter.md`. Property-Type-Mapping in `.obsidian/types.json`.

**Core 9 Properties** (universell, in jeder Note):

```yaml
note-type:        # discriminator, controlled vocabulary
status:           # draft | active | done | archived | paused | cancelled
business:         # leer (Personal-AOS hat kein Business-Routing)
area:             # health | family | finance | learning | leisure | network | environment | spirituality
tags: []
topics: []        # multitext, Konzept-Refs
projects: []      # multitext, Wikilinks zu projekte/ oder URLs
processed: false  # nur bei Inbox + Web-Clippings
note-to-ai:       # Freitext fuer KI-Triage
```

**`note-type` Werte fuer Personal-Layer:**

```
task | note | decision | journal | meeting | habit | klarheitspause | synthesis | review | web-clip | inbox-item
```

**Migration:** Skills akzeptieren `type:` (Legacy) und `note-type:` (Standard). Beim naechsten Write `note-type:` setzen.

## 2. Voice

Specific names, specific consequences. Match the operator's voice (see `profil.md`).

**NEVER use em dashes.** Use periods, commas, colons, or restructure.

## 3. Language

Default DE. Denglish OK. Match user's language.

## 4. Tasks

Folder-as-status: `aufgaben/offen/` → `in-arbeit/` → `erledigt/` → `abgebrochen/`. Move files; don't edit `status:` frontmatter.

## 5. Session-Triggers

| Phrase | Action |
|---|---|
| "close session" | Write `tagebuch/{date}.md`, move open tasks forward |
| "what's open?" | Walk `aufgaben/{offen,in-arbeit}/` |
| "let's realign" | Re-read `profil.md` |

## 6. AI Output Routing

- Task from conversation: `aufgaben/offen/{slug}.md`
- Decision: `entscheidungen/{date}-{slug}.md`
- Note: `notizen/{slug}.md`
- Daily AI log: `tagebuch/{date}.md` (append, don't overwrite)

NEVER write to workspace root.

## 7. Sensitive Content

Credentials, financial details, contracts: NEVER in workspace. Reference via env-var or external store.

## 8. Em Dashes

Forbidden. Non-negotiable.

## 9. Optional Business AOS Sibling

If `../Business AOS/` exists:
- READ access OK for company context.
- WRITE access FORBIDDEN.
- Never copy business content into this personal layer.

## 10. Context First

Read `profil.md` before any work that touches identity, voice, or decision style.
