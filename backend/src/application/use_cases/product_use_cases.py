"""Product use cases."""

from decimal import Decimal

from ...domain.entities import Product
from ...domain.exceptions import DuplicateEntityError, EntityNotFoundError
from ...domain.value_objects import Money, ProductId, Sku
from ..dto.mappers import product_to_dto
from ..dto.responses import ProductDTO
from ..ports.repositories import ProductRepository


class CreateProduct:
    """Use case for creating a new product."""

    def __init__(self, product_repo: ProductRepository) -> None:
        self.product_repo = product_repo

    async def execute(
        self,
        sku: str,
        name: str,
        price: Decimal,
        currency: str,
        stock: int,
        description: str | None = None,
        weight: float | None = None,
        category: str | None = None,
        image_url: str | None = None,
    ) -> ProductDTO:
        """
        Create a new product.

        Raises:
            DuplicateEntityError: If SKU already exists
            ValidationError: If any validation fails
        """
        sku_vo = Sku(sku)

        # Check if SKU already exists
        if await self.product_repo.exists_by_sku(sku_vo):
            raise DuplicateEntityError(f"Product with SKU {sku} already exists")

        # Create product
        product = Product(
            id=ProductId.generate(),
            sku=sku_vo,
            name=name,
            price=Money(amount=price, currency=currency),
            stock=stock,
            description=description,
            weight=weight,
            category=category,
            image_url=image_url,
        )

        # Save
        await self.product_repo.save(product)

        return product_to_dto(product)


class GetProduct:
    """Use case for retrieving a product."""

    def __init__(self, product_repo: ProductRepository) -> None:
        self.product_repo = product_repo

    async def execute(self, product_id: str) -> ProductDTO:
        """
        Get product by ID.

        Raises:
            EntityNotFoundError: If product not found
        """
        product = await self.product_repo.find_by_id(ProductId(product_id))

        if not product:
            raise EntityNotFoundError(f"Product {product_id} not found")

        return product_to_dto(product)


class ListProducts:
    """Use case for listing products."""

    def __init__(self, product_repo: ProductRepository) -> None:
        self.product_repo = product_repo

    async def execute(
        self,
        limit: int = 100,
        offset: int = 0,
        search: str | None = None,
        category: str | None = None,
    ) -> list[ProductDTO]:
        """List products with optional filters."""
        products = await self.product_repo.find_all(
            limit=limit,
            offset=offset,
            search=search,
            category=category,
        )

        return [product_to_dto(p) for p in products]


class UpdateProductStock:
    """Use case for updating product stock."""

    def __init__(self, product_repo: ProductRepository) -> None:
        self.product_repo = product_repo

    async def execute(self, product_id: str, new_stock: int) -> ProductDTO:
        """
        Update product stock level.

        Raises:
            EntityNotFoundError: If product not found
            ValidationError: If stock is negative
        """
        product = await self.product_repo.find_by_id(ProductId(product_id))

        if not product:
            raise EntityNotFoundError(f"Product {product_id} not found")

        product.update_stock(new_stock)
        await self.product_repo.save(product)

        return product_to_dto(product)
