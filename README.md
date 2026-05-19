<!--
Personal AI v1.0.0 — © 2026 Gerald Eder
Licensed under MIT License — see LICENSE
-->

# Personal AI

**Dein privater AI-Layer.** Eine Ordner-Struktur in Markdown, die deiner KI dich kennt: Profil, Aufgaben, Tagebuch, Notizen, Entscheidungen.

Klone das Repo, öffne es in deinem AI-Tool, starte das `bootstrap` Playbook. Deine KI weiß dann, wer du bist und wie du arbeitest.

---

## Was Personal AI ist

Ein Folder. Drinnen liegen Markdown-Files für deinen persönlichen Layer:

- **Wer du bist** (`profil.md`) — Identität, Werte, Arbeitsstil
- **Was du tun musst** (`aufgaben/{offen,in-arbeit,erledigt,abgebrochen}/`)
- **Was du denkst** (`notizen/`)
- **Was du entscheidest** (`entscheidungen/`)
- **Was du erlebst** (`tagebuch/`)

Die KI nutzt diesen Kontext, um in deiner Sprache zu schreiben und deinen Stil zu treffen.

---

## Was du bekommst

| Element | Beschreibung |
|---|---|
| **Klare Ordner-Struktur** | profil, aufgaben, notizen, entscheidungen, tagebuch |
| **Folder-as-Status für Tasks** | Move-Files-Pattern statt status-Frontmatter |
| **1 Skill** | personal-audit (Health-Check des Personal Layers) |
| **Tool-agnostisch** | `AGENTS.md` lesen Claude, Codex, Cursor, Gemini nativ |

---

## Quick Start

```bash
mkdir -p ~/ai-os
cd ~/ai-os
git clone https://github.com/gerald-eder/personal-ai.git "Personal AI"
cd "Personal AI"
# Open in your AI tool, run bootstrap playbook
```

Details in [`INSTALL.md`](INSTALL.md).

---

## Optional: Business AOS Companion

Wenn du auch eine Firma führst, kannst du [Business AOS](https://github.com/gerald-eder/business-aos) als Sibling klonen:

```
~/ai-os/
  Personal AI/       # this repo
  Business AOS/      # github.com/gerald-eder/business-aos
```

Beide Repos erkennen einander automatisch. Personal AI lädt dann auch deinen Firmen-Kontext als zusätzliche Quelle. Beide funktionieren auch alleine.

---

## License

MIT. See [`LICENSE`](LICENSE).
