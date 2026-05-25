---
type: folder-readme
scope: inbox
applies_to: INBOX/ — Second Brain
---

## What's here

Transient Capture-Layer. Alles was reinkommt aber noch nicht zugeordnet ist. Externe Tools (Openclaw, Voice-Memos, Browser-Clipper, manuelle Quick-Notes) landen hier roh.

## Sub-Folder

| Folder | Contents |
|---|---|
| `_files/` | Binaries: PDFs, Screenshots, Fotos, XLS, DOCX. Underscore-Prefix signalisiert System-Folder. |
| `voice/` | Voice-Memo Transkripte (Granola, Fireflies, Otter, Apple Voice Memos). Eine `.md` pro Memo. |
| `meetings/` | Rohe Meeting-Notes vor Triage. Nach Processing → `TAGEBUCH/` oder als Wikilink in `NOTIZEN/`. |
| `web/` | Web-Clippings, Article-Saves, Browser-Highlights. Markdown-Export von Reader-Apps. |
| (root) | Quick-Capture Markdown-Notes ohne klare Kategorie. |

## Frontmatter spec

```yaml
---
type: inbox-item
captured_from: openclaw | voice | web | manual | meeting
captured_at: 2026-05-20T18:30:00Z
processed: false
suggested_target: AUFGABEN | NOTIZEN | ENTSCHEIDUNGEN | TAGEBUCH | KONTEXT
tags: []
---
```

## Filename convention

`{YYYY-MM-DD}-{HHMM}-{slug}.md` fuer Timeline-Sort.

Binaries in `_files/`: Originalname behalten, oder `{YYYY-MM-DD}-{slug}.{ext}`.

## Triage-Rule

INBOX hat Halbwertszeit. Items >7 Tage ohne Triage gelten als "lost". Weekly-Review leert INBOX.

Triage = Datei in den passenden typed Folder verschieben:
- Konkrete Action → `AUFGABEN/offen/{slug}.md`
- Decision-Record → `ENTSCHEIDUNGEN/{date}-{slug}.md`
- Reflexion / Synthesis → `NOTIZEN/{slug}.md`
- Tagesnotiz / Journal → `TAGEBUCH/{date}.md` (append)
- Framework / Konzept → `REFERENZEN/{framework}.md`
- Personal-Kontext-Update → `KONTEXT/{topic}.md`

Binaries die zu einer Note gehoeren: in `_attachments/` Sub-Folder der jeweiligen Note.

## Anti-Patterns

- KEIN langfristiges Storage hier. INBOX ist transient.
- KEIN Self-Reply ("Inbox bearbeiten" als Task im INBOX). Triage = move out.
- KEIN Auto-Routing per AI ohne Operator-Review. Triage ist bewusste Klassifikation.
- KEIN paralleler `raw/` Folder. INBOX IST der Raw-Layer.
