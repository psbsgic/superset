"""Inspect optional Teams dependencies without importing the SDK."""

from importlib.metadata import PackageNotFoundError, version


def is_teams_sdk_installed() -> bool:
    """Check metadata only; SDK imports stay at the operation boundary."""
    try:
        version("microsoft-teams-apps")
    except PackageNotFoundError:
        return False
    return True
