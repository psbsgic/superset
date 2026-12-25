
from __future__ import annotations

import uuid
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

from superset.distributed_lock.utils import get_key


@contextmanager
def DistributedLock(  # noqa: N802
    namespace: str,
    ttl_seconds: int | None = None,
    **kwargs: Any,
) -> Iterator[uuid.UUID]:
    """
    Distributed lock for coordinating operations across workers.

    Automatically uses Redis-based locking when DISTRIBUTED_COORDINATION_CONFIG is
    configured, falling back to database-backed locking otherwise.

    Redis locking uses SET NX EX for atomic acquisition with automatic expiration.
    Database locking uses the KeyValue table with manual expiration cleanup.

    :param namespace: Lock namespace for grouping related locks
    :param ttl_seconds: Lock TTL in seconds. Defaults to 30 seconds.
                        After expiration, the lock is automatically released
                        to prevent deadlocks from crashed processes.
    :param kwargs: Additional key parameters to differentiate locks
    :yields: UUID identifying this lock acquisition
    :raises LockAlreadyHeldException: If the lock is already held by another process
            (subclass of AcquireDistributedLockFailedException)
    :raises AcquireDistributedLockFailedException: If the lock backend fails
            (Redis/DB connection error)
    """
    # pylint: disable=import-outside-toplevel
    from superset.commands.distributed_lock.acquire import AcquireDistributedLock
    from superset.commands.distributed_lock.release import ReleaseDistributedLock

    key = get_key(namespace, **kwargs)

    acquire = AcquireDistributedLock(namespace, kwargs, ttl_seconds)
    acquire.run()
    try:
        yield key
    finally:
        # Pass the acquisition token so release only removes the lock if this
        # acquisition still owns it (see ReleaseDistributedLock).
        ReleaseDistributedLock(namespace, kwargs, token=acquire.token).run()
