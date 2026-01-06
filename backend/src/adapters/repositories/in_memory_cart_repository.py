"""In-memory cart repository implementation."""

from typing import Dict

from ...application.ports.repositories import CartRepository
from ...domain.entities import Cart
from ...domain.value_objects import CartId, CustomerId


class InMemoryCartRepository(CartRepository):
    """In-memory implementation of CartRepository."""

    def __init__(self) -> None:
        self._carts: Dict[str, Cart] = {}
        self._customer_index: Dict[str, str] = {}  # customer_id -> cart_id

    async def save(self, cart: Cart) -> None:
        """Save or update a cart."""
        cart_id_str = str(cart.id)
        customer_id_str = str(cart.customer_id)

        # Update customer index
        self._customer_index[customer_id_str] = cart_id_str
        # Save cart
        self._carts[cart_id_str] = cart

    async def find_by_id(self, cart_id: CartId) -> Cart | None:
        """Find cart by ID."""
        return self._carts.get(str(cart_id))

    async def find_by_customer(self, customer_id: CustomerId) -> Cart | None:
        """Find active cart for customer."""
        cart_id = self._customer_index.get(str(customer_id))
        if cart_id:
            return self._carts.get(cart_id)
        return None

    async def delete(self, cart_id: CartId) -> None:
        """Delete a cart."""
        cart_id_str = str(cart_id)
        cart = self._carts.get(cart_id_str)

        if cart:
            # Remove from customer index
            customer_id_str = str(cart.customer_id)
            if customer_id_str in self._customer_index:
                del self._customer_index[customer_id_str]

            # Remove cart
            del self._carts[cart_id_str]
