from __future__ import annotations

from pathlib import Path

from schemas.result import ToolResult
from schemas.tool import ToolCall
from tools.base import BaseTool


class FileSystemTool(BaseTool):
    """
    Safe filesystem operations inside the workspace directory.
    """

    name = "filesystem"
    description = "Manage files and directories."

    def __init__(self, workspace: Path):
        self.workspace = workspace.resolve()

        self._actions = {
            "create_folder": self._create_folder,
            "list_directory": self._list_directory,
        }

    def execute(self, call: ToolCall) -> ToolResult:
        handler = self._actions.get(call.action)

        if handler is None:
            return ToolResult(
                success=False,
                message=f"Unknown filesystem action: {call.action}",
            )

        return handler(call)

    def _create_folder(self, call: ToolCall) -> ToolResult:
        name = call.arguments.get("name")

        if not name:
            return ToolResult(
                success=False,
                message="Missing folder name.",
            )

        path = self.workspace / name

        path.mkdir(parents=True, exist_ok=True)

        return ToolResult(
            success=True,
            message=f"Folder '{name}' created.",
            data={
                "path": str(path),
            },
        )

    def _list_directory(self, call: ToolCall) -> ToolResult:
        files = sorted(
            item.name
            for item in self.workspace.iterdir()
        )

        return ToolResult(
            success=True,
            message="Directory listed.",
            data={
                "files": files,
            },
        )