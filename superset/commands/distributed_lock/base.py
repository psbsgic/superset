
from __future__ import annotations

import logging
import uuid
from typing import Any

from flask import current_app

from superset.commands.base import BaseCommand
from superset.distributed_lock.utils import get_key
from superset.key_value.types import JsonKeyValueCodec, KeyValueResource

logger = logging.getLogger(__name__)


def get_default_lock_ttl() -> int:
    """Get the default lock TTL from config."""
    return int(current_app.config.get("DISTRIBUTED_LOCK_DEFAULT_TTL", 30))


class BaseDistributedLockCommand(BaseCommand):
    """Base command for distributed lock operations."""

    key: uuid.UUID
    namespace: str
    codec = JsonKeyValueCodec()
    resource = KeyValueResource.LOCK

    def __init__(self, namespace: str, params: dict[str, Any] | None = None) -> None:
        self.namespace = namespace
        self.params = params or {}
        self.key = get_key(namespace, **self.params)

    @property
    def redis_lock_key(self) -> str:
        """Redis key for this lock."""
        return f"lock:{self.namespace}:{self.key}"

    def validate(self) -> None:
        pass
