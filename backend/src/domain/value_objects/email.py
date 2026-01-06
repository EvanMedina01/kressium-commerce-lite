"""Email value object with validation."""

import re
from dataclasses import dataclass

from ..exceptions import InvalidEmailError


@dataclass(frozen=True)
class Email:
    """
    Value object representing an email address.

    Invariants:
    - Must be valid email format
    - Stored in lowercase
    """

    value: str

    # Basic email regex pattern
    EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

    def __post_init__(self) -> None:
        """Validate email format."""
        if not self.value:
            raise InvalidEmailError("Email cannot be empty")

        # Normalize to lowercase
        object.__setattr__(self, "value", self.value.lower().strip())

        if not self.EMAIL_PATTERN.match(self.value):
            raise InvalidEmailError(f"Invalid email format: {self.value}")

        if len(self.value) > 254:  # RFC 5321
            raise InvalidEmailError("Email too long (max 254 characters)")

    def __str__(self) -> str:
        """String representation."""
        return self.value

    def __repr__(self) -> str:
        """Developer representation."""
        return f"Email('{self.value}')"

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, Email):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        """Make hashable."""
        return hash(self.value)

    @property
    def domain(self) -> str:
        """Extract domain part of email."""
        return self.value.split("@")[1]

    @property
    def local_part(self) -> str:
        """Extract local part of email."""
        return self.value.split("@")[0]
