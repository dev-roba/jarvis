from __future__ import annotations

from abc import ABC, abstractmethod

from schemas.planner_result import PlannerResult


class Planner(ABC):
    """
    Base class for every planner.
    """

    @abstractmethod
    def plan(
        self,
        prompt: str,
    ) -> PlannerResult:
        raise NotImplementedError