
"""User helpers shared by MCP tools."""

import logging
from typing import Any, Optional

from flask_appbuilder.security.sqla.models import User
from sqlalchemy.orm.exc import DetachedInstanceError

logger = logging.getLogger(__name__)


def get_current_user() -> Optional[User]:
    """Get the current authenticated user."""
    try:
        from flask import g

        return getattr(g, "user", None)
    except Exception:
        return None


def get_user_role_names(user: Any) -> list[str]:
    """Return the names of every role a user holds, directly or through a group.

    Follows ``SecurityManager.get_user_roles``, which grants a user the roles of
    each of their groups on top of the ones assigned to them, so reading
    ``User.roles`` alone under-reports what the user can do. Each name is kept
    once, direct roles first.

    Roles that cannot be read (detached ORM instances, a non-string ``name``)
    are skipped, and so is a group whose roles cannot be read, without dropping
    the other groups. A ``groups`` relationship that cannot be read still leaves
    the direct roles in place. Every skip is logged at debug level, since the
    result then under-reports the user's roles.
    """
    names: list[str] = []

    def add(roles: Any) -> None:
        """Append the readable names in ``roles``, keeping each one once."""
        for role in roles or []:
            try:
                name = role.name
            except (AttributeError, DetachedInstanceError):
                logger.debug("Skipping a role whose name cannot be read")
                continue
            if not isinstance(name, str):
                logger.debug("Skipping a role without a string name")
                continue
            if name not in names:
                names.append(name)

    try:
        add(getattr(user, "roles", None))
    except (TypeError, DetachedInstanceError):
        logger.debug("Skipping the roles of a user whose roles cannot be read")
        return []
    try:
        groups = list(getattr(user, "groups", None) or [])
    except (TypeError, DetachedInstanceError):
        logger.debug("Skipping group roles of a user whose groups cannot be read")
        return names
    for group in groups:
        try:
            add(getattr(group, "roles", None))
        except (TypeError, DetachedInstanceError):
            logger.debug("Skipping the roles of a group whose roles cannot be read")
    return names
