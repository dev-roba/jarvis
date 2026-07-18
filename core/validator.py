from __future__ import annotations

from schemas.execution import ExecutionPlan
from schemas.result import ToolResult

from core.registry import ToolRegistry


class PlanValidator:
    """
    Ensures every ToolCall references a registered tool.
    """

    def __init__(
        self,
        registry: ToolRegistry,
    ):
        self.registry = registry

    def validate(
        self,
        plan: ExecutionPlan,
    ) -> ToolResult | None:

        for step in plan.steps:

            if self.registry.get(step.tool) is None:

                return ToolResult(
                    success=False,
                    message=f"Unknown tool '{step.tool}'.",
                )

        return None