"""In-memory order repository implementation."""

from typing import Dict, List

from ...application.ports.repositories import OrderRepository
from ...domain.entities import Order
from ...domain.value_objects import CustomerId, OrderId


class InMemoryOrderRepository(OrderRepository):
    """In-memory implementation of OrderRepository."""

    def __init__(self) -> None:
        self._orders: Dict[str, Order] = {}
        self._customer_index: Dict[str, List[str]] = {}  # customer_id -> [order_ids]

    async def save(self, order: Order) -> None:
        """Save or update an order."""
        order_id_str = str(order.id)
        customer_id_str = str(order.customer_id)

        # Update customer index
        if customer_id_str not in self._customer_index:
            self._customer_index[customer_id_str] = []

        if order_id_str not in self._customer_index[customer_id_str]:
            self._customer_index[customer_id_str].append(order_id_str)

        # Save order
        self._orders[order_id_str] = order

    async def find_by_id(self, order_id: OrderId) -> Order | None:
        """Find order by ID."""
        return self._orders.get(str(order_id))

    async def find_by_customer(
        self,
        customer_id: CustomerId,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Order]:
        """Find all orders for a customer."""
        customer_id_str = str(customer_id)
        order_ids = self._customer_index.get(customer_id_str, [])

        # Get orders
        orders = [self._orders[oid] for oid in order_ids if oid in self._orders]

        # Sort by created_at desc
        orders.sort(key=lambda o: o.created_at, reverse=True)

        # Apply pagination
        return orders[offset:offset + limit]

    async def find_all(
        self,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Order]:
        """Find all orders."""
        orders = list(self._orders.values())

        # Sort by created_at desc
        orders.sort(key=lambda o: o.created_at, reverse=True)

        # Apply pagination
        return orders[offset:offset + limit]
