"""Translate the public provider completeness signal at the provider boundary."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from superset_core.semantic_layers import errors as core_errors

from superset.exceptions import SemanticResultCompletenessError


@contextmanager
def provider_completeness() -> Iterator[None]:
    """
    Convert ``superset_core.semantic_layers.errors.SemanticResultCompletenessError``
    into the host's ``superset.exceptions.SemanticResultCompletenessError`` around
    a provider call. The two classes share a name, so refer to the core one only
    through its module.

    Host handlers, translated guidance and the client error status stay keyed on
    the host error. Providers that raise the host error directly are passed
    through unchanged.
    """
    try:
        yield
    except core_errors.SemanticResultCompletenessError as ex:
        raise SemanticResultCompletenessError(ex.reason) from ex
