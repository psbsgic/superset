"""Centralized coordination service.

Provides one connection (``DISTRIBUTED_COORDINATION_CONFIG``) and one interface for
the Valkey/Redis coordination primitives Superset relies on: **pub/sub**, **key/value**,
and event **streams**, plus a higher-level **await/notify** layer (``wait_for_signal`` /
``listen_for_signal``) built on top of them. Distributed **locking** is served by
:class:`~superset.distributed_lock.DistributedLock`, which draws on this service's
backend when one is configured and falls back to a database-backed lock otherwise.

Every consumer — distributed locking, the Global Task Framework, and the async
chart-data queries that run on it — resolves its connection from
``DISTRIBUTED_COORDINATION_CONFIG`` alone, and shares the await/notify loops here
rather than hand-rolling its own pub/sub-vs-poll waiting. One place for both keeps the
architecture modular, gives other components (e.g. the extensions framework) a single
reusable coordination surface, and keeps the number of moving parts down.

Import concrete classes directly from their modules:
:class:`~superset.coordination.base.CoordinationService`,
:class:`~superset.coordination.types.SignalListener`, and
:class:`~superset.coordination.exceptions.CoordinationBackendUnavailableError`.
"""
