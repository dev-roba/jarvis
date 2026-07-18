from __future__ import annotations

from pathlib import Path

from schemas.metadata import ToolMetadata
from schemas.result import ToolResult
from schemas.tool import ToolCall
from tools.base import BaseTool


class FileSystemTool(BaseTool):

    metadata = ToolMetadata(
        name="filesystem",
        description="Manage files and directories.",
        actions={
            "create_folder": "Create a folder.",
            "list_directory": "List directory contents.",
        },
    )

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
                message=f"Unknown action '{call.action}'.",
            )

        return handler(call)

    def _create_folder(self, call: ToolCall) -> ToolResult:

        folder_name = call.arguments.get("name")

        if not folder_name:

            return ToolResult(
                success=False,
                message="Folder name missing.",
            )

        folder = self.workspace / folder_name

        folder.mkdir(parents=True, exist_ok=True)

        return ToolResult(
            success=True,
            message=f"Folder '{folder_name}' created.",
            data={
                "path": str(folder),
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