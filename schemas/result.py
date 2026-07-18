from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ToolResult:
    """
    Standard result returned by every tool.
    """

    success: bool
    message: str
    data: dict[str, Any] = field(default_factory=dict)