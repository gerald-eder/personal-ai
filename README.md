<!--
Personal AI v1.2.0 — © 2026 Gerald Eder · skalierer.com
Licensed under MIT License — see LICENSE
-->

# Personal AI

**Dein privater AI-Layer.** Ein universal Template — Markdown-Ordner-Struktur, die deiner KI ab Tag 1 sagt: wer du bist, wie du sprichst, was du entscheidest, wie du arbeitest.

Klone das Repo, öffne es in deinem AI-Tool, starte `/personal-onboard`. In 15-20 Minuten ist das Template an dich angepasst und deine KI arbeitet wie ein Kollege, der dich schon ein halbes Jahr kennt.

Teil des [AgenticOS](https://github.com/gerald-eder/AgenticOS) Stacks von [skalierer.com](https://skalierer.com).

---

## Was Personal AI ist

Universal Template + Adaptation Skill. Aus dem Karton sind die Files Stubs. Nach `/personal-onboard` werden sie zu deinem persönlichen Kontext.

```
Universal Template  ─[ /personal-onboard ]─>  Deine adaptierte Instanz
```

Drinnen liegen 7 Bereiche:

| Bereich | Was drin lebt |
|---|---|
| **`profil.md`** | Identity-Card: Name, Rolle, Top-3-Fokus (kompakt) |
| **`KONTEXT/`** | Stabile Wahrheit: Werte, Voice, Arbeitsstil, Claude-Preferences |
| **`REFERENZEN/`** | Frameworks die dein Denken prägen (3Ms, EAD, Eisenhower, …) |
| **`AUFGABEN/`** | Persönliche Tasks (folder-as-status: offen/in-arbeit/erledigt/abgebrochen) |
| **`NOTIZEN/`** | Was du denkst, atomare Notizen, Wikilinks |
| **`ENTSCHEIDUNGEN/`** | Was du entschieden hast und warum |
| **`TAGEBUCH/`** | Was du erlebst (User-Journal + AI-Tageslog) |

Die KI nutzt diesen Kontext um in deiner Sprache zu schreiben und deinen Stil zu treffen.

---

## Was du bekommst

| Element | Beschreibung |
|---|---|
| **7-Bereiche Universal-Schema** | profil + KONTEXT + REFERENZEN + AUFGABEN + NOTIZEN + ENTSCHEIDUNGEN + TAGEBUCH. Alle UPPERCASE. |
| **Folder-as-Status für Tasks** | Move-Files-Pattern statt status-Frontmatter |
| **3 Skills** | `personal-onboard` (Adaptation), `personal-audit` (Health-Check), `personal-level-up` (wöchentliche Verbesserung) |
| **Tool-agnostisch** | `AGENTS.md` lesen Claude, Codex, Cursor, Gemini nativ |
| **Universal Frontmatter** | 9 Core-Properties synchron mit Business AOS v4.1 |

---

## Quick Start

```bash
mkdir -p ~/AgenticOS
cd ~/AgenticOS
git clone https://github.com/gerald-eder/personal-ai.git "Personal AI"
cd "Personal AI"
```

Dann in deinem AI-Tool öffnen und sagen:

```
/personal-onboard
```

Oder: „Lass uns mein Personal AI einrichten." Der Skill führt dich durch 7 Sektionen und schreibt `profil.md` + `KONTEXT/*` für dich.

Details in [`INSTALL.md`](INSTALL.md).

---

## Optional: Business AOS Companion

Wenn du auch eine Firma führst, kannst du [Business AOS](https://github.com/gerald-eder/business-aos) als Sibling klonen:

```
~/AgenticOS/
  Personal AI/       # this repo
  Business AOS/      # github.com/gerald-eder/business-aos
```

Beide Repos erkennen einander automatisch. Personal AI lädt dann auch deinen Firmen-Kontext als zusätzliche Quelle. Beide funktionieren auch alleine.

---

## Lizenz & Maintainer

MIT. See [`LICENSE`](LICENSE).

Maintained by [Gerald Eder](https://geraldeder.com) · [skalierer.com](https://skalierer.com). Distributiert im Skalierer-Mastermind.
