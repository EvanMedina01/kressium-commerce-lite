"""Customer entity."""

from dataclasses import dataclass, field
from datetime import datetime

from ..exceptions import ValidationError
from ..value_objects import Address, CustomerId, Email


@dataclass
class Customer:
    """
    Customer entity representing users who can place orders.

    Invariants:
    - Email must be valid and unique (enforced at repo level)
    - Name must not be empty
    """

    id: CustomerId
    email: Email
    first_name: str
    last_name: str
    phone: str | None = None
    default_shipping_address: Address | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self) -> None:
        """Validate customer invariants."""
        self._validate()

    def _validate(self) -> None:
        """Validate all customer invariants."""
        if not self.first_name or not self.first_name.strip():
            raise ValidationError("First name cannot be empty")

        if not self.last_name or not self.last_name.strip():
            raise ValidationError("Last name cannot be empty")

        if len(self.first_name) > 100:
            raise ValidationError("First name too long (maximum 100 characters)")

        if len(self.last_name) > 100:
            raise ValidationError("Last name too long (maximum 100 characters)")

        if self.phone and len(self.phone) > 20:
            raise ValidationError("Phone number too long (maximum 20 characters)")

    @property
    def full_name(self) -> str:
        """Get customer's full name."""
        return f"{self.first_name} {self.last_name}"

    def update_contact_info(
        self,
        email: Email | None = None,
        phone: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
    ) -> None:
        """Update customer contact information."""
        if email is not None:
            self.email = email

        if phone is not None:
            if len(phone) > 20:
                raise ValidationError("Phone number too long (maximum 20 characters)")
            self.phone = phone

        if first_name is not None:
            if not first_name or not first_name.strip():
                raise ValidationError("First name cannot be empty")
            if len(first_name) > 100:
                raise ValidationError("First name too long (maximum 100 characters)")
            self.first_name = first_name

        if last_name is not None:
            if not last_name or not last_name.strip():
                raise ValidationError("Last name cannot be empty")
            if len(last_name) > 100:
                raise ValidationError("Last name too long (maximum 100 characters)")
            self.last_name = last_name

        self.updated_at = datetime.utcnow()

    def set_default_shipping_address(self, address: Address) -> None:
        """Set default shipping address."""
        self.default_shipping_address = address
        self.updated_at = datetime.utcnow()

    def __eq__(self, other: object) -> bool:
        """Check equality based on ID."""
        if not isinstance(other, Customer):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Make hashable based on ID."""
        return hash(self.id)
