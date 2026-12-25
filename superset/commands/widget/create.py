import logging
from functools import partial
from typing import Any

from marshmallow import ValidationError

from superset.canvas.definition.ops import entity_props, WidgetContentError
from superset.commands.base import BaseCommand, CreateMixin
from superset.commands.utils import populate_subjects
from superset.commands.widget.exceptions import (
    WidgetCreateFailedError,
    WidgetInvalidError,
)
from superset.daos.widget import WidgetDAO
from superset.utils.decorators import on_error, transaction
from superset.widgets.models import Widget

logger = logging.getLogger(__name__)


class CreateWidgetCommand(CreateMixin, BaseCommand):
    def __init__(self, data: dict[str, Any]):
        self._properties = data.copy()

    @transaction(on_error=partial(on_error, reraise=WidgetCreateFailedError))
    def run(self) -> Widget:
        self.validate()
        return WidgetDAO.create(attributes=self._properties)

    def validate(self) -> None:
        exceptions: list[ValidationError] = []

        # Resolve the ``editors`` and ``viewers`` payloads into Subjects,
        # defaulting editors to the requesting user and preventing self-lockout.
        populate_subjects(self._properties, exceptions)
        try:
            props, version = entity_props(
                self._properties.get("widget_type", ""),
                self._properties.get("props") or {},
                self._properties.get("schema_version"),
            )
        except WidgetContentError as ex:
            exceptions.append(ValidationError(ex.messages, field_name=ex.field_name))
        else:
            self._properties["props"] = props
            self._properties["schema_version"] = version

        if exceptions:
            raise WidgetInvalidError(exceptions=exceptions)
