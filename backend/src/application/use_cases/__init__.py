"""Application use cases."""

from .cart_use_cases import (
    AddToCart,
    ClearCart,
    CreateCart,
    GetCart,
    RemoveFromCart,
    UpdateCartItemQuantity,
)
from .checkout_use_case import Checkout
from .order_use_cases import (
    CancelOrder,
    GetOrder,
    ListCustomerOrders,
    PayOrder,
    ShipOrder,
)
from .product_use_cases import (
    CreateProduct,
    GetProduct,
    ListProducts,
    UpdateProductStock,
)

__all__ = [
    # Cart
    "AddToCart",
    "ClearCart",
    "CreateCart",
    "GetCart",
    "RemoveFromCart",
    "UpdateCartItemQuantity",
    # Checkout
    "Checkout",
    # Order
    "CancelOrder",
    "GetOrder",
    "ListCustomerOrders",
    "PayOrder",
    "ShipOrder",
    # Product
    "CreateProduct",
    "GetProduct",
    "ListProducts",
    "UpdateProductStock",
]