"""Shared deployment and isolated installation database for Teams tests."""

from collections.abc import Iterator
from typing import Any

import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from superset.integrations.teams.models import TeamsInstallation

TENANT = "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa"
APPLICATION = "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb"


@pytest.fixture
def teams_config() -> dict[str, Any]:
    """Configure one tenant, application and explicitly approved destination."""
    return {
        "tenant_id": TENANT,
        "application_id": APPLICATION,
        "credential": "deployment-secret",
        "destinations": [
            {
                "key": "ops",
                "label": "Operations",
                "team_id": "team-1",
                "channel_id": "channel-1",
            }
        ],
    }


@pytest.fixture
def teams_engine() -> Iterator[Engine]:
    """Create only the installation model's real database table."""
    engine = create_engine("sqlite://")
    TeamsInstallation.__table__.create(engine)
    yield engine
    engine.dispose()
