"""DAO for FAB Role model."""

from __future__ import annotations

from typing import Any

from flask_appbuilder.security.sqla.models import Role

from superset.daos.base import BaseDAO
from superset.extensions import db


class RoleDAO(BaseDAO[Role]):
    """DAO for FAB Role model. Provides basic CRUD via BaseDAO."""

    @classmethod
    def create(
        cls,
        item: Role | None = None,
        attributes: dict[str, Any] | None = None,
    ) -> Role:
        role = super().create(item=item, attributes=attributes)
        db.session.flush()
        cls._sync_subject(role)
        return role

    @classmethod
    def update(
        cls,
        item: Role | None = None,
        attributes: dict[str, Any] | None = None,
    ) -> Role:
        role = super().update(item=item, attributes=attributes)
        cls._sync_subject(role)
        return role

    @classmethod
    def delete(cls, items: list[Role]) -> None:
        for item in items:
            cls._delete_subject(item.id)
        super().delete(items)

    @staticmethod
    def _sync_subject(role: Role) -> None:
        from superset.subjects.sync import sync_role_subject

        sync_role_subject(role)

    @staticmethod
    def _delete_subject(role_id: int) -> None:
        from superset.subjects.sync import delete_role_subject

        delete_role_subject(role_id)
