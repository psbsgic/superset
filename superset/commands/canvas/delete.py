"""Delete canvases."""

from __future__ import annotations

from functools import partial

from superset import security_manager
from superset.commands.base import BaseCommand
from superset.commands.canvas.exceptions import (
    CanvasDeleteFailedError,
    CanvasForbiddenError,
    CanvasNotFoundError,
)
from superset.daos.canvas import CanvasDAO
from superset.exceptions import SupersetSecurityException
from superset.models.canvas import Canvas
from superset.utils.decorators import on_error, transaction


class DeleteCanvasCommand(BaseCommand):
    """Delete canvases and their operation logs. Their widgets are not deleted."""

    def __init__(self, model_ids: list[int]) -> None:
        self._model_ids = model_ids
        self._models: list[Canvas] = []

    @transaction(on_error=partial(on_error, reraise=CanvasDeleteFailedError))
    def run(self) -> None:
        self.validate()
        CanvasDAO.delete(self._models)

    def validate(self) -> None:
        self._models = CanvasDAO.find_by_ids(self._model_ids)
        if len(self._models) != len(set(self._model_ids)):
            raise CanvasNotFoundError()
        for canvas in self._models:
            try:
                security_manager.raise_for_editorship(canvas)
            except SupersetSecurityException as ex:
                raise CanvasForbiddenError() from ex
