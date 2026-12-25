from collections.abc import Iterator
from unittest.mock import patch

import pytest

from tests.unit_tests.canvas.fixtures import canvas_widget_types, FakeResolver


@pytest.fixture
def widget_types() -> Iterator[FakeResolver]:
    """Swap in the test widgets and a persisted-instance resolver."""
    from superset.canvas.definition import registry
    from superset.widgets.registry import registry as widget_registry

    resolver = FakeResolver(hidden={"chart-secret"})
    registry.set_widget_resolver(resolver)
    with patch.dict(widget_registry, canvas_widget_types(), clear=True):
        yield resolver
    registry.set_widget_resolver(None)
