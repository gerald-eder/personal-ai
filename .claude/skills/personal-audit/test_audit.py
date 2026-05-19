"""Tests for personal-audit skill."""
import json
from pathlib import Path
import pytest

from audit import audit_workspace


def test_empty_workspace_scores_zero(tmp_path):
    """A workspace with no profile, tasks, journal, or notes scores 0."""
    (tmp_path / "aufgaben" / "offen").mkdir(parents=True)
    (tmp_path / "aufgaben" / "in-arbeit").mkdir(parents=True)
    (tmp_path / "aufgaben" / "erledigt").mkdir(parents=True)
    (tmp_path / "notizen").mkdir()
    (tmp_path / "tagebuch").mkdir()
    (tmp_path / "profil.md").write_text("")

    result = audit_workspace(tmp_path)

    assert result["profile"] == 0
    assert result["tasks"] == 0
    assert result["journal"] == 0
    assert result["notes"] == 0
    assert result["total"] == 0
    assert result["max"] == 8
    assert len(result["gaps"]) == 4


def test_healthy_workspace_scores_max(tmp_path):
    """A workspace with filled profile, active tasks, recent journal, and notes scores 8."""
    from datetime import date

    (tmp_path / "aufgaben" / "offen").mkdir(parents=True)
    (tmp_path / "aufgaben" / "in-arbeit").mkdir(parents=True)
    (tmp_path / "aufgaben" / "erledigt").mkdir(parents=True)
    (tmp_path / "notizen").mkdir()
    (tmp_path / "tagebuch").mkdir()

    # Profile: 100+ words
    (tmp_path / "profil.md").write_text(" ".join(["wort"] * 120))

    # Tasks: one open, one done
    (tmp_path / "aufgaben" / "offen" / "task-a.md").write_text("task")
    (tmp_path / "aufgaben" / "erledigt" / "task-b.md").write_text("task")

    # Journal: entry today
    today = date.today().isoformat()
    (tmp_path / "tagebuch" / f"{today}.md").write_text("journal")

    # Notes: one note
    (tmp_path / "notizen" / "thought.md").write_text("note")

    result = audit_workspace(tmp_path)

    assert result["profile"] == 2
    assert result["tasks"] == 2
    assert result["journal"] == 2
    assert result["notes"] == 2
    assert result["total"] == 8
    assert result["gaps"] == []


def test_weak_signals_score_one(tmp_path):
    """A workspace with weak signals (short profile, only-done tasks, old journal, no notes) scores intermediate."""
    from datetime import date, timedelta

    (tmp_path / "aufgaben" / "offen").mkdir(parents=True)
    (tmp_path / "aufgaben" / "in-arbeit").mkdir(parents=True)
    (tmp_path / "aufgaben" / "erledigt").mkdir(parents=True)
    (tmp_path / "notizen").mkdir()
    (tmp_path / "tagebuch").mkdir()

    # Profile: short (10 words)
    (tmp_path / "profil.md").write_text(" ".join(["wort"] * 10))

    # Tasks: only done, no open
    (tmp_path / "aufgaben" / "erledigt" / "task-b.md").write_text("task")

    # Journal: older than 7 days
    old = (date.today() - timedelta(days=10)).isoformat()
    (tmp_path / "tagebuch" / f"{old}.md").write_text("journal")

    result = audit_workspace(tmp_path)

    assert result["profile"] == 1
    assert result["tasks"] == 1
    assert result["journal"] == 1
    assert result["notes"] == 0
    assert result["total"] == 3