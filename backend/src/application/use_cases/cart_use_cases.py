"""Cart use cases."""

from ...domain.entities import Cart
from ...domain.exceptions import EntityNotFoundError
from ...domain.value_objects import CartId, CustomerId, ProductId, Quantity
from ..dto.mappers import cart_to_dto
from ..dto.responses import CartDTO
from ..ports.repositories import CartRepository, ProductRepository


class CreateCart:
    """Use case for creating a new cart."""

    def __init__(self, cart_repo: CartRepository) -> None:
        self.cart_repo = cart_repo

    async def execute(self, customer_id: str) -> CartDTO:
        """Create a new cart for a customer."""
        # Check if customer already has an active cart
        existing_cart = await self.cart_repo.find_by_customer(CustomerId(customer_id))
        if existing_cart:
            return cart_to_dto(existing_cart)

        # Create new cart
        cart = Cart(
            id=CartId.generate(),
            customer_id=CustomerId(customer_id),
        )

        await self.cart_repo.save(cart)
        return cart_to_dto(cart)


class AddToCart:
    """Use case for adding items to cart."""

    def __init__(
        self,
        cart_repo: CartRepository,
        product_repo: ProductRepository,
    ) -> None:
        self.cart_repo = cart_repo
        self.product_repo = product_repo

    async def execute(
        self,
        cart_id: str,
        product_id: str,
        quantity: int,
    ) -> CartDTO:
        """
        Add product to cart.

        Raises:
            EntityNotFoundError: If cart or product not found
            InsufficientStockError: If not enough stock
            ValidationError: If quantity invalid or currency mismatch
        """
        # Get cart
        cart = await self.cart_repo.find_by_id(CartId(cart_id))
        if not cart:
            raise EntityNotFoundError(f"Cart {cart_id} not found")

        # Get product
        product = await self.product_repo.find_by_id(ProductId(product_id))
        if not product:
            raise EntityNotFoundError(f"Product {product_id} not found")

        # Add to cart (domain validates stock and business rules)
        cart.add_item(
            product_id=product.id,
            product_name=product.name,
            sku=str(product.sku),
            unit_price=product.price,
            quantity=Quantity(quantity),
            available_stock=product.stock,
        )

        # Save cart
        await self.cart_repo.save(cart)

        return cart_to_dto(cart)


class RemoveFromCart:
    """Use case for removing items from cart."""

    def __init__(self, cart_repo: CartRepository) -> None:
        self.cart_repo = cart_repo

    async def execute(self, cart_id: str, product_id: str) -> CartDTO:
        """
        Remove product from cart.

        Raises:
            EntityNotFoundError: If cart not found
        """
        cart = await self.cart_repo.find_by_id(CartId(cart_id))
        if not cart:
            raise EntityNotFoundError(f"Cart {cart_id} not found")

        cart.remove_item(ProductId(product_id))
        await self.cart_repo.save(cart)

        return cart_to_dto(cart)


class UpdateCartItemQuantity:
    """Use case for updating cart item quantity."""

    def __init__(
        self,
        cart_repo: CartRepository,
        product_repo: ProductRepository,
    ) -> None:
        self.cart_repo = cart_repo
        self.product_repo = product_repo

    async def execute(
        self,
        cart_id: str,
        product_id: str,
        new_quantity: int,
    ) -> CartDTO:
        """
        Update quantity of item in cart.

        Raises:
            EntityNotFoundError: If cart or product not found
            InsufficientStockError: If new quantity exceeds stock
            ValidationError: If item not in cart
        """
        cart = await self.cart_repo.find_by_id(CartId(cart_id))
        if not cart:
            raise EntityNotFoundError(f"Cart {cart_id} not found")

        product = await self.product_repo.find_by_id(ProductId(product_id))
        if not product:
            raise EntityNotFoundError(f"Product {product_id} not found")

        cart.update_item_quantity(
            product_id=ProductId(product_id),
            new_quantity=Quantity(new_quantity),
            available_stock=product.stock,
        )

        await self.cart_repo.save(cart)

        return cart_to_dto(cart)


class GetCart:
    """Use case for retrieving a cart."""

    def __init__(self, cart_repo: CartRepository) -> None:
        self.cart_repo = cart_repo

    async def execute(self, cart_id: str) -> CartDTO:
        """
        Get cart by ID.

        Raises:
            EntityNotFoundError: If cart not found
        """
        cart = await self.cart_repo.find_by_id(CartId(cart_id))
        if not cart:
            raise EntityNotFoundError(f"Cart {cart_id} not found")

        return cart_to_dto(cart)


class ClearCart:
    """Use case for clearing all items from cart."""

    def __init__(self, cart_repo: CartRepository) -> None:
        self.cart_repo = cart_repo

    async def execute(self, cart_id: str) -> CartDTO:
        """
        Clear all items from cart.

        Raises:
            EntityNotFoundError: If cart not found
        """
        cart = await self.cart_repo.find_by_id(CartId(cart_id))
        if not cart:
            raise EntityNotFoundError(f"Cart {cart_id} not found")

        cart.clear()
        await self.cart_repo.save(cart)

        return cart_to_dto(cart)
