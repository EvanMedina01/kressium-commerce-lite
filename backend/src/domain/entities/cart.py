"""Cart and CartItem entities."""

from dataclasses import dataclass, field
from datetime import datetime

from ..exceptions import InsufficientStockError, InvalidQuantityError, ValidationError
from ..value_objects import CartId, CustomerId, Money, ProductId, Quantity


@dataclass
class CartItem:
    """
    Cart item representing a product and quantity in a cart.

    Invariants:
    - Quantity must be > 0
    - Unit price must be >= 0
    """

    product_id: ProductId
    product_name: str
    unit_price: Money
    quantity: Quantity
    sku: str

    def __post_init__(self) -> None:
        """Validate cart item invariants."""
        if not self.product_name or not self.product_name.strip():
            raise ValidationError("Product name cannot be empty")

        if not self.sku or not self.sku.strip():
            raise ValidationError("SKU cannot be empty")

    @property
    def subtotal(self) -> Money:
        """Calculate subtotal for this cart item."""
        return self.unit_price * self.quantity.value

    def increase_quantity(self, additional: Quantity) -> None:
        """Increase item quantity."""
        self.quantity = self.quantity + additional

    def decrease_quantity(self, amount: Quantity) -> None:
        """Decrease item quantity."""
        try:
            self.quantity = self.quantity - amount
        except InvalidQuantityError as e:
            raise InvalidQuantityError(
                "Cannot decrease quantity below 1. Consider removing item instead."
            ) from e

    def set_quantity(self, new_quantity: Quantity) -> None:
        """Set item quantity to specific value."""
        self.quantity = new_quantity

    def __eq__(self, other: object) -> bool:
        """Check equality based on product ID."""
        if not isinstance(other, CartItem):
            return False
        return self.product_id == other.product_id


@dataclass
class Cart:
    """
    Shopping cart entity.

    Invariants:
    - All items must have same currency
    - Cannot checkout empty cart
    """

    id: CartId
    customer_id: CustomerId
    items: list[CartItem] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def add_item(
        self,
        product_id: ProductId,
        product_name: str,
        sku: str,
        unit_price: Money,
        quantity: Quantity,
        available_stock: int,
    ) -> None:
        """
        Add item to cart or increase quantity if already exists.

        Args:
            product_id: Product identifier
            product_name: Product name
            sku: Product SKU
            unit_price: Unit price of the product
            quantity: Quantity to add
            available_stock: Available stock to validate against

        Raises:
            InsufficientStockError: If requested quantity exceeds available stock
            ValidationError: If currency mismatch
        """
        # Check stock availability
        existing_item = self.find_item(product_id)
        total_requested = quantity.value
        if existing_item:
            total_requested += existing_item.quantity.value

        if total_requested > available_stock:
            raise InsufficientStockError(
                f"Cannot add {quantity.value} items. "
                f"Cart has {existing_item.quantity.value if existing_item else 0}, "
                f"available stock: {available_stock}"
            )

        # Check currency consistency
        if self.items and self.items[0].unit_price.currency != unit_price.currency:
            raise ValidationError(
                f"Currency mismatch: cart uses {self.items[0].unit_price.currency}, "
                f"item uses {unit_price.currency}"
            )

        # Add or update item
        if existing_item:
            existing_item.increase_quantity(quantity)
        else:
            new_item = CartItem(
                product_id=product_id,
                product_name=product_name,
                sku=sku,
                unit_price=unit_price,
                quantity=quantity,
            )
            self.items.append(new_item)

        self.updated_at = datetime.utcnow()

    def remove_item(self, product_id: ProductId) -> None:
        """Remove item from cart."""
        self.items = [item for item in self.items if item.product_id != product_id]
        self.updated_at = datetime.utcnow()

    def update_item_quantity(self, product_id: ProductId, new_quantity: Quantity, available_stock: int) -> None:
        """
        Update quantity of an item in the cart.

        Raises:
            ValidationError: If item not found
            InsufficientStockError: If new quantity exceeds available stock
        """
        item = self.find_item(product_id)
        if not item:
            raise ValidationError(f"Item {product_id} not found in cart")

        if new_quantity.value > available_stock:
            raise InsufficientStockError(
                f"Requested quantity {new_quantity.value} exceeds available stock {available_stock}"
            )

        item.set_quantity(new_quantity)
        self.updated_at = datetime.utcnow()

    def find_item(self, product_id: ProductId) -> CartItem | None:
        """Find item in cart by product ID."""
        for item in self.items:
            if item.product_id == product_id:
                return item
        return None

    def clear(self) -> None:
        """Remove all items from cart."""
        self.items.clear()
        self.updated_at = datetime.utcnow()

    def is_empty(self) -> bool:
        """Check if cart has no items."""
        return len(self.items) == 0

    def get_currency(self) -> str | None:
        """Get cart currency (from first item)."""
        if not self.items:
            return None
        return self.items[0].unit_price.currency

    def calculate_subtotal(self) -> Money:
        """Calculate cart subtotal (sum of all item subtotals)."""
        if not self.items:
            raise ValidationError("Cannot calculate subtotal of empty cart")

        currency = self.get_currency()
        if not currency:
            raise ValidationError("Cannot determine cart currency")

        total = Money.zero(currency)
        for item in self.items:
            total = total + item.subtotal

        return total

    def item_count(self) -> int:
        """Get total number of items (not unique products)."""
        return sum(item.quantity.value for item in self.items)

    def __eq__(self, other: object) -> bool:
        """Check equality based on ID."""
        if not isinstance(other, Cart):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Make hashable based on ID."""
        return hash(self.id)
