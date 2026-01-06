"""Response DTOs for application layer."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class MoneyDTO:
    """Money data transfer object."""

    amount: str
    currency: str


@dataclass
class ProductDTO:
    """Product data transfer object."""

    id: str
    sku: str
    name: str
    price: MoneyDTO
    stock: int
    description: str | None
    weight: float | None
    category: str | None
    image_url: str | None
    created_at: datetime
    updated_at: datetime


@dataclass
class CartItemDTO:
    """Cart item data transfer object."""

    product_id: str
    product_name: str
    sku: str
    unit_price: MoneyDTO
    quantity: int
    subtotal: MoneyDTO


@dataclass
class CartDTO:
    """Cart data transfer object."""

    id: str
    customer_id: str
    items: list[CartItemDTO]
    subtotal: MoneyDTO | None
    item_count: int
    created_at: datetime
    updated_at: datetime


@dataclass
class OrderLineDTO:
    """Order line data transfer object."""

    product_id: str
    product_name: str
    sku: str
    unit_price: MoneyDTO
    quantity: int
    subtotal: MoneyDTO


@dataclass
class AddressDTO:
    """Address data transfer object."""

    street: str
    city: str
    state: str
    postal_code: str
    country: str
    additional_info: str | None = None


@dataclass
class OrderDTO:
    """Order data transfer object."""

    id: str
    customer_id: str
    lines: list[OrderLineDTO]
    shipping_address: AddressDTO
    status: str
    subtotal: MoneyDTO
    tax_amount: MoneyDTO
    shipping_cost: MoneyDTO
    total: MoneyDTO
    payment_method_token: str | None
    shipping_method: str | None
    tracking_number: str | None
    created_at: datetime
    updated_at: datetime
    paid_at: datetime | None
    shipped_at: datetime | None
    cancelled_at: datetime | None


@dataclass
class CustomerDTO:
    """Customer data transfer object."""

    id: str
    email: str
    first_name: str
    last_name: str
    full_name: str
    phone: str | None
    default_shipping_address: AddressDTO | None
    created_at: datetime
    updated_at: datetime


@dataclass
class CheckoutResultDTO:
    """Checkout result data transfer object."""

    order: OrderDTO
    message: str


@dataclass
class PaymentResultDTO:
    """Payment result data transfer object."""

    success: bool
    order: OrderDTO
    transaction_id: str
    message: str
