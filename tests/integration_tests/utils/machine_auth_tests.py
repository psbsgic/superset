
from unittest.mock import MagicMock, patch

from superset.extensions import machine_auth_provider_factory
from superset.utils.machine_auth import MachineAuthProvider
from tests.integration_tests.base_tests import SupersetTestCase


class MachineAuthProviderTests(SupersetTestCase):
    def test_get_auth_cookies(self):
        user = self.get_user("admin")
        auth_cookies = machine_auth_provider_factory.instance.get_auth_cookies(user)
        assert auth_cookies["session"] is not None

    def test_authenticate_browser_context_sets_cookies(self):
        """authenticate_browser_context sets auth cookies without navigating.

        Opening a page here would leave it live on the shared cookie jar, where a
        late anonymous Set-Cookie from it can clobber the injected session cookie.
        """
        user = self.get_user("admin")
        provider = machine_auth_provider_factory.instance

        mock_context = MagicMock()

        with patch.object(provider, "get_cookies", return_value={"session": "abc123"}):
            result = provider.authenticate_browser_context(mock_context, user)

        assert result is mock_context
        mock_context.new_page.assert_not_called()
        mock_context.clear_cookies.assert_called_once()
        mock_context.add_cookies.assert_called_once()
        cookies_added = mock_context.add_cookies.call_args[0][0]
        assert any(
            c["name"] == "session" and c["value"] == "abc123" for c in cookies_added
        )

    def test_authenticate_browser_context_uses_override(self):
        """authenticate_browser_context calls the override func when configured."""
        user = MagicMock()
        mock_context = MagicMock()
        mock_override = MagicMock(return_value=mock_context)

        provider = MachineAuthProvider(auth_webdriver_func_override=mock_override)
        result = provider.authenticate_browser_context(mock_context, user)

        mock_override.assert_called_once_with(mock_context, user)
        assert result is mock_context
