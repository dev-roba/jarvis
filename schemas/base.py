from __future__ import annotations

from abc import ABC, abstractmethod

from schemas.result import ToolResult
from schemas.tool import ToolCall


class BaseTool(ABC):
    """
    Base class for every JARVIS tool.
    """

    name: str
    description: str

    @abstractmethod
    def execute(self, call: ToolCall) -> ToolResult:
        """
        Execute a validated tool request.
        """
        raise NotImplementedError