from __future__ import annotations

from typing import Any

from flask import current_app as app

from superset.commands.base import BaseCommand
from superset.commands.database.exceptions import DatabaseNotFoundError
from superset.daos.database import DatabaseDAO
from superset.models.core import Database


class GetEncryptedExtraHintsCommand(BaseCommand):
    """
    Return hints (label and short suffix) for the string secrets stored in a
    database's `encrypted_extra`, sized by `ENCRYPTED_EXTRA_HINT_CHARS`.
    """

    def __init__(self, model_id: int):
        self._model_id = model_id
        self._model: Database | None = None

    def run(self) -> list[dict[str, Any]]:
        self.validate()
        assert self._model
        return self._model.db_engine_spec.encrypted_extra_hints(
            self._model.encrypted_extra,
            int(app.config["ENCRYPTED_EXTRA_HINT_CHARS"]),
        )

    def validate(self) -> None:
        self._model = DatabaseDAO.find_by_id(self._model_id)
        if not self._model:
            raise DatabaseNotFoundError()
