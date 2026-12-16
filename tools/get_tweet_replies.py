from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, require_text, run_endpoint


class GetTweetRepliesTool(Tool):
    """Get Tweet Replies (GET /twitter/tweet/replies)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = {"tweetId": require_text(tool_parameters.get("tweet_id"), "Tweet ID"), "queryType": str(tool_parameters.get("sort") or "Recency")}
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        add_optional(params, tool_parameters, cursor=True)
        yield from run_endpoint(self, "/tweet/replies", params)
