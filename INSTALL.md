# Personal AI Install Guide

## Prerequisites

- Git
- An AI coding tool (Claude Code, Cursor, Codex, Gemini CLI)
- macOS or Linux (Windows via WSL)

## Install

```bash
mkdir -p ~/ai-os
cd ~/ai-os
git clone https://github.com/gerald-eder/personal-ai.git "Personal AI"
cd "Personal AI"
```

## Bootstrap

Open the workspace in your AI tool, then invoke the `bootstrap` playbook. It will:

1. Verify the folder name is `Personal AI` (auto-rename if needed).
2. Ask for sync mode: `lokal` (default) or `cloud-drive` (optional).
3. Configure git remotes.
4. Walk you through filling `profil.md`.
5. Detect optional `../Business AOS/` sibling.

## Combined Install (with Business AOS)

If you also want the Business AOS companion:

```bash
cd ~/ai-os
git clone https://github.com/gerald-eder/business-aos.git "Business AOS"
cd "Business AOS"
# Run Business AOS's bootstrap playbook
```

Both repos auto-detect each other.
