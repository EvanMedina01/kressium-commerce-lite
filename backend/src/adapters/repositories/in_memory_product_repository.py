"""In-memory product repository implementation."""

from typing import Dict

from ...application.ports.repositories import ProductRepository
from ...domain.entities import Product
from ...domain.value_objects import ProductId, Sku


class InMemoryProductRepository(ProductRepository):
    """In-memory implementation of ProductRepository."""

    def __init__(self) -> None:
        self._products: Dict[str, Product] = {}
        self._sku_index: Dict[str, str] = {}  # sku -> product_id

    async def save(self, product: Product) -> None:
        """Save or update a product."""
        product_id_str = str(product.id)
        sku_str = str(product.sku)

        # Update SKU index
        self._sku_index[sku_str] = product_id_str
        # Save product
        self._products[product_id_str] = product

    async def find_by_id(self, product_id: ProductId) -> Product | None:
        """Find product by ID."""
        return self._products.get(str(product_id))

    async def find_by_sku(self, sku: Sku) -> Product | None:
        """Find product by SKU."""
        product_id = self._sku_index.get(str(sku))
        if product_id:
            return self._products.get(product_id)
        return None

    async def find_all(
        self,
        limit: int = 100,
        offset: int = 0,
        search: str | None = None,
        category: str | None = None,
    ) -> list[Product]:
        """Find all products with optional pagination and filters."""
        products = list(self._products.values())

        # Apply filters
        if search:
            search_lower = search.lower()
            products = [
                p for p in products
                if search_lower in p.name.lower() or search_lower in str(p.sku).lower()
            ]

        if category:
            products = [p for p in products if p.category == category]

        # Sort by created_at desc
        products.sort(key=lambda p: p.created_at, reverse=True)

        # Apply pagination
        return products[offset:offset + limit]

    async def exists_by_sku(self, sku: Sku) -> bool:
        """Check if product with SKU exists."""
        return str(sku) in self._sku_index

    async def delete(self, product_id: ProductId) -> None:
        """Delete a product."""
        product_id_str = str(product_id)
        product = self._products.get(product_id_str)

        if product:
            # Remove from SKU index
            sku_str = str(product.sku)
            if sku_str in self._sku_index:
                del self._sku_index[sku_str]

            # Remove product
            del self._products[product_id_str]
