from __future__ import annotations

from typing import NamedTuple

from superset.utils.backports import StrEnum


class FixedExecutor(NamedTuple):
    username: str


class ExecutorType(StrEnum):
    """
    Which user should async tasks be executed as. Used as follows:
    For Alerts & Reports: the "model" refers to the AlertSchedule object
    For Thumbnails: The "model" refers to the Slice or Dashboard object
    """

    # A fixed user account. Note that for assigning a fixed user you should use the
    # FixedExecutor class.
    FIXED_USER = "fixed_user"
    # The creator of the model
    CREATOR = "creator"
    # The creator of the model, if they are an editor directly (user-type subject)
    # or indirectly (their role or group is an editor subject)
    CREATOR_EDITOR = "creator_editor"
    # The currently logged in user. In the case of Alerts & Reports, this is always
    # None. For Thumbnails, this is the user that requested the thumbnail
    CURRENT_USER = "current_user"
    # The last modifier of the model
    MODIFIER = "modifier"
    # The last modifier of the model, if they are an editor directly (user-type subject)
    # or indirectly (their role or group is an editor subject)
    MODIFIER_EDITOR = "modifier_editor"
    # Whoever authored the model's current state, provided they are also an editor
    # (directly, or through role/group membership). Prioritizes: modifier -> creator.
    # Never resolves to any other attached editor -- only the user who actually wrote
    # the state being executed.
    EDITOR = "editor"


Executor = FixedExecutor | ExecutorType


# Alias type to represent the executor that was chosen from a list of Executors
ChosenExecutor = tuple[ExecutorType, str]
