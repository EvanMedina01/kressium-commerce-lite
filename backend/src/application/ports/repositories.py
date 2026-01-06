"""Repository port interfaces."""

from abc import ABC, abstractmethod
from typing import Protocol

from ...domain.entities import Cart, Customer, Order, Product
from ...domain.value_objects import CartId, CustomerId, OrderId, ProductId, Sku


class ProductRepository(ABC):
    """Port for product persistence."""

    @abstractmethod
    async def save(self, product: Product) -> None:
        """Save or update a product."""
        pass

    @abstractmethod
    async def find_by_id(self, product_id: ProductId) -> Product | None:
        """Find product by ID."""
        pass

    @abstractmethod
    async def find_by_sku(self, sku: Sku) -> Product | None:
        """Find product by SKU."""
        pass

    @abstractmethod
    async def find_all(
        self,
        limit: int = 100,
        offset: int = 0,
        search: str | None = None,
        category: str | None = None,
    ) -> list[Product]:
        """Find all products with optional pagination and filters."""
        pass

    @abstractmethod
    async def exists_by_sku(self, sku: Sku) -> bool:
        """Check if product with SKU exists."""
        pass

    @abstractmethod
    async def delete(self, product_id: ProductId) -> None:
        """Delete a product."""
        pass


class CartRepository(ABC):
    """Port for cart persistence."""

    @abstractmethod
    async def save(self, cart: Cart) -> None:
        """Save or update a cart."""
        pass

    @abstractmethod
    async def find_by_id(self, cart_id: CartId) -> Cart | None:
        """Find cart by ID."""
        pass

    @abstractmethod
    async def find_by_customer(self, customer_id: CustomerId) -> Cart | None:
        """Find active cart for customer."""
        pass

    @abstractmethod
    async def delete(self, cart_id: CartId) -> None:
        """Delete a cart."""
        pass


class OrderRepository(ABC):
    """Port for order persistence."""

    @abstractmethod
    async def save(self, order: Order) -> None:
        """Save or update an order."""
        pass

    @abstractmethod
    async def find_by_id(self, order_id: OrderId) -> Order | None:
        """Find order by ID."""
        pass

    @abstractmethod
    async def find_by_customer(
        self,
        customer_id: CustomerId,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Order]:
        """Find all orders for a customer."""
        pass

    @abstractmethod
    async def find_all(
        self,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Order]:
        """Find all orders."""
        pass


class CustomerRepository(ABC):
    """Port for customer persistence."""

    @abstractmethod
    async def save(self, customer: Customer) -> None:
        """Save or update a customer."""
        pass

    @abstractmethod
    async def find_by_id(self, customer_id: CustomerId) -> Customer | None:
        """Find customer by ID."""
        pass

    @abstractmethod
    async def find_by_email(self, email: str) -> Customer | None:
        """Find customer by email."""
        pass

    @abstractmethod
    async def exists_by_email(self, email: str) -> bool:
        """Check if customer with email exists."""
        pass

    @abstractmethod
    async def delete(self, customer_id: CustomerId) -> None:
        """Delete a customer."""
        pass
