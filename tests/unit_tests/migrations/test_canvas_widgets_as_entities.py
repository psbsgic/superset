"""Tests for migration ``e18dda53ce53_canvas_widgets_as_entities``."""

from __future__ import annotations

from importlib import import_module

from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, select

from superset.utils import json

migration = import_module(
    "superset.migrations.versions."
    "2026-10-23_12-00_e18dda53ce53_canvas_widgets_as_entities"
)


def test_revision_chain() -> None:
    assert migration.revision == "e18dda53ce53"
    assert migration.down_revision == "06373bc38605"


def test_inline_content_becomes_widgets_the_canvas_editors_edit() -> None:
    engine = create_engine("sqlite:///:memory:", future=True)
    migration.metadata.create_all(engine)
    definition = {
        "root": {"children": ["kpis", "notes"]},
        "nodes": {
            "kpis": {
                "widgetType": "group",
                "schemaVersion": 1,
                "props": {},
                "layout": {"colSpan": 24},
                "children": ["sales"],
            },
            "sales": {
                "widgetType": "metric-tile",
                "schemaVersion": 1,
                "props": {"title": "Sales"},
                "layout": {"colSpan": 6},
            },
            "notes": {"widgetType": "markdown", "schemaVersion": 1, "props": {}},
        },
    }
    with engine.begin() as conn:
        conn.execute(
            migration.canvases.insert().values(
                id=1, definition=json.dumps(definition), revision=4
            )
        )
        conn.execute(
            migration.canvas_editors.insert().values(subject_id=9, canvas_id=1)
        )
        with Operations.context(MigrationContext.configure(conn)):
            migration.upgrade()

    with engine.connect() as conn:
        canvas = conn.execute(select(migration.canvases)).one()
        widget = conn.execute(select(migration.widgets)).one()
        editors = conn.execute(select(migration.widget_editors)).all()
    nodes = json.loads(canvas.definition)["nodes"]
    assert canvas.revision == 5
    assert nodes["sales"] == {"widgetId": str(widget.uuid), "layout": {"colSpan": 6}}
    assert nodes["kpis"]["widgetType"] == "group"
    assert nodes["notes"]["widgetType"] == "markdown"
    assert (widget.widget_type, widget.name, widget.props) == (
        "metric-tile",
        "Sales",
        {"title": "Sales"},
    )
    assert [(row.subject_id, row.widget_id) for row in editors] == [(9, widget.id)]
