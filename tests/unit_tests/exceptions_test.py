
import copy
import pickle

from superset.exceptions import (
    QueryObjectValidationError,
    QueryObjectValidationMessage,
)
from superset.utils import json


def test_validation_message_is_its_error_text() -> None:
    """Payload consumers see the same text a plain error string carried."""
    cause = QueryObjectValidationError("Semantic IN/NOT IN filters cannot be empty.")
    message = QueryObjectValidationMessage(cause)

    assert message == "Semantic IN/NOT IN filters cannot be empty."
    assert message.cause is cause
    assert json.dumps({"error": message}) == json.dumps(
        {"error": "Semantic IN/NOT IN filters cannot be empty."}
    )


def test_validation_message_copies_as_plain_text() -> None:
    """Copies and pickles carry the text without the exception."""
    message = QueryObjectValidationMessage(QueryObjectValidationError("bad grain"))

    for restored in (copy.copy(message), pickle.loads(pickle.dumps(message))):  # noqa: S301
        assert type(restored) is str
        assert restored == "bad grain"
