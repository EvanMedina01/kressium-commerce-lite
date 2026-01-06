"""Checkout use case."""

import logging

from ...domain.entities import Order, OrderLine
from ...domain.events import OrderCreated
from ...domain.exceptions import EntityNotFoundError, ValidationError
from ...domain.value_objects import Address, CartId, OrderId
from ..dto.mappers import order_to_dto
from ..dto.responses import CheckoutResultDTO
from ..ports.repositories import CartRepository, OrderRepository, ProductRepository
from ..ports.services import ShippingService, TaxService

logger = logging.getLogger(__name__)


class Checkout:
    """
    Use case for checkout process.

    Converts cart to order with tax and shipping calculations.
    Strategy: Validate stock at checkout, decrement on payment (not here).
    """

    def __init__(
        self,
        cart_repo: CartRepository,
        order_repo: OrderRepository,
        product_repo: ProductRepository,
        tax_service: TaxService,
        shipping_service: ShippingService,
    ) -> None:
        self.cart_repo = cart_repo
        self.order_repo = order_repo
        self.product_repo = product_repo
        self.tax_service = tax_service
        self.shipping_service = shipping_service

    async def execute(
        self,
        cart_id: str,
        street: str,
        city: str,
        state: str,
        postal_code: str,
        country: str,
        additional_info: str | None = None,
        shipping_method: str = "standard",
    ) -> CheckoutResultDTO:
        """
        Perform checkout.

        Steps:
        1. Validate cart exists and not empty
        2. Re-validate stock for all items
        3. Calculate subtotal
        4. Calculate tax
        5. Calculate shipping
        6. Create order in PENDING_PAYMENT status
        7. Clear cart (or mark as checked out)

        Raises:
            EntityNotFoundError: If cart not found
            ValidationError: If cart is empty
            InsufficientStockError: If any item out of stock
        """
        # 1. Get cart
        cart = await self.cart_repo.find_by_id(CartId(cart_id))
        if not cart:
            raise EntityNotFoundError(f"Cart {cart_id} not found")

        if cart.is_empty():
            raise ValidationError("Cannot checkout empty cart")

        # 2. Re-validate stock for all items
        for item in cart.items:
            product = await self.product_repo.find_by_id(item.product_id)
            if not product:
                raise EntityNotFoundError(f"Product {item.product_id} not found")

            if not product.has_sufficient_stock(item.quantity):
                raise ValidationError(
                    f"Insufficient stock for {product.name}. "
                    f"Requested: {item.quantity.value}, Available: {product.stock}"
                )

        # 3. Calculate subtotal
        subtotal = cart.calculate_subtotal()

        # 4. Create shipping address
        shipping_address = Address(
            street=street,
            city=city,
            state=state,
            postal_code=postal_code,
            country=country,
            additional_info=additional_info,
        )

        # 5. Calculate tax
        tax_amount = await self.tax_service.calculate_tax(subtotal, shipping_address)

        # 6. Calculate shipping cost
        # Calculate total weight
        total_weight = 0.0
        for item in cart.items:
            product = await self.product_repo.find_by_id(item.product_id)
            if product and product.weight:
                total_weight += product.weight * item.quantity.value

        # Default weight if no products have weight
        if total_weight == 0:
            total_weight = 1.0

        # Mock origin address (would come from config in real app)
        origin = Address(
            street="123 Warehouse St",
            city="Mexico City",
            state="CDMX",
            postal_code="01000",
            country="MX",
        )

        shipping_quote = await self.shipping_service.get_shipping_quote(
            origin=origin,
            destination=shipping_address,
            weight_kg=total_weight,
            method=shipping_method,
        )

        # 7. Calculate total
        total = subtotal + tax_amount + shipping_quote.cost

        # 8. Create order lines from cart items
        order_lines = [
            OrderLine(
                product_id=item.product_id,
                product_name=item.product_name,
                sku=item.sku,
                unit_price=item.unit_price,
                quantity=item.quantity,
            )
            for item in cart.items
        ]

        # 9. Create order
        order = Order(
            id=OrderId.generate(),
            customer_id=cart.customer_id,
            lines=order_lines,
            shipping_address=shipping_address,
            shipping_method=shipping_quote.method,
        )

        # Set amounts
        order.set_amounts(
            subtotal=subtotal,
            tax_amount=tax_amount,
            shipping_cost=shipping_quote.cost,
            total=total,
        )

        # Save order
        await self.order_repo.save(order)

        # Log domain event
        event = OrderCreated(
            order_id=str(order.id),
            customer_id=str(order.customer_id),
            total_amount=str(total.amount),
            currency=total.currency,
        )
        logger.info(f"Domain event: {event.to_dict()}")

        # 10. Clear cart
        cart.clear()
        await self.cart_repo.save(cart)

        return CheckoutResultDTO(
            order=order_to_dto(order),
            message=f"Order created successfully. Total: {total}",
        )
