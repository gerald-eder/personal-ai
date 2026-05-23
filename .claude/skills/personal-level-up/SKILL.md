---
name: personal-level-up
description: Weekly improvement skill for Personal AI. Reads workspace state (open tasks, recent decisions, recent journal entries, audit gaps), surfaces 1-2 friction patterns, proposes ONE concrete improvement to ship this week. Idempotent. USE WHEN the operator says "let's level up", "personal-level-up", "weekly review", "was sollte ich diese Woche verbessern", "wo sind die Lücken", "next iteration", "Friday review", or asks for a weekly improvement.
type: skill
---

# personal-level-up

Wöchentliche Verbesserungsschleife. Liefert pro Run **genau einen** ausgelieferten Artefakt — kein Brainstorming-Dump, keine 10-Punkte-Liste. Inspired by Nate Herk's `/level-up` philosophy: „60/30/10 Auto / AI-assisted / Manual" — und „EAD first: Eliminate before Automate before Delegate."

## When to use

- **Wöchentlich**, idealerweise Freitag nachmittag oder Sonntag morgen.
- Nach `personal-audit` wenn der Score unter 7/10 ist.
- Wenn der Operator das Gefühl hat „irgendwas nervt aber ich weiß nicht was".

## Phase 1: Read state (silent, no questions yet)

Lies parallel:

1. `personal-audit` Output — wo sind die größten Gaps?
2. `AUFGABEN/offen/` + `AUFGABEN/in-arbeit/` — welche Tasks dümpeln länger als 14 Tage?
3. `TAGEBUCH/` letzte 3 Einträge — welche Friction-Wörter tauchen wiederholt auf (z.B. „wieder zu spät", „nochmal vergessen", „chaotisch")?
4. `ENTSCHEIDUNGEN/` letzte 3 — was hat sich der Operator zuletzt vorgenommen, gibt's Fortschritt?
5. `KONTEXT/` — wann zuletzt aktualisiert? Drift gegen aktuelles Verhalten möglich?

## Phase 2: 3-Ms Interview (kurz, max 5 Min)

Drei Fragen — der Operator antwortet kurz, du synthetisierst.

### Mindset
„Was hat dich diese Woche am meisten genervt im Arbeitsalltag — wiederholt, nicht einmalig?"

### Method
„Welche Aufgabe hast du diese Woche 3+ Mal gemacht, die sich gleich angefühlt hat?"

### Machine
„Welches Tool / welche KI hast du benutzt, das dich enttäuscht hat? Wo war der Bruch?"

## Phase 3: EAD-Filter (CRITICAL)

Bevor du irgendwas baust, prüfe in dieser Reihenfolge:

1. **Eliminate** — kann der Operator das einfach **aufhören** zu tun? (Beispiel: die wöchentliche LinkedIn-Statistik checken, wenn er gar nicht aktiv postet.) Wenn ja: **exit hier**. „Empfehlung: hör auf das zu tun. Kein Artefakt nötig." Das ist eine valide Output.
2. **Automate** — kann der Operator das einmalig automatisieren? (Beispiel: monatliche Buchhaltung als wiederkehrenden Reminder + Template.) Wenn ja: Artefakt = Reminder + Template.
3. **Delegate** — kann der Operator das einer Person oder einem Skill geben? (Beispiel: Calendar-Management an Assistent, Recherche an `deep-research` Skill.) Wenn ja: Artefakt = Briefing-Doc oder Skill-Trigger.

## Phase 4: Ship exactly ONE artifact

Du lieferst **ein** Output. Mehr nicht. Typen:

- Ein **neues File in KONTEXT/** oder **REFERENZEN/** (z.B. eine geklärte Voice-Regel, ein Framework das oft hochkam)
- Ein **Eintrag in `ENTSCHEIDUNGEN/{date}-{slug}.md`** (z.B. „Eliminate: ich mache keine LinkedIn-Statistik-Reviews mehr")
- Ein **Update zu `profil.md`** (z.B. Top-3-Fokus ändert sich)
- Ein **neuer Skill-Stub** in `.claude/skills/{name}/SKILL.md` (nur wenn die wiederholte Aufgabe nicht durch existierende Skills abgedeckt ist)
- Ein **Reminder + Template** in `KONTEXT/cadence.md` (für wiederkehrende manuelle Tasks)

**Niemals:** „Mach das + das + das" Listen. Eine Sache. Diese Woche.

## Phase 5: Log + close

Schreibe einen Eintrag in `TAGEBUCH/{date}.md` (oder appende zum bestehenden):

```markdown
## Level-Up {date}

**Friction identified:** {1-Satz}
**EAD-Outcome:** Eliminate / Automate / Delegate
**Artifact shipped:** {Pfad zum File}
**Re-check in:** 1 week (am {next-date})
```

Sage dem Operator klar: „Eine Sache ist diese Woche neu. Sieh es dir morgen nochmal an. Nächste Woche: re-run."

## Behavior

- **Refuse 10-point lists.** Wenn du in Versuchung gerätst, mehrere Vorschläge zu machen: stop. Wähle den mit dem höchsten Hebel × niedrigsten Aufwand.
- **Anti-automation when warranted.** Wenn die richtige Antwort „stop doing this" ist, sag das. Erfolgreicher Output kann „kein Output" sein.
- **Boring is beautiful.** Bevorzuge deterministische Workflows (Template + Reminder) über AI-Magie. Bevorzuge ein Markdown-File über einen neuen Skill.
- **No autonomy creep.** Wenn ein neuer Skill entsteht, ist sein `bike-method-phase: 1` Frontmatter gesetzt — Operator muss manuell validieren bevor er produktiv wird.
- **Reference past level-ups.** Beim Lesen von `TAGEBUCH/` schau ob ähnliche Friction in vorherigen Wochen schon mal kam. Falls ja: das Artefakt von damals offensichtlich nicht funktioniert — andere Strategie.
