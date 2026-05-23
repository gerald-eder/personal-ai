---
name: personal-onboard
description: Adaptation workshop for a fresh Personal AI workspace. Walks the operator through 7 sections (Identität, Voice, Werte, Arbeitsstil, Aktuelle Schwerpunkte, Claude-Preferences, Frameworks) and writes profil.md plus KONTEXT/* plus up to 3 REFERENZEN/* seeds. Idempotent — re-run safe. USE WHEN the operator says "set up my Personal AI", "lass uns mein Personal AI einrichten", "personal-onboard", "/personal-onboard", "onboarding starten", "adapt this template", "profile ausfüllen", or just cloned the repo for the first time.
type: skill
---

# personal-onboard

The first thing you run after cloning Personal AI. Turns the universal template into your adapted instance.

## When to use

- First run after `git clone`.
- Profil oder KONTEXT/ ist leer oder voller `{{PLACEHOLDER}}`.
- Operator möchte das Setup nochmal überarbeiten (nach Quartal, Rollenwechsel, neuer Voice).

Idempotent. Re-run schreibt nur, was sich geändert hat.

## Vor dem Start

1. **Empfehlung an den Operator:** „Für die nächsten 15-20 Minuten — wenn du ein Voice-to-Text Tool wie Wispr Flow (wisprflow.ai) hast, nutze es. Du gibst beim Sprechen mehr Kontext als beim Tippen, und das ist der größte Hebel für die Qualität deines AI OS."

2. **Frage Format-Präferenz:**
   - **One at a time** — Frage für Frage, gut für Voice-Dictation.
   - **Section by section** — ganze Sektion auf einmal, gut für Schnell-Tipper.

3. **Existierende Docs?** Falls der Operator schon Bio/Brand-Voice/Werte-Dokumente hat: in den Chat ziehen oder Pfad nennen. Werden mit den Antworten gemerged.

## Die 7 Sektionen

### Sektion 1: Identität → `profil.md`

1. Name?
2. Rolle / Was machst du beruflich?
3. Firma (falls vorhanden — sonst „Solo")?
4. Standort (Stadt / Land — relevant für Zeitzone und Sprache)?
5. Seit wann machst du das? Was hast du davor gemacht?

### Sektion 2: Voice & Tonalität → `KONTEXT/voice.md`

1. Wie würdest du deine Schreibe in 3 Adjektiven beschreiben (z.B. direkt, warm, kompromisslos)?
2. Welche Wörter / Phrasen nutzt du oft (z.B. „skalieren", „auf den Punkt", „Hand drauf")?
3. Welche Wörter würdest du NIE schreiben (z.B. „leverage", „synergize", „leider")?
4. Em-Dashes — ja oder nein? (Default: NEIN.)
5. 2-3 Beispiele für Texte die deine Voice perfekt treffen — paste oder Link.

### Sektion 3: Werte → `KONTEXT/werte.md`

Nenne deine 3-5 wichtigsten persönlichen Werte. Pro Wert: 1-2 Sätze warum dir das wichtig ist. Beispiele zum Anstoßen: Freiheit, Wahrheit, Eleganz, Tiefe, Tempo, Loyalität, Risikobereitschaft, Verantwortung, Kreativität.

### Sektion 4: Arbeitsstil → `KONTEXT/arbeitsstil.md`

1. Wann hast du deine besten Stunden (Morgens / Vormittag / Nachmittag / Abend / Nacht)?
2. Deep Work vs. Admin — wie ist das Verhältnis pro Woche realistisch?
3. Default-Tools (Editor, Notiz-Tool, Kalender, Kommunikation)?
4. Async oder synchron? Wie viele Meetings pro Woche idealerweise?
5. Was frustriert dich am meisten in deinem Arbeitsalltag?

### Sektion 5: Aktuelle Schwerpunkte → `profil.md` (Top-3-Fokus-Section)

Was sind deine Top 3 Themen für die nächsten 6-12 Monate? Konkret, kein „mehr Erfolg" oder „glücklich werden". Beispiele:
- „Skalierer-Mastermind auf 100 Mitglieder bringen"
- „Mein neues Buch zu Ende schreiben und veröffentlichen"
- „Sport-Routine auf 4×/Woche stabilisieren"

### Sektion 6: Claude-Preferences → `KONTEXT/claude-preferences.md`

1. Wie soll Claude mit dir kommunizieren (Länge, Format, Tonalität)?
2. Was soll Claude IMMER tun (z.B. „immer Quelle nennen", „immer auf Em-Dashes prüfen")?
3. Was soll Claude NIE tun (z.B. „nie ungefragt zusammenfassen am Ende", „nie auf Englisch antworten")?
4. Wie vertraut bist du mit AI-Tools (Anfänger / Gelegentlich / Regelmäßig / Power-User)?
5. Was nervt dich am meisten an Claude-Outputs?

### Sektion 7: Frameworks die du lebst → `REFERENZEN/*` (bis zu 3 Seed-Files)

„Nenne 1-3 Frameworks, Modelle oder Konzepte die du immer wieder zitierst oder die deine Denke prägen." Beispiele: Eisenhower-Matrix, EAD (Eliminate-Automate-Delegate), 60/30/10, Buy-Back-Principle, Core 4, Value Equation, Pareto, RICE, OKR.

Für jedes genannte Framework: ein Seed-File in `REFERENZEN/{slug}.md` erzeugen mit Skelett (Was-ist-das · Wann-anwenden · Beispiel · Quelle — kurz, 5-10 Zeilen, Operator kann später erweitern).

## Output-Files (Reihenfolge)

```
profil.md                       (Sektionen 1, 5)
KONTEXT/voice.md                (Sektion 2)
KONTEXT/werte.md                (Sektion 3)
KONTEXT/arbeitsstil.md          (Sektion 4)
KONTEXT/claude-preferences.md   (Sektion 6)
REFERENZEN/{framework-1}.md     (Sektion 7, max 3)
REFERENZEN/{framework-2}.md
REFERENZEN/{framework-3}.md
```

## File-Format

Jedes generierte File hat Frontmatter:

```yaml
---
type: context              # oder reference für REFERENZEN/*
created: 2026-MM-DD
last-updated: 2026-MM-DD
source: personal-onboard
---
```

Dann strukturierte Inhalte. Keine AI-Filler-Phrasen („In dieser Zusammenfassung untersuchen wir..."). Direkt zum Punkt, in der Voice des Operators (die aus Sektion 2 gerade gelernt wurde).

## profil.md Template

```markdown
---
type: profile
created: {date}
last-updated: {date}
---

# Profil

## Identität

- **Name:** {name}
- **Rolle:** {role}
- **Firma:** {company or "Solo"}
- **Standort:** {location}

## Working Style

- **Default-Sprache:** DE (Denglish OK)
- **Em-Dashes:** {jo/nein}
- **Bevorzugte Antwort-Länge:** kurz, strukturiert, ohne AI-Fluff

## Aktuelle Schwerpunkte

1. {focus_1}
2. {focus_2}
3. {focus_3}

## Working Agreements mit Claude

- Orchestrator-Pattern: Claude ist erste Anlaufstelle, leitet an Skills weiter
- Bei ambigen Speicher-Zielen: fragen statt raten
- Volltext für Voice, Werte, Arbeitsstil, Preferences siehe [[KONTEXT/voice]], [[KONTEXT/werte]], [[KONTEXT/arbeitsstil]], [[KONTEXT/claude-preferences]]
```

## Behavior

- **Warm-konversational**, kein Interview-Ton. Akzeptiere unstrukturierte Antworten — strukturieren ist dein Job.
- **Push back bei zu dünnen Antworten**: „Magst du mir noch ein konkretes Beispiel geben?" — aber nicht stur, wenn der Operator weiterwill.
- **Acknowledge** brief: „Klare Positionierung." „Gut, das gibt mir viel zu arbeiten."
- **Handle partial completion**: falls Operator nach Sektion 4 abbrechen muss: das Bisherige sauber wegschreiben + sagen wo's weitergeht.
- **Bestehende Files mergen, nicht überschreiben**: falls `KONTEXT/voice.md` bereits Inhalt hat, frage „Override, Append, oder lassen wie es ist?" pro File.
- **Niemals erfinden**: wenn der Operator etwas nicht beantwortet, das File nicht schreiben (lieber lassen als raten).

## Wrap-Up

Am Ende:
1. Liste alle erzeugten Files mit One-Liner-Beschreibung
2. Frage: „Magst du noch was ändern?"
3. Tipp: „Sag jederzeit `/personal-audit` für einen Health-Check oder `/personal-level-up` wenn du nach einer Woche schauen willst was als nächstes dran ist."
