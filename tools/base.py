from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BaseTool(ABC):
    """
    Base class for every JARVIS tool.
    """

    name: str
    description: str

    @abstractmethod
    def execute(self, **kwargs: Any) -> Any:
        """
        Execute the tool.

        Every tool implements this method.
        """
        raise NotImplementedError