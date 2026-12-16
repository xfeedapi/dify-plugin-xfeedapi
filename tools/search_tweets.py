from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, require_text, run_endpoint


class SearchTweetsTool(Tool):
    """Advanced Tweet Search (GET /twitter/tweet/advanced_search)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = {"query": require_text(tool_parameters.get("query"), "Query"), "queryType": str(tool_parameters.get("query_type") or "Latest")}
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        add_optional(params, tool_parameters, cursor=True)
        yield from run_endpoint(self, "/tweet/advanced_search", params)
