from __future__ import annotations

from tools.base import BaseTool
from schemas.tool import ToolCall
from schemas.result import ToolResult


class ToolRegistry:
    """
    Stores and executes all registered tools.
    """

    def __init__(self) -> None:
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        """
        Register a tool instance.
        """
        self._tools[tool.name] = tool

    def get(self, name: str) -> BaseTool | None:
        """
        Retrieve a tool by name.
        """
        return self._tools.get(name)

    def list_tools(self) -> list[str]:
        """
        List all registered tool names.
        """
        return sorted(self._tools.keys())

    def execute(self, call: ToolCall) -> ToolResult:
        """
        Execute a ToolCall using the registered tool.
        """
        tool = self.get(call.tool)

        if tool is None:
            return ToolResult(
                success=False,
                message=f"Unknown tool: {call.tool}",
            )

        return tool.execute(call)