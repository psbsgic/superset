"""Regression coverage for a connected Alembic migration graph."""

from pathlib import Path

from alembic.script import ScriptDirectory


def test_migrations_have_one_head() -> None:
    """Database initialization must have an unambiguous upgrade target."""
    migrations = Path(__file__).resolve().parents[3] / "superset" / "migrations"
    scripts = ScriptDirectory(str(migrations))

    assert len(scripts.get_heads()) == 1
