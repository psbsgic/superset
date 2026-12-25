"""Shared wire vocabulary for synthetic starting-version records."""

CREATION_RECORD_KIND: str = "__creation__"
CREATION_KIND_PRE_TRACKING: str = "pre_tracking"
CREATION_KIND_CREATED: str = "created"
CREATION_KIND_IMPORTED: str = "imported"
CREATION_KIND_UNKNOWN: str = "unknown"
CREATION_KINDS: tuple[str, ...] = (
    CREATION_KIND_PRE_TRACKING,
    CREATION_KIND_CREATED,
    CREATION_KIND_IMPORTED,
    CREATION_KIND_UNKNOWN,
)
