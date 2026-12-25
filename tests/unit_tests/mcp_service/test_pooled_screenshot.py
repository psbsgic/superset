
from unittest.mock import MagicMock, patch

import pytest

from superset.utils.screenshots import BaseScreenshot


@patch("superset.utils.webdriver.PLAYWRIGHT_AVAILABLE", False)
def test_get_screenshot_raises_when_playwright_unavailable() -> None:
    """get_screenshot raises RuntimeError via the real PLAYWRIGHT_AVAILABLE check."""
    screenshot = BaseScreenshot("http://example.com", "digest")
    user = MagicMock()

    with pytest.raises(RuntimeError, match="Playwright is required"):
        screenshot.get_screenshot(user, log_context="cache_key=abc")
