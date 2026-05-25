"""Tests for second-brain-audit skill."""
from pathlib import Path

from audit import audit_workspace


def _scaffold(tmp_path: Path) -> None:
    """Create the empty UPPERCASE folder skeleton."""
    (tmp_path / "AUFGABEN" / "offen").mkdir(parents=True)
    (tmp_path / "AUFGABEN" / "in-arbeit").mkdir(parents=True)
    (tmp_path / "AUFGABEN" / "erledigt").mkdir(parents=True)
    (tmp_path / "NOTIZEN").mkdir()
    (tmp_path / "TAGEBUCH").mkdir()
    (tmp_path / "KONTEXT").mkdir()
    (tmp_path / "REFERENZEN").mkdir()


def test_empty_workspace_scores_zero(tmp_path):
    """A workspace with no profile, kontext, tasks, journal, or notes scores 0."""
    _scaffold(tmp_path)
    (tmp_path / "profil.md").write_text("")

    result = audit_workspace(tmp_path)

    assert result["profile"] == 0
    assert result["kontext"] == 0
    assert result["tasks"] == 0
    assert result["journal"] == 0
    assert result["notes"] == 0
    assert result["total"] == 0
    assert result["max"] == 10
    assert len(result["gaps"]) == 5


def test_healthy_workspace_scores_max(tmp_path):
    """A workspace with filled profile, kontext, tasks, journal, notes scores 10."""
    from datetime import date

    _scaffold(tmp_path)

    # Profile: 100+ words, no placeholders
    (tmp_path / "profil.md").write_text(" ".join(["wort"] * 120))

    # Kontext: 2+ recommended files filled
    (tmp_path / "KONTEXT" / "werte.md").write_text(" ".join(["wort"] * 60))
    (tmp_path / "KONTEXT" / "voice.md").write_text(" ".join(["wort"] * 60))

    # Tasks: one open, one done
    (tmp_path / "AUFGABEN" / "offen" / "task-a.md").write_text("task")
    (tmp_path / "AUFGABEN" / "erledigt" / "task-b.md").write_text("task")

    # Journal: entry today
    today = date.today().isoformat()
    (tmp_path / "TAGEBUCH" / f"{today}.md").write_text("journal")

    # Notes: one note
    (tmp_path / "NOTIZEN" / "thought.md").write_text("note")

    result = audit_workspace(tmp_path)

    assert result["profile"] == 2
    assert result["kontext"] == 2
    assert result["tasks"] == 2
    assert result["journal"] == 2
    assert result["notes"] == 2
    assert result["total"] == 10
    assert result["gaps"] == []


def test_weak_signals_score_one(tmp_path):
    """A workspace with weak signals scores intermediate."""
    from datetime import date, timedelta

    _scaffold(tmp_path)

    # Profile: short (10 words)
    (tmp_path / "profil.md").write_text(" ".join(["wort"] * 10))

    # Kontext: only one recommended file, partial
    (tmp_path / "KONTEXT" / "werte.md").write_text(" ".join(["wort"] * 60))

    # Tasks: only done, no open
    (tmp_path / "AUFGABEN" / "erledigt" / "task-b.md").write_text("task")

    # Journal: older than 7 days
    old = (date.today() - timedelta(days=10)).isoformat()
    (tmp_path / "TAGEBUCH" / f"{old}.md").write_text("journal")

    result = audit_workspace(tmp_path)

    assert result["profile"] == 1
    assert result["kontext"] == 1
    assert result["tasks"] == 1
    assert result["journal"] == 1
    assert result["notes"] == 0
    assert result["total"] == 4


def test_placeholder_in_profile_drops_score(tmp_path):
    """A profil.md with unfilled {{PLACEHOLDER}} cannot score full marks."""
    _scaffold(tmp_path)
    (tmp_path / "profil.md").write_text(
        "# Profil\n\nName: {{NAME}}\nRolle: {{ROLE}}\n" + " ".join(["wort"] * 200)
    )

    result = audit_workspace(tmp_path)

    assert result["profile"] == 1
    assert any("PLACEHOLDER" in g or "/second-brain-onboard" in g for g in result["gaps"])
