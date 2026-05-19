---
name: personal-audit
description: Quick health-check of the Personal AI workspace. Scores 4 dimensions (profile completeness, task discipline, journaling cadence, note volume) and returns a brief report with gap-list. Use when the operator asks for status, sanity-check, or wants to know what is missing.
type: skill
---

# personal-audit

Lightweight health-check of the Personal AI layer.

## Scoring Dimensions

1. **Profile** — is `profil.md` filled? (>= 100 words, sections present)
2. **Tasks** — are tasks being tracked? (any files in `aufgaben/offen/` or `aufgaben/in-arbeit/`; ratio of done vs open)
3. **Journal** — is the journal current? (at least one `tagebuch/` entry in last 7 days)
4. **Notes** — is the operator capturing notes? (>= 1 file in `notizen/`)

Each dimension scores 0-2 (0 missing, 1 weak, 2 healthy). Max score: 8.

## Usage

```bash
python .claude/skills/personal-audit/audit.py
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
    "Journal: kein Eintrag in den letzten 7 Tagen. Empfehlung: heute Abend tagebuch/{today}.md schreiben."
  ]
}
```