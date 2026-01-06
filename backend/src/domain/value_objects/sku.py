"""SKU (Stock Keeping Unit) value object."""

import re
from dataclasses import dataclass

from ..exceptions import InvalidSkuError


@dataclass(frozen=True)
class Sku:
    """
    Value object representing a Stock Keeping Unit identifier.

    Invariants:
    - Must be alphanumeric with hyphens/underscores
    - Length between 3-50 characters
    - Stored in uppercase
    """

    value: str

    # SKU pattern: alphanumeric, hyphens, underscores
    SKU_PATTERN = re.compile(r"^[A-Z0-9_-]+$")
    MIN_LENGTH = 3
    MAX_LENGTH = 50

    def __post_init__(self) -> None:
        """Validate SKU format."""
        if not self.value:
            raise InvalidSkuError("SKU cannot be empty")

        # Normalize to uppercase
        normalized = self.value.upper().strip()
        object.__setattr__(self, "value", normalized)

        if len(normalized) < self.MIN_LENGTH:
            raise InvalidSkuError(
                f"SKU too short (min {self.MIN_LENGTH} characters): {normalized}"
            )

        if len(normalized) > self.MAX_LENGTH:
            raise InvalidSkuError(
                f"SKU too long (max {self.MAX_LENGTH} characters): {normalized}"
            )

        if not self.SKU_PATTERN.match(normalized):
            raise InvalidSkuError(
                f"SKU must be alphanumeric with hyphens/underscores: {normalized}"
            )

    def __str__(self) -> str:
        """String representation."""
        return self.value

    def __repr__(self) -> str:
        """Developer representation."""
        return f"Sku('{self.value}')"

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, Sku):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        """Make hashable."""
        return hash(self.value)
