"""Product entity."""

from dataclasses import dataclass, field
from datetime import datetime

from ..exceptions import InsufficientStockError, InvalidQuantityError, ValidationError
from ..value_objects import Money, ProductId, Quantity, Sku


@dataclass
class Product:
    """
    Product entity representing items in the catalog.

    Invariants:
    - Price must be >= 0
    - Stock must be >= 0
    - SKU must be unique (enforced at repo level)
    - Name must not be empty
    """

    id: ProductId
    sku: Sku
    name: str
    price: Money
    stock: int
    description: str | None = None
    weight: float | None = None  # in kg
    category: str | None = None
    image_url: str | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self) -> None:
        """Validate product invariants."""
        self._validate()

    def _validate(self) -> None:
        """Validate all product invariants."""
        if not self.name or not self.name.strip():
            raise ValidationError("Product name cannot be empty")

        if len(self.name) < 3:
            raise ValidationError("Product name too short (minimum 3 characters)")

        if len(self.name) > 200:
            raise ValidationError("Product name too long (maximum 200 characters)")

        if self.stock < 0:
            raise ValidationError(f"Stock cannot be negative: {self.stock}")

        if self.weight is not None and self.weight < 0:
            raise ValidationError(f"Weight cannot be negative: {self.weight}")

        if self.description and len(self.description) > 2000:
            raise ValidationError("Description too long (maximum 2000 characters)")

    def has_sufficient_stock(self, quantity: Quantity) -> bool:
        """Check if product has sufficient stock for requested quantity."""
        return self.stock >= quantity.value

    def reserve_stock(self, quantity: Quantity) -> None:
        """
        Reserve stock for an order.

        Raises:
            InsufficientStockError: If not enough stock available
        """
        if not self.has_sufficient_stock(quantity):
            raise InsufficientStockError(
                f"Insufficient stock for product {self.sku}. "
                f"Requested: {quantity.value}, Available: {self.stock}"
            )

        self.stock -= quantity.value
        self.updated_at = datetime.utcnow()

    def release_stock(self, quantity: Quantity) -> None:
        """Release previously reserved stock (e.g., when order is cancelled)."""
        self.stock += quantity.value
        self.updated_at = datetime.utcnow()

    def update_price(self, new_price: Money) -> None:
        """Update product price."""
        if new_price.currency != self.price.currency:
            raise ValidationError(
                f"Cannot change currency from {self.price.currency} to {new_price.currency}"
            )

        self.price = new_price
        self.updated_at = datetime.utcnow()

    def update_stock(self, new_stock: int) -> None:
        """Update product stock level."""
        if new_stock < 0:
            raise InvalidQuantityError(f"Stock cannot be negative: {new_stock}")

        self.stock = new_stock
        self.updated_at = datetime.utcnow()

    def update_details(
        self,
        name: str | None = None,
        description: str | None = None,
        category: str | None = None,
        weight: float | None = None,
        image_url: str | None = None,
    ) -> None:
        """Update product details."""
        if name is not None:
            if not name or not name.strip():
                raise ValidationError("Product name cannot be empty")
            if len(name) < 3 or len(name) > 200:
                raise ValidationError("Product name must be between 3-200 characters")
            self.name = name

        if description is not None:
            if len(description) > 2000:
                raise ValidationError("Description too long (maximum 2000 characters)")
            self.description = description

        if category is not None:
            self.category = category

        if weight is not None:
            if weight < 0:
                raise ValidationError(f"Weight cannot be negative: {weight}")
            self.weight = weight

        if image_url is not None:
            self.image_url = image_url

        self.updated_at = datetime.utcnow()

    def is_available(self) -> bool:
        """Check if product is available for purchase."""
        return self.stock > 0

    def __eq__(self, other: object) -> bool:
        """Check equality based on ID."""
        if not isinstance(other, Product):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Make hashable based on ID."""
        return hash(self.id)
