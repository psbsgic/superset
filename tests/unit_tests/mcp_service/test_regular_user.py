
"""Regular-user test principals stay regular when embedding is enabled."""

from unittest.mock import Mock

import pytest

from superset import is_feature_enabled
from superset.security.manager import SupersetSecurityManager
from tests.unit_tests.mcp_service.conftest import regular_user


@pytest.mark.parametrize("embedded_enabled", [False, True])
def test_regular_user_does_not_enter_guest_authorization(
    embedded_enabled: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        "superset.is_feature_enabled",
        lambda flag: embedded_enabled
        if flag == "EMBEDDED_SUPERSET"
        else is_feature_enabled(flag),
    )
    user = regular_user(id=7, username="author")

    assert SupersetSecurityManager.is_guest_user(user) is False
    assert user.is_authenticated is True
    assert user.is_anonymous is False
    # A typo must not silently create another truthy identity attribute.
    with pytest.raises(AttributeError):
        _ = user.is_guets_user


def test_regular_users_do_not_share_role_or_group_lists() -> None:
    first = regular_user(id=1)
    second = regular_user(id=2)
    first.roles.append(Mock())
    first.groups.append(Mock())

    assert second.roles == []
    assert second.groups == []


@pytest.mark.parametrize("guest_identity", [True, Mock()])
def test_regular_user_rejects_guest_identity(guest_identity: object) -> None:
    with pytest.raises(ValueError, match="cannot represent a guest"):
        regular_user(is_guest_user=guest_identity)
