
import copy
import pickle
from collections.abc import Callable
from typing import cast

import pytest
from superset_core.semantic_layers.errors import (
    SemanticResultCompletenessError,
    SemanticResultCompletenessReason,
)


@pytest.mark.parametrize("reason", ["incomplete", "unverified"])
def test_incomplete_error_carries_closed_reason(
    reason: SemanticResultCompletenessReason,
) -> None:
    error: SemanticResultCompletenessError = SemanticResultCompletenessError(reason)
    assert error.reason == reason
    assert not isinstance(error, (ValueError, LookupError))


def test_incomplete_error_rejects_unknown_reason() -> None:
    reason: SemanticResultCompletenessReason = cast(
        SemanticResultCompletenessReason, "raw upstream diagnostics"
    )
    with pytest.raises(ValueError, match="Unknown completeness reason"):
        SemanticResultCompletenessError(reason)


def _pickle_roundtrip(
    error: SemanticResultCompletenessError,
) -> SemanticResultCompletenessError:
    return pickle.loads(pickle.dumps(error))  # noqa: S301


@pytest.mark.parametrize(
    "roundtrip", [_pickle_roundtrip, copy.copy], ids=["pickle", "copy"]
)
def test_incomplete_error_survives_serialization(
    roundtrip: Callable[
        [SemanticResultCompletenessError], SemanticResultCompletenessError
    ],
) -> None:
    error: SemanticResultCompletenessError = SemanticResultCompletenessError(
        "unverified"
    )
    restored: SemanticResultCompletenessError = roundtrip(error)
    assert type(restored) is SemanticResultCompletenessError
    assert restored.reason == "unverified"
