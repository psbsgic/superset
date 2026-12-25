"""Exceptions raised by the coordination service."""

from __future__ import annotations


class CoordinationBackendUnavailableError(Exception):
    """Raised when a Valkey/Redis-only primitive is used without a backend.

    Pub/sub, streams, and key/value operations have no in-service fallback, so
    calling them without a configured coordination backend is a programming or
    configuration error rather than a silently-ignored no-op. Callers that have
    their own fallback (e.g. database polling) should gate on
    :meth:`superset.coordination.base.CoordinationService.is_backend_defined` instead of
    catching this.
    """
