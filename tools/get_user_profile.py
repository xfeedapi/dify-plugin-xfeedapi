from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, clean_handle, run_endpoint


class GetUserProfileTool(Tool):
    """Get User Profile (GET /twitter/user/info)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = {"userName": clean_handle(tool_parameters.get("user_name"))}
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        add_optional(params, tool_parameters, cursor=False)
        yield from run_endpoint(self, "/user/info", params)
