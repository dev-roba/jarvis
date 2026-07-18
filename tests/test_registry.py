from core.registry import ToolRegistry
from schemas.result import ToolResult
from schemas.tool import ToolCall
from tools.base import BaseTool


class DummyTool(BaseTool):
    name = "dummy"
    description = "Dummy testing tool"

    def execute(self, call: ToolCall) -> ToolResult:
        return ToolResult(
            success=True,
            message=f"Executed {call.action}",
        )


def test_register_tool():
    registry = ToolRegistry()

    registry.register(DummyTool())

    assert registry.get("dummy") is not None


def test_execute_tool():
    registry = ToolRegistry()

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
    registry = ToolRegistry()

    result = registry.execute(
        ToolCall(
            tool="ghost",
            action="run",
        )
    )

    assert result.success is False