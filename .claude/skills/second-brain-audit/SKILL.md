---
name: second-brain-audit
description: Quick health-check of the Second Brain workspace. Scores 5 dimensions (profile, kontext, tasks, journal, notes) and returns a brief report with gap-list. Use when the operator says "audit", "second-brain-audit", "health check", "wie steht mein Second Brain", "sanity check", or wants to know what is missing.
type: skill
---

# second-brain-audit

Lightweight health-check of the Personal AI layer.

## Scoring Dimensions

1. **Profile** — is `profil.md` filled? (>= 100 words, sections present, no `{{PLACEHOLDER}}` left)
2. **Kontext** — is `KONTEXT/` populated? (at least 2 of: werte.md, voice.md, arbeitsstil.md, claude-preferences.md, each >= 50 words)
3. **Tasks** — are tasks being tracked? (any files in `AUFGABEN/offen/` or `AUFGABEN/in-arbeit/`; ratio of done vs open)
4. **Journal** — is the journal current? (at least one `TAGEBUCH/` entry in last 7 days)
5. **Notes** — is the operator capturing notes? (>= 1 file in `NOTIZEN/`)

Each dimension scores 0-2 (0 missing, 1 weak, 2 healthy). Max score: 10.

**Gap-list hints to surface:**
- If Profile + Kontext both 0: recommend `/second-brain-onboard` to seed the workspace.
- If Kontext partial: suggest the missing `KONTEXT/` files explicitly.
- If Notes >= 3 but no REFERENZEN/: maybe operator should promote a recurring concept to a framework reference.

## Usage

```bash
python .claude/skills/second-brain-audit/audit.py
```

Output: JSON with per-dimension score, total score, gap-list.

## Example Output

```json
{
  "profile": 2,
  "tasks": 1,
  "journal": 0,
  "notes": 2,
  "total": 5,
  "max": 8,
  "gaps": [
    "Journal: kein Eintrag in den letzten 7 Tagen. Empfehlung: heute Abend TAGEBUCH/{today}.md schreiben."
  ]
}
```