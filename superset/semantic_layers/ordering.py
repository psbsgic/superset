
"""The default order of an unordered semantic query."""

from dataclasses import replace

import pyarrow as pa
from superset_core.semantic_layers.types import (
    Dimension,
    OrderDirection,
    SemanticQuery,
)


def default_order_dimension(query: SemanticQuery) -> Dimension | None:
    """Return the dimension an unordered query sorts by, or ``None``.

    This is the default stated on ``SemanticQuery``: the first selected date,
    timestamp or time dimension, used only when the query has no ``order``.
    """
    if query.order:
        return None
    return next(
        (
            dimension
            for dimension in query.dimensions
            if pa.types.is_date(dimension.type)
            or pa.types.is_timestamp(dimension.type)
            or pa.types.is_time(dimension.type)
        ),
        None,
    )


def with_default_order(query: SemanticQuery) -> SemanticQuery:
    """Return *query* with its default chronological order filled in.

    The provider receives this order on dispatch, and the semantic cache uses
    it to decide which cached rows a query may reuse.
    """
    dimension: Dimension | None = default_order_dimension(query)
    if dimension is None:
        return query
    return replace(query, order=[(dimension, OrderDirection.ASC)])
