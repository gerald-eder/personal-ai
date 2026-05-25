---
type: folder-readme
scope: personal/kontext
---

## What's here

Stabile persönliche Wahrheit. Was sich selten ändert: Werte, Voice, Stil, Präferenzen. Wird beim Onboarding via `second-brain-onboard` Skill befüllt.

## Empfohlene Files

| File | Inhalt |
|---|---|
| `werte.md` | Persönliche Kernwerte (3-5) mit kurzer Erklärung pro Wert |
| `voice.md` | Wie du schreibst (Tonalität, abgelehnte Wörter, typische Wendungen, 2-3 Voice-Beispiele) |
| `arbeitsstil.md` | Wie du arbeitest (Deep-Work-Zeiten, Async vs Sync, Tool-Stack, Default-Sprache) |
| `claude-preferences.md` | Wie Claude mit dir arbeiten soll (always-do, never-do, Format-Vorlieben) |
| `ziele.md` | Persönliche Ziele 6-12 Monate (nicht firmenbezogen — die leben im Company Brain) |

## How to use

- Frontmatter: `type: context`, `created:`, `last-updated:`
- Inhalte sind stabil — nicht für täglichen Status, sondern für Long-Form Beschreibung.
- Wikilinks erlaubt zu `[[REFERENZEN/...]]` und `[[profil.md]]`.
- Bei Änderung: `last-updated:` Feld aktualisieren.

## Difference to `profil.md`

`profil.md` ist die ultra-kompakte Identity-Card (Name, Rolle, Top-3-Fokus). `KONTEXT/` ist die ausführliche Tiefe — alles was Claude in einer Session zitieren würde wenn es um deine Voice, deine Werte, dein Arbeitsstil geht.
