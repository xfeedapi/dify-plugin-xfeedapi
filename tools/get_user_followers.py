from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, run_endpoint, user_params


class GetUserFollowersTool(Tool):
    """Get User Followers (GET /twitter/user/followers)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = user_params(tool_parameters)
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        if tool_parameters.get("page_size"):
            params["pageSize"] = str(int(tool_parameters["page_size"]))
        add_optional(params, tool_parameters, cursor=True)
        yield from run_endpoint(self, "/user/followers", params)
