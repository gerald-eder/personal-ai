---
name: bootstrap
description: First playbook to run after cloning personal-ai repo. Sets up workspace name, location, git remotes, profile seed. Idempotent — re-run safe.
type: playbook
---

# Bootstrap

Initial setup of a Personal AI workspace. Run once after `git clone`.

## Phase 0: Folder-Name Auto-Rename

```bash
CURRENT_NAME=$(basename "$PWD")
echo "Current folder: $CURRENT_NAME"
```

If `$CURRENT_NAME` is not exactly `Personal AI`:

> [!question] HUMAN-CHECKPOINT
> "Folder heißt '$CURRENT_NAME'. Auf 'Personal AI' umbenennen?
> 1. Ja
> 2. Nein, beibehalten"

If yes:
```bash
cd ..
mv "$CURRENT_NAME" "Personal AI"
cd "Personal AI"
```

## Phase 1: Sync Mode

> [!question] HUMAN-CHECKPOINT
> "Wo soll das Workspace liegen?
> 1. **lokal** — bleibt unter `~/ai-os/Personal AI/`
> 2. **cloud-drive** — Cloud-Drive Provider wählen (Google Workspace, OneDrive, Dropbox), Workspace dorthin verschieben"

Save choice to `.claude/settings.json` field `syncMode`.

If cloud-drive: move workspace to provider's mount path and create symlink at `~/ai-os/Personal AI/`.

## Phase 2: Git Remotes

> [!question] HUMAN-CHECKPOINT
> "Eigenes GitHub-Repo für Versionierung?
> 1. Ja, habe ein Repo → URL eingeben
> 2. Ja, erstellen → öffne github.com, return mit URL
> 3. Nein, nur Template-Updates"

```bash
# Option 1 or 2:
git remote remove origin
git remote add origin {USER_REPO}
git remote add upstream https://github.com/gerald-eder/personal-ai.git

# Option 3:
git remote rename origin upstream
```

## Phase 3: Onboarding-Workshop

> [!question] HUMAN-CHECKPOINT
> "profil.md ist leer oder Stub. Jetzt das Onboarding starten?
> 1. Ja, jetzt 15-20 min — adaptiert das Template an dich (profil + KONTEXT/ + claude-preferences)
> 2. Später, ich mache das manuell"

If yes: invoke the `second-brain-onboard` skill. It walks through 7 sections (Identität, Voice, Werte, Arbeitsstil, Aktuelle Schwerpunkte, Claude-Preferences, Frameworks die du nutzt) and writes:
- `profil.md` (Identity-Card, kompakt)
- `KONTEXT/werte.md`, `KONTEXT/voice.md`, `KONTEXT/arbeitsstil.md`, `KONTEXT/claude-preferences.md`
- Up to 3 seed files in `REFERENZEN/` if the operator names frameworks they live by

## Phase 4: Sibling Detection

```bash
if [ -d "../Business AOS" ]; then
  echo "Business AOS sibling detected at ../Business AOS/. Cross-context active."
else
  echo "No Business AOS sibling. Personal AI standalone mode."
fi
```

## Done

```bash
echo "Personal AI bootstrap complete."
```