from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class ToolMetadata:
    """
    Describes a tool and its capabilities.
    """

    name: str
    description: str
    actions: dict[str, str] = field(default_factory=dict)