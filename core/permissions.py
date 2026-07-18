from __future__ import annotations

from schemas.result import ToolResult
from schemas.tool import ToolCall


class PermissionManager:
    """
    Central authorization layer.

    Returning None means the request is allowed.
    Returning ToolResult means the request is blocked.
    """

    def allow(self, call: ToolCall) -> ToolResult | None:

        if call.tool == "filesystem":

            folder_name = call.arguments.get("name", "")

            if ".." in folder_name:

                return ToolResult(
                    success=False,
                    message="Directory traversal is not allowed.",
                )

        return None