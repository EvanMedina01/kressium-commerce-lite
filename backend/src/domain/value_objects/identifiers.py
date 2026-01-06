"""Entity identifiers as value objects."""

import uuid
from dataclasses import dataclass

from ..exceptions import ValidationError


@dataclass(frozen=True)
class EntityId:
    """Base class for entity identifiers."""

    value: str

    def __post_init__(self) -> None:
        """Validate UUID format."""
        if not self.value:
            raise ValidationError(f"{self.__class__.__name__} cannot be empty")

        # Validate UUID format
        try:
            uuid.UUID(self.value)
        except ValueError as e:
            raise ValidationError(f"Invalid UUID format for {self.__class__.__name__}: {self.value}") from e

    def __str__(self) -> str:
        """String representation."""
        return self.value

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, self.__class__):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        """Make hashable."""
        return hash(self.value)

    @classmethod
    def generate(cls) -> "EntityId":
        """Generate a new unique identifier."""
        return cls(value=str(uuid.uuid4()))


@dataclass(frozen=True)
class ProductId(EntityId):
    """Product identifier."""

    pass


@dataclass(frozen=True)
class CartId(EntityId):
    """Cart identifier."""

    pass


@dataclass(frozen=True)
class OrderId(EntityId):
    """Order identifier."""

    pass


@dataclass(frozen=True)
class CustomerId(EntityId):
    """Customer identifier."""

    pass
