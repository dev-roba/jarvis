from dataclasses import dataclass, field

from schemas.tool import ToolCall


@dataclass(slots=True)
class ExecutionPlan:
    """
    Ordered list of tool calls produced by the planner.
    """

    steps: list[ToolCall] = field(default_factory=list)