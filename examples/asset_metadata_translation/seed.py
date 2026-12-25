"""Helper to populate the reference ``AssetTranslation`` table.

NOT part of Superset core -- see this directory's README. Stands in for a real
authoring surface (an admin UI, CSV import, or Transifex sync). Run inside a
Superset app context, e.g. via ``superset shell``.
"""

from __future__ import annotations


def upsert(
    *,
    model_name: str,
    field_name: str,
    default_text: str,
    language_code: str,
    translated_text: str,
) -> None:
    """Stage an insert or update for one translation row.

    Does not commit: the caller owns the transaction, so a batch either lands
    whole or not at all rather than leaving the session pending-rollback
    partway through.
    """
    from superset import db

    from .model import AssetTranslation

    row = (
        db.session.query(AssetTranslation)
        .filter_by(
            model_name=model_name,
            field_name=field_name,
            default_text=default_text,
            language_code=language_code,
        )
        .first()
    )
    if row:
        row.translated_text = translated_text
    else:
        db.session.add(
            AssetTranslation(
                model_name=model_name,
                field_name=field_name,
                default_text=default_text,
                language_code=language_code,
                translated_text=translated_text,
            )
        )


def seed_demo() -> None:
    """Populate a few demo translations for manual testing."""
    # Local imports: these are only importable inside the running app context.
    from superset import db

    from .model import create_table

    create_table()
    demo = [
        ("Dashboard", "dashboard_title", "Sales Dashboard", "fr", "Tableau des ventes"),
        ("Dashboard", "dashboard_title", "Sales Dashboard", "mi", "Papatohu Hokohoko"),
        ("Slice", "slice_name", "Sales", "fr", "Ventes"),
        ("Slice", "slice_name", "Sales", "mi", "Hokohoko"),
    ]
    # One transaction for the whole batch: committing per row would leave the
    # session pending-rollback if a later row failed, corrupting the rest.
    try:
        for (
            model_name,
            field_name,
            default_text,
            language_code,
            translated_text,
        ) in demo:
            upsert(
                model_name=model_name,
                field_name=field_name,
                default_text=default_text,
                language_code=language_code,
                translated_text=translated_text,
            )
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
