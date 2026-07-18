from __future__ import annotations

from core.permissions import PermissionManager
from schemas.metadata import ToolMetadata
from schemas.result import ToolResult
from schemas.tool import ToolCall
from tools.base import BaseTool


class ToolRegistry:
    """
    Stores and executes registered tools.
    """

    def __init__(self, permissions: PermissionManager):

        self._permissions = permissions
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:

        self._tools[tool.metadata.name] = tool

    def get(self, name: str) -> BaseTool | None:

        return self._tools.get(name)

    def execute(self, call: ToolCall) -> ToolResult:

        denied = self._permissions.allow(call)

        if denied is not None:
            return denied

        tool = self.get(call.tool)

        if tool is None:

            return ToolResult(
                success=False,
                message=f"Unknown tool '{call.tool}'.",
            )

        return tool.execute(call)

    def available_tools(self) -> list[ToolMetadata]:

        return [tool.metadata for tool in self._tools.values()]

    def describe(self) -> dict[str, dict[str, str]]:

        return {
            tool.metadata.name: tool.metadata.actions
            for tool in self._tools.values()
        }