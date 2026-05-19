"""Personal AI workspace audit. Scores 4 dimensions, returns brief health report."""
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path


PROFILE_HEALTHY_MIN_WORDS = 100
JOURNAL_RECENCY_DAYS = 7


def _score_profile(workspace: Path) -> tuple[int, str | None]:
    profil = workspace / "profil.md"
    if not profil.exists() or profil.stat().st_size == 0:
        return 0, "Profile: profil.md fehlt oder ist leer. Empfehlung: profil.md ausfüllen (Identität, Werte, Arbeitsstil)."
    words = len(profil.read_text().split())
    if words < PROFILE_HEALTHY_MIN_WORDS:
        return 1, f"Profile: profil.md ist sehr kurz ({words} Wörter). Empfehlung: auf 100+ Wörter erweitern."
    return 2, None


def _score_tasks(workspace: Path) -> tuple[int, str | None]:
    offen = workspace / "aufgaben" / "offen"
    in_arbeit = workspace / "aufgaben" / "in-arbeit"
    erledigt = workspace / "aufgaben" / "erledigt"

    open_count = len([f for f in offen.glob("*.md")]) if offen.exists() else 0
    wip_count = len([f for f in in_arbeit.glob("*.md")]) if in_arbeit.exists() else 0
    done_count = len([f for f in erledigt.glob("*.md")]) if erledigt.exists() else 0

    total = open_count + wip_count + done_count
    if total == 0:
        return 0, "Tasks: keine Aufgaben getrackt. Empfehlung: erste Aufgabe in aufgaben/offen/ anlegen."

    active = open_count + wip_count
    if active == 0:
        return 1, f"Tasks: nur erledigte Aufgaben ({done_count}), keine aktiven. Empfehlung: aktuelle Vorhaben in aufgaben/offen/ erfassen."

    return 2, None


def _score_journal(workspace: Path) -> tuple[int, str | None]:
    tagebuch = workspace / "tagebuch"
    if not tagebuch.exists():
        return 0, "Journal: tagebuch/ existiert nicht."

    entries = list(tagebuch.glob("*.md"))
    if not entries:
        return 0, "Journal: kein Eintrag in tagebuch/. Empfehlung: heute Abend tagebuch/{today}.md schreiben."

    cutoff = date.today() - timedelta(days=JOURNAL_RECENCY_DAYS)
    recent = False
    for entry in entries:
        # Extract YYYY-MM-DD from filename like "2026-05-19.md" or "journal-2026-05-19.md"
        name = entry.stem
        for candidate in (name, name.replace("journal-", "")):
            try:
                entry_date = datetime.strptime(candidate, "%Y-%m-%d").date()
                if entry_date >= cutoff:
                    recent = True
                    break
            except ValueError:
                continue
        if recent:
            break

    if recent:
        return 2, None
    return 1, f"Journal: kein Eintrag in den letzten {JOURNAL_RECENCY_DAYS} Tagen. Empfehlung: heute Abend tagebuch/{date.today().isoformat()}.md schreiben."


def _score_notes(workspace: Path) -> tuple[int, str | None]:
    notizen = workspace / "notizen"
    if not notizen.exists():
        return 0, "Notes: notizen/ existiert nicht."
    count = len([f for f in notizen.glob("*.md")])
    if count == 0:
        return 0, "Notes: keine Notiz in notizen/. Empfehlung: nächsten Gedanken festhalten."
    return 2, None


def audit_workspace(workspace: Path) -> dict:
    """Audit a Personal AI workspace at the given path. Return scores and gap-list."""
    profile_score, profile_gap = _score_profile(workspace)
    tasks_score, tasks_gap = _score_tasks(workspace)
    journal_score, journal_gap = _score_journal(workspace)
    notes_score, notes_gap = _score_notes(workspace)

    gaps = [g for g in (profile_gap, tasks_gap, journal_gap, notes_gap) if g]

    return {
        "profile": profile_score,
        "tasks": tasks_score,
        "journal": journal_score,
        "notes": notes_score,
        "total": profile_score + tasks_score + journal_score + notes_score,
        "max": 8,
        "gaps": gaps,
    }


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    result = audit_workspace(target)
    print(json.dumps(result, indent=2, ensure_ascii=False))