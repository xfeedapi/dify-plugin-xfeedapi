from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.utils import XFeedAPIError, validate_api_key


class XFeedAPIProvider(ToolProvider):
    """Credential validator for the XFeedAPI Dify tool plugin."""

    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("xfeedapi_api_key") or "").strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("XFeedAPI API key is required.")
        try:
            validate_api_key(api_key)
        except XFeedAPIError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from exc
