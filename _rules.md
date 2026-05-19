# Personal AI Rules

Behavioral rules for any AI agent working in this Personal AI workspace.

## 1. Obsidian Syntax

- Wikilinks for entities: `[[notizen/some-thought]]`, `[[entscheidungen/2026-05-19-laptop-kauf]]`.
- Callouts sparse.
- Frontmatter mandatory:

```yaml
type: task | note | decision | journal | ...
status: ...
tags: [tag1, tag2]
created: YYYY-MM-DD
```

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
