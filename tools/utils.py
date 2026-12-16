from collections.abc import Generator
import re
from typing import Any

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

API_BASE_URL = "https://api.xfeedapi.com/twitter"
REQUEST_TIMEOUT = 45
ID_SPLIT_RE = re.compile(r"[\s,]+")
MAX_TWEET_IDS = 50


class XFeedAPIError(Exception):
    """Raised when XFeedAPI returns an error or cannot be reached."""


def _headers(api_key: str) -> dict[str, str]:
    return {
        "X-API-Key": api_key.strip(),
        "Accept": "application/json",
        "User-Agent": "dify-plugin-xfeedapi/0.0.1",
    }


def _request_json(
    api_key: str,
    path: str,
    params: dict[str, str],
    *,
    timeout: int = REQUEST_TIMEOUT,
) -> dict[str, Any]:
    if not api_key or not api_key.strip():
        raise XFeedAPIError("XFeedAPI API key is missing.")
    url = f"{API_BASE_URL}{path}"
    try:
        response = requests.get(url, params=params, headers=_headers(api_key), timeout=timeout)
    except requests.RequestException as exc:
        raise XFeedAPIError(f"Request to XFeedAPI failed: {exc}") from exc

    try:
        payload: Any = response.json()
    except ValueError:
        payload = {"msg": response.text[:300]}

    if not isinstance(payload, dict):
        payload = {"data": payload}

    if response.status_code >= 400:
        msg = payload.get("msg") or payload.get("message") or f"HTTP {response.status_code}"
        code = payload.get("code")
        prefix = f"{code}: " if isinstance(code, str) and code else ""
        raise XFeedAPIError(f"XFeedAPI error ({response.status_code}): {prefix}{msg}")

    return payload


def validate_api_key(api_key: str) -> dict[str, Any]:
    """Validate an API key with one public profile lookup (XFeedAPI has no account endpoint)."""
    return _request_json(api_key, "/user/info", {"userName": "xfeedapi"}, timeout=20)


def require_text(raw: Any, label: str) -> str:
    value = str(raw or "").strip()
    if not value:
        raise XFeedAPIError(f"{label} must not be empty.")
    return value


def clean_handle(raw: Any) -> str:
    return require_text(raw, "Username").lstrip("@")


def parse_tweet_ids(raw: Any) -> str:
    ids = [token for token in ID_SPLIT_RE.split(str(raw or "").strip()) if token]
    if not ids:
        raise XFeedAPIError("Provide at least one tweet ID.")
    if len(ids) > MAX_TWEET_IDS:
        raise XFeedAPIError(f"At most {MAX_TWEET_IDS} tweet IDs are allowed per call (received {len(ids)}).")
    return ",".join(ids)


def user_params(tool_parameters: dict[str, Any]) -> dict[str, str]:
    """Accept either user_name or user_id; user_id wins when both are given."""
    user_id = str(tool_parameters.get("user_id") or "").strip()
    if user_id:
        return {"userId": user_id}
    user_name = str(tool_parameters.get("user_name") or "").strip().lstrip("@")
    if not user_name:
        raise XFeedAPIError("Provide user_name or user_id.")
    return {"userName": user_name}


def add_optional(params: dict[str, str], tool_parameters: dict[str, Any], *, cursor: bool) -> dict[str, str]:
    """Attach the shared optional cursor / fresh parameters."""
    if cursor:
        value = str(tool_parameters.get("cursor") or "").strip()
        if value:
            params["cursor"] = value
    if tool_parameters.get("fresh") is True:
        params["fresh"] = "true"
    return params


def run_endpoint(
    tool: Tool,
    path: str,
    params: dict[str, str],
) -> Generator[ToolInvokeMessage, None, None]:
    api_key = str(tool.runtime.credentials.get("xfeedapi_api_key") or "")
    try:
        yield tool.create_json_message(_request_json(api_key, path, params))
    except XFeedAPIError as exc:
        yield tool.create_text_message(str(exc))
