"""
Make the ``@widget`` decorator concrete and register the built-in widgets
before any test module in this directory is collected.

These are lightweight unit tests that don't spin up the full app fixture, but
``superset.widgets.builtin`` applies ``@widget`` at import time — which is a
stub until ``inject_widget_implementations`` runs. conftest.py is imported
before its sibling test modules, so injecting here guarantees the decorator is
live (and the registry populated) first. The injection needs no app context.
"""

from superset.core.api.core_api_injection import inject_widget_implementations

inject_widget_implementations()

from tests.unit_tests.widgets.fixtures import (  # noqa: E402, F401
    make_user,
    make_widget,
    tables,
)
