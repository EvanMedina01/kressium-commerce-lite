"""Order and OrderLine entities with state machine."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from ..exceptions import InvalidStateTransition, ValidationError
from ..value_objects import Address, CustomerId, Money, OrderId, ProductId, Quantity


class OrderStatus(str, Enum):
    """Order status enumeration."""

    PENDING_PAYMENT = "pending_payment"
    PAID = "paid"
    SHIPPED = "shipped"
    CANCELLED = "cancelled"


@dataclass
class OrderLine:
    """
    Order line representing a product in an order.

    Immutable once created (order snapshot).
    """

    product_id: ProductId
    product_name: str
    sku: str
    unit_price: Money
    quantity: Quantity

    def __post_init__(self) -> None:
        """Validate order line."""
        if not self.product_name or not self.product_name.strip():
            raise ValidationError("Product name cannot be empty")

        if not self.sku or not self.sku.strip():
            raise ValidationError("SKU cannot be empty")

    @property
    def subtotal(self) -> Money:
        """Calculate line subtotal."""
        return self.unit_price * self.quantity.value

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, OrderLine):
            return False
        return self.product_id == other.product_id and self.quantity == other.quantity


@dataclass
class Order:
    """
    Order entity representing a customer purchase.

    State machine:
    PENDING_PAYMENT -> PAID -> SHIPPED
                    -> CANCELLED (from PENDING_PAYMENT or PAID)

    Invariants:
    - All lines must have same currency
    - Cannot modify order after creation (snapshot of cart at checkout)
    - State transitions must be valid
    """

    id: OrderId
    customer_id: CustomerId
    lines: list[OrderLine]
    shipping_address: Address
    status: OrderStatus = OrderStatus.PENDING_PAYMENT
    subtotal: Money = field(init=False)
    tax_amount: Money = field(init=False)
    shipping_cost: Money = field(init=False)
    total: Money = field(init=False)
    payment_method_token: str | None = None
    shipping_method: str | None = None
    tracking_number: str | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    paid_at: datetime | None = None
    shipped_at: datetime | None = None
    cancelled_at: datetime | None = None

    def __post_init__(self) -> None:
        """Validate order and calculate totals."""
        if not self.lines:
            raise ValidationError("Order must have at least one line")

        # Currency consistency check
        currency = self.lines[0].unit_price.currency
        for line in self.lines:
            if line.unit_price.currency != currency:
                raise ValidationError("All order lines must have the same currency")

    def set_amounts(
        self,
        subtotal: Money,
        tax_amount: Money,
        shipping_cost: Money,
        total: Money,
    ) -> None:
        """
        Set order amounts (called after checkout calculations).

        Must be called before order is persisted.
        """
        # Validate currency consistency
        currency = subtotal.currency
        if any(
            amount.currency != currency
            for amount in [tax_amount, shipping_cost, total]
        ):
            raise ValidationError("All amounts must have the same currency")

        self.subtotal = subtotal
        self.tax_amount = tax_amount
        self.shipping_cost = shipping_cost
        self.total = total

    def mark_as_paid(self, payment_method_token: str) -> None:
        """
        Mark order as paid.

        Allowed transitions: PENDING_PAYMENT -> PAID

        Raises:
            InvalidStateTransition: If not in PENDING_PAYMENT state
        """
        if self.status != OrderStatus.PENDING_PAYMENT:
            raise InvalidStateTransition(
                f"Cannot mark as paid from status {self.status}. "
                "Order must be in PENDING_PAYMENT status."
            )

        self.status = OrderStatus.PAID
        self.payment_method_token = payment_method_token
        self.paid_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def mark_as_shipped(self, tracking_number: str) -> None:
        """
        Mark order as shipped.

        Allowed transitions: PAID -> SHIPPED

        Raises:
            InvalidStateTransition: If not in PAID state
        """
        if self.status != OrderStatus.PAID:
            raise InvalidStateTransition(
                f"Cannot ship from status {self.status}. Order must be PAID first."
            )

        self.status = OrderStatus.SHIPPED
        self.tracking_number = tracking_number
        self.shipped_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def cancel(self) -> None:
        """
        Cancel order.

        Allowed transitions:
        - PENDING_PAYMENT -> CANCELLED
        - PAID -> CANCELLED (refund would be handled separately)

        Not allowed from SHIPPED or already CANCELLED.

        Raises:
            InvalidStateTransition: If order cannot be cancelled
        """
        if self.status == OrderStatus.CANCELLED:
            raise InvalidStateTransition("Order is already cancelled")

        if self.status == OrderStatus.SHIPPED:
            raise InvalidStateTransition(
                "Cannot cancel shipped order. Use return process instead."
            )

        self.status = OrderStatus.CANCELLED
        self.cancelled_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def is_cancellable(self) -> bool:
        """Check if order can be cancelled."""
        return self.status in [OrderStatus.PENDING_PAYMENT, OrderStatus.PAID]

    def is_paid(self) -> bool:
        """Check if order is paid."""
        return self.status in [OrderStatus.PAID, OrderStatus.SHIPPED]

    def get_currency(self) -> str:
        """Get order currency."""
        return self.lines[0].unit_price.currency

    def line_count(self) -> int:
        """Get total number of items in order."""
        return sum(line.quantity.value for line in self.lines)

    def __eq__(self, other: object) -> bool:
        """Check equality based on ID."""
        if not isinstance(other, Order):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Make hashable based on ID."""
        return hash(self.id)
