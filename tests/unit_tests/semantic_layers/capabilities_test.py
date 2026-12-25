
"""Contract tests for the host's strict feature projection."""

from enum import Enum

import pytest
from superset_core.semantic_layers.view import SemanticViewFeature

from superset.semantic_layers.capabilities import supported_view_features


class LookalikeFeature(Enum):
    """A provider enum is not the SDK enum even with the same value."""

    GROUP_LIMIT = "GROUP_LIMIT"


@pytest.mark.parametrize(
    "declarations", [None, 7, "GROUP_LIMIT", {SemanticViewFeature.GROUP_LIMIT: True}]
)
def test_malformed_containers_grant_nothing(declarations: object) -> None:
    """Only concrete declaration lists/sets are tolerated."""
    assert supported_view_features(declarations) == frozenset()


def test_only_supported_sdk_members_survive() -> None:
    """Reserved, unknown, raw, lookalike and unhashable entries cannot grant."""
    declarations: list[object] = [
        *SemanticViewFeature,
        "GROUP_LIMIT",
        "FUTURE",
        7,
        None,
        LookalikeFeature.GROUP_LIMIT,
        {},
        [],
    ]
    assert supported_view_features(declarations) == frozenset(
        {
            SemanticViewFeature.GROUP_LIMIT,
            SemanticViewFeature.GROUP_OTHERS,
            SemanticViewFeature.ADHOC_EXPRESSIONS_IN_ORDERBY,
            SemanticViewFeature.ROW_OFFSET,
        }
    )
    assert (
        SemanticViewFeature.ADHOC_COLUMN_EXPRESSIONS.value == "ADHOC_COLUMN_EXPRESSIONS"
    )
