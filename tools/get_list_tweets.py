from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, require_text, run_endpoint


class GetListTweetsTool(Tool):
    """Get List Tweets (GET /twitter/list/tweets)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = {"listId": require_text(tool_parameters.get("list_id"), "List ID")}
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        add_optional(params, tool_parameters, cursor=True)
        yield from run_endpoint(self, "/list/tweets", params)
