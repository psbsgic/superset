"""Unit tests for the current-user (``/api/v1/me/``) response schema."""

from types import SimpleNamespace

from superset.views.users.schemas import UserResponseSchema


def _user(**overrides):
    """Build a stand-in for a FAB ``User`` row."""
    attrs = {
        "id": 1,
        "username": "alice",
        "email": "alice@example.com",
        "first_name": "Alice",
        "last_name": "Doe",
        "is_active": True,
        "is_anonymous": False,
        "login_count": 3,
        "groups": [],
    }
    attrs.update(overrides)
    return SimpleNamespace(**attrs)


def test_user_response_includes_the_callers_groups():
    groups = [SimpleNamespace(id=7, name="tenant-a")]

    result = UserResponseSchema().dump(_user(groups=groups))

    assert result["groups"] == [{"id": 7, "name": "tenant-a"}]


def test_user_response_groups_is_empty_list_when_user_has_no_groups():
    result = UserResponseSchema().dump(_user(groups=[]))

    assert result["groups"] == []
