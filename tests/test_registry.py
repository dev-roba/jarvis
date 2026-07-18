from core.permissions import PermissionManager
from core.registry import ToolRegistry
from schemas.metadata import ToolMetadata
from schemas.result import ToolResult
from schemas.tool import ToolCall
from tools.base import BaseTool


class DummyTool(BaseTool):

    metadata = ToolMetadata(
        name="dummy",
        description="Dummy tool",
        actions={
            "run": "Execute dummy.",
        },
    )

    def execute(self, call: ToolCall) -> ToolResult:

        return ToolResult(
            success=True,
            message=f"Executed {call.action}",
        )


def test_register_tool():

    registry = ToolRegistry(PermissionManager())

    registry.register(DummyTool())

    assert registry.get("dummy") is not None


def test_execute_tool():

    registry = ToolRegistry(PermissionManager())

    registry.register(DummyTool())

    result = registry.execute(
        ToolCall(
            tool="dummy",
            action="run",
        )
    )

    assert result.success
    assert result.message == "Executed run"


def test_unknown_tool():

    registry = ToolRegistry(PermissionManager())

    result = registry.execute(
        ToolCall(
            tool="ghost",
            action="run",
        )
    )

    assert not result.success


def test_describe():

    registry = ToolRegistry(PermissionManager())

    registry.register(DummyTool())

    description = registry.describe()

    assert "dummy" in description
    assert "run" in description["dummy"]