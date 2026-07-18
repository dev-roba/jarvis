from pathlib import Path

from schemas.tool import ToolCall
from tools.filesystem import FileSystemTool


def test_create_folder(tmp_path: Path):

    tool = FileSystemTool(tmp_path)

    result = tool.execute(
        ToolCall(
            tool="filesystem",
            action="create_folder",
            arguments={
                "name": "portfolio",
            },
        )
    )

    assert result.success
    assert (tmp_path / "portfolio").exists()


def test_list_directory(tmp_path: Path):

    (tmp_path / "demo").mkdir()

    tool = FileSystemTool(tmp_path)

    result = tool.execute(
        ToolCall(
            tool="filesystem",
            action="list_directory",
        )
    )

    assert result.success
    assert "demo" in result.data["files"]