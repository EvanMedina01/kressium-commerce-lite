"""Base domain event class."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class DomainEvent:
    """
    Base class for all domain events.

    Domain events represent something that happened in the domain
    that domain experts care about.
    """

    event_id: str = field(default_factory=lambda: str(__import__("uuid").uuid4()), kw_only=True)
    occurred_at: datetime = field(default_factory=datetime.utcnow, kw_only=True)
    event_type: str = field(init=False, default="")

    def __post_init__(self) -> None:
        """Set event type from class name."""
        self.event_type = self.__class__.__name__

    def to_dict(self) -> dict[str, Any]:
        """Convert event to dictionary."""
        return {
            "event_id": self.event_id,
            "event_type": self.event_type,
            "occurred_at": self.occurred_at.isoformat(),
        }
