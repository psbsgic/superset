from enum import IntEnum
from typing import Literal, TypedDict


class SubjectType(IntEnum):
    USER = 1
    ROLE = 2
    GROUP = 3


class ActionType(IntEnum):
    EDIT = 1
    VIEW = 2


class PrincipalReference(TypedDict):
    """An explicitly named ID namespace, never inferred from its integer value."""

    type: Literal["user", "role", "group", "subject"]
    id: int


SubjectReference = int | PrincipalReference
