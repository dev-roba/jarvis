from __future__ import annotations

from ai.planner import Planner

from core.registry import ToolRegistry
from core.validator import PlanValidator

from schemas.result import ToolResult


class Agent:

    def __init__(

        self,

        planner: Planner,

        registry: ToolRegistry,

    ):

        self.planner = planner

        self.registry = registry

        self.validator = PlanValidator(registry)

    def handle(
        self,
        prompt: str,
    ) -> list[ToolResult]:

        planning = self.planner.plan(prompt)

        if not planning.success:

            return [

                ToolResult(
                    success=False,
                    message="\n".join(planning.errors),
                )

            ]

        validation = self.validator.validate(
            planning.plan,
        )

        if validation is not None:

            return [validation]

        results = []

        for call in planning.plan.steps:

            results.append(

                self.registry.execute(call)

            )

        return results