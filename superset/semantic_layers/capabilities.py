
"""Supported host capabilities projected from provider declarations."""

from superset_core.semantic_layers.view import SemanticViewFeature


def supported_view_features(declarations: object) -> frozenset[SemanticViewFeature]:
    """Return recognized, non-reserved enum grants without coercing declarations.

    Providers declare a frozenset of SDK members. Tolerate concrete sequence/set
    containers, but ignore malformed entries and containers (including mappings).
    A raw string or lookalike enum never grants a host capability.
    """
    if not isinstance(declarations, (frozenset, set, list, tuple)):
        return frozenset()
    return frozenset(
        feature
        for feature in declarations
        if isinstance(feature, SemanticViewFeature)
        and feature is not SemanticViewFeature.ADHOC_COLUMN_EXPRESSIONS
    )
