"""Quantity value object for items/products."""

from dataclasses import dataclass
from typing import Self

from ..exceptions import InvalidQuantityError


@dataclass(frozen=True)
class Quantity:
    """
    Value object representing a quantity of items.

    Invariants:
    - Value must be > 0 (positive integer)
    """

    value: int

    def __post_init__(self) -> None:
        """Validate quantity invariants."""
        if not isinstance(self.value, int):
            raise InvalidQuantityError(f"Quantity must be an integer, got: {type(self.value)}")

        if self.value <= 0:
            raise InvalidQuantityError(f"Quantity must be positive, got: {self.value}")

    def __add__(self, other: Self) -> Self:
        """Add two quantities."""
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot add Quantity to {type(other)}")

        return Quantity(value=self.value + other.value)

    def __sub__(self, other: Self) -> Self:
        """Subtract two quantities."""
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot subtract {type(other)} from Quantity")

        result = self.value - other.value
        if result <= 0:
            raise InvalidQuantityError("Subtraction would result in non-positive quantity")

        return Quantity(value=result)

    def __mul__(self, multiplier: int) -> Self:
        """Multiply quantity by an integer."""
        if not isinstance(multiplier, int):
            raise TypeError(f"Cannot multiply Quantity by {type(multiplier)}")

        if multiplier <= 0:
            raise InvalidQuantityError("Multiplier must be positive")

        return Quantity(value=self.value * multiplier)

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, Quantity):
            return False
        return self.value == other.value

    def __lt__(self, other: Self) -> bool:
        """Less than comparison."""
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot compare Quantity to {type(other)}")
        return self.value < other.value

    def __le__(self, other: Self) -> bool:
        """Less than or equal comparison."""
        return self == other or self < other

    def __gt__(self, other: Self) -> bool:
        """Greater than comparison."""
        return not self <= other

    def __ge__(self, other: Self) -> bool:
        """Greater than or equal comparison."""
        return not self < other

    def __int__(self) -> int:
        """Convert to int."""
        return self.value

    def __str__(self) -> str:
        """String representation."""
        return str(self.value)

    def __repr__(self) -> str:
        """Developer representation."""
        return f"Quantity({self.value})"
