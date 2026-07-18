from __future__ import annotations

from dataclasses import dataclass, field

from schemas.execution import ExecutionPlan


@dataclass(slots=True)
class PlannerResult:
    """
    Result returned by every planner.
    """

    success: bool

    plan: ExecutionPlan = field(default_factory=ExecutionPlan)

    reasoning: str = ""

    errors: list[str] = field(default_factory=list)