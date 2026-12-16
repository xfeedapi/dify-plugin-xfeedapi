from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, parse_tweet_ids, run_endpoint


class GetTweetsByIdsTool(Tool):
    """Get Tweets by IDs (GET /twitter/tweets)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = {"tweet_ids": parse_tweet_ids(tool_parameters.get("tweet_ids"))}
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        add_optional(params, tool_parameters, cursor=False)
        yield from run_endpoint(self, "/tweets", params)
