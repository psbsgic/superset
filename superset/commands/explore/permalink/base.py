from abc import ABC

from superset.commands.base import BaseCommand
from superset.explore.permalink.schemas import ExplorePermalinkSchema
from superset.key_value.shared_entries import get_permalink_salt
from superset.key_value.types import (
    KeyValueResource,
    MarshmallowKeyValueCodec,
    SharedKey,
)


class BaseExplorePermalinkCommand(BaseCommand, ABC):
    resource: KeyValueResource = KeyValueResource.EXPLORE_PERMALINK
    codec = MarshmallowKeyValueCodec(ExplorePermalinkSchema())

    @property
    def salt(self) -> str:
        return get_permalink_salt(SharedKey.EXPLORE_PERMALINK_SALT)
