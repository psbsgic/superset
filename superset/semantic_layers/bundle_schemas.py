"""ORM-free serialized references for semantic-view bundles."""

from typing import Any

from marshmallow import fields, Schema, validate


class SemanticViewReferenceSchema(Schema):
    """A semantic reference never carries configuration or an environment-local ID."""

    type: fields.String = fields.String(
        required=True, validate=validate.Equal("semantic_view")
    )
    uuid: fields.UUID = fields.UUID(required=True)


def reference_uuid(reference: Any) -> str:
    """Validate the closed reference shape and canonicalize its UUID."""
    parsed: dict[str, Any] = SemanticViewReferenceSchema().load(reference)
    return str(parsed["uuid"])
