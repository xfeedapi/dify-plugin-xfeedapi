from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import XFeedAPIError, add_optional, run_endpoint


class GetTrendsTool(Tool):
    """Get Trending Topics (GET /twitter/trends)."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            params = {"tab": str(tool_parameters.get("tab") or "trending")}
        except XFeedAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        add_optional(params, tool_parameters, cursor=False)
        yield from run_endpoint(self, "/trends", params)
