"""Address value object for shipping."""

from dataclasses import dataclass

from ..exceptions import ValidationError


@dataclass(frozen=True)
class Address:
    """
    Value object representing a physical address for shipping.

    Invariants:
    - All required fields must be non-empty
    - Postal code must be valid format
    """

    street: str
    city: str
    state: str
    postal_code: str
    country: str
    additional_info: str | None = None

    def __post_init__(self) -> None:
        """Validate address fields."""
        # Validate required fields
        if not self.street or not self.street.strip():
            raise ValidationError("Street address is required")

        if not self.city or not self.city.strip():
            raise ValidationError("City is required")

        if not self.state or not self.state.strip():
            raise ValidationError("State/Province is required")

        if not self.postal_code or not self.postal_code.strip():
            raise ValidationError("Postal code is required")

        if not self.country or not self.country.strip():
            raise ValidationError("Country is required")

        # Normalize strings
        object.__setattr__(self, "street", self.street.strip())
        object.__setattr__(self, "city", self.city.strip())
        object.__setattr__(self, "state", self.state.strip())
        object.__setattr__(self, "postal_code", self.postal_code.strip())
        object.__setattr__(self, "country", self.country.strip().upper())

        if self.additional_info:
            object.__setattr__(self, "additional_info", self.additional_info.strip())

        # Length validations
        if len(self.street) > 200:
            raise ValidationError("Street address too long (max 200 characters)")

        if len(self.city) > 100:
            raise ValidationError("City name too long (max 100 characters)")

        if len(self.postal_code) > 20:
            raise ValidationError("Postal code too long (max 20 characters)")

        if len(self.country) != 2:
            raise ValidationError("Country must be 2-letter ISO code")

    def __str__(self) -> str:
        """String representation."""
        parts = [
            self.street,
            self.city,
            self.state,
            self.postal_code,
            self.country,
        ]
        return ", ".join(parts)

    def to_dict(self) -> dict[str, str | None]:
        """Convert to dictionary representation."""
        return {
            "street": self.street,
            "city": self.city,
            "state": self.state,
            "postal_code": self.postal_code,
            "country": self.country,
            "additional_info": self.additional_info,
        }

    def is_same_country(self, other: "Address") -> bool:
        """Check if address is in the same country."""
        return self.country == other.country
