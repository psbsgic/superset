"""Check whether dashboard Excel exports can run in the background."""

from __future__ import annotations

import logging
from functools import cache

from flask import current_app

logger = logging.getLogger(__name__)


@cache
def _warn_partial_storage(missing_key: str) -> None:
    """Log a partial ``EXPORT_STORAGE`` once per process.

    The check runs on every page load, and one line is enough to explain why
    exports stopped being queued.
    """
    logger.warning(
        "EXPORT_STORAGE has no %s, so dashboard Excel exports are downloaded "
        "directly and image exports are unavailable. Set both a bucket and a "
        "backend to run them in the background.",
        missing_key,
    )


@cache
def _warn_celery_disabled() -> None:
    """Log once per process that storage is set but Celery is disabled."""
    logger.warning(
        "EXPORT_STORAGE is configured but CELERY_CONFIG is None, so dashboard "
        "Excel exports are downloaded directly and image exports are "
        "unavailable. Configure Celery to run them in the background."
    )


def is_export_storage_configured() -> bool:
    """Return whether exports can be uploaded and shared by link.

    Both a bucket and a backend are required; the task cannot upload without
    either, so a partial ``EXPORT_STORAGE`` falls back to direct downloads.
    """
    storage_config = current_app.config["EXPORT_STORAGE"]
    has_bucket = bool(storage_config.get("bucket"))
    has_backend = storage_config.get("backend") is not None
    if has_bucket != has_backend:
        _warn_partial_storage("backend" if has_bucket else "bucket")
    return has_bucket and has_backend


def is_background_export_available() -> bool:
    """Return whether exports should be queued for a Celery worker.

    Storage alone is not enough: with ``CELERY_CONFIG = None`` there is no
    broker to queue on, so the export falls back to a direct download. Worker
    liveness is not probed; a job that is never picked up surfaces through the
    status polling timeout.
    """
    if not is_export_storage_configured():
        return False
    if current_app.config.get("CELERY_CONFIG") is None:
        _warn_celery_disabled()
        return False
    return True
