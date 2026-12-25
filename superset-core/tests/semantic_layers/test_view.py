
import pyarrow as pa
from superset_core.semantic_layers.types import (
    Dimension,
    Filter,
    Metric,
    SemanticQuery,
    SemanticResult,
)
from superset_core.semantic_layers.view import SemanticView, SemanticViewFeature


class MinimalView(SemanticView):
    """Implement the required provider interface without optional capabilities."""

    name: str = "Minimal"

    def uid(self) -> str:
        """Return the provider identity."""
        return "minimal"

    def get_dimensions(self) -> set[Dimension]:
        """Return no dimensions."""
        return set()

    def get_metrics(self) -> set[Metric]:
        """Return no metrics."""
        return set()

    def get_values(
        self, dimension: Dimension, filters: set[Filter] | None = None
    ) -> SemanticResult:
        """Return an empty result."""
        return SemanticResult(requests=[], results=pa.table({}))

    def get_table(self, query: SemanticQuery) -> SemanticResult:
        """Return an empty result."""
        return SemanticResult(requests=[], results=pa.table({}))

    def get_row_count(self, query: SemanticQuery) -> SemanticResult:
        """Return a zero count."""
        return SemanticResult(requests=[], results=pa.table({"count": [0]}))

    def get_compatible_metrics(
        self, selected_metrics: set[Metric], selected_dimensions: set[Dimension]
    ) -> set[Metric]:
        """Return no compatible metrics."""
        return set()

    def get_compatible_dimensions(
        self, selected_metrics: set[Metric], selected_dimensions: set[Dimension]
    ) -> set[Dimension]:
        """Return no compatible dimensions."""
        return set()


def test_row_offset_is_optional_for_minimal_provider() -> None:
    """Adding row-offset support must not require unsupported provider stubs."""
    view: MinimalView = MinimalView()

    assert view.features == frozenset()
    assert SemanticViewFeature.ROW_OFFSET not in view.features
    assert view.uid() == "minimal"

    class OffsetView(MinimalView):
        """Advertise pagination without changing the required interface."""

        features: frozenset[SemanticViewFeature] = frozenset(
            {SemanticViewFeature.ROW_OFFSET}
        )

    offset_view: OffsetView = OffsetView()
    assert SemanticViewFeature.ROW_OFFSET in offset_view.features
    assert SemanticViewFeature.ROW_OFFSET.value == "ROW_OFFSET"
    assert SemanticViewFeature.ROW_OFFSET not in view.features


def test_view_metadata_defaults_are_conservative() -> None:
    assert SemanticView.features == frozenset()
    assert SemanticView.name == ""
