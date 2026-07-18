from __future__ import annotations

from ai.planner import Planner

from schemas.execution import ExecutionPlan
from schemas.planner_result import PlannerResult
from schemas.tool import ToolCall


class RulePlanner(Planner):

    def plan(
        self,
        prompt: str,
    ) -> PlannerResult:

        prompt = prompt.strip().lower()

        plan = ExecutionPlan()

        if prompt.startswith("create folder "):

            folder = prompt.replace(
                "create folder ",
                "",
                1,
            )

            plan.steps.append(

                ToolCall(
                    tool="filesystem",
                    action="create_folder",
                    arguments={
                        "name": folder,
                    },
                )

            )

            return PlannerResult(
                success=True,
                reasoning="Matched create_folder rule.",
                plan=plan,
            )

        if prompt == "list directory":

            plan.steps.append(

                ToolCall(
                    tool="filesystem",
                    action="list_directory",
                )

            )

            return PlannerResult(
                success=True,
                reasoning="Matched list_directory rule.",
                plan=plan,
            )

        return PlannerResult(
            success=False,
            reasoning="No rule matched.",
            errors=[
                "Unknown request.",
            ],
        )