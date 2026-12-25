"""Member identity for semantic views."""

from collections.abc import Iterable
from typing import TypeVar

from superset_core.semantic_layers.types import Dimension, Metric

SemanticMember = TypeVar("SemanticMember", Metric, Dimension)


def members_by_key(
    members: Iterable[SemanticMember],
) -> dict[str, SemanticMember]:
    """Index semantic members by the key selections are saved under.

    ``name`` is the stable selection key for both metrics and dimensions:
    saved charts, API payloads and compatibility selections all reference a
    member by name, never by the provider-private ``id`` (see
    ``superset_core.semantic_layers.types.Metric``). Resolving a selection
    therefore means looking it up in this mapping, and this helper exists so
    that the rule has one place in the host rather than being re-derived at
    each call site.

    Members are indexed in iteration order, so when several share one name the
    last one seen wins. That is deliberate here: this helper reproduces the
    existing lookup exactly and is not the place to break such a tie. Dimension
    grain variants legitimately share a name, and choosing between them is a
    separate, ordered decision -- see
    ``superset_core.semantic_layers.types.Grains``. Because ``get_metrics()``
    and ``get_dimensions()`` return unordered sets, a caller that needs a
    particular variant must select it rather than rely on this mapping.

    :param members: Metrics or dimensions from one semantic view.
    :returns: Mapping of member name to member.
    """
    return {member.name: member for member in members}
