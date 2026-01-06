"""Order use cases."""

import logging

from ...domain.events import OrderCancelled, OrderPaid, OrderShipped
from ...domain.exceptions import EntityNotFoundError
from ...domain.value_objects import CustomerId, OrderId
from ..dto.mappers import order_to_dto
from ..dto.responses import OrderDTO, PaymentResultDTO
from ..ports.repositories import OrderRepository, ProductRepository
from ..ports.services import PaymentGateway, ShippingService

logger = logging.getLogger(__name__)


class PayOrder:
    """
    Use case for paying an order.

    Strategy: Decrement stock on successful payment.
    """

    def __init__(
        self,
        order_repo: OrderRepository,
        product_repo: ProductRepository,
        payment_gateway: PaymentGateway,
    ) -> None:
        self.order_repo = order_repo
        self.product_repo = product_repo
        self.payment_gateway = payment_gateway

    async def execute(
        self,
        order_id: str,
        payment_method_token: str,
    ) -> PaymentResultDTO:
        """
        Pay for an order.

        Steps:
        1. Get order
        2. Process payment
        3. If approved: mark as paid and decrement stock
        4. If declined: return error

        Raises:
            EntityNotFoundError: If order not found
            InvalidStateTransition: If order not in PENDING_PAYMENT
        """
        # Get order
        order = await self.order_repo.find_by_id(OrderId(order_id))
        if not order:
            raise EntityNotFoundError(f"Order {order_id} not found")

        # Process payment
        payment_result = await self.payment_gateway.process_payment(
            amount=order.total,
            payment_method_token=payment_method_token,
            order_id=order_id,
        )

        if not payment_result.success:
            return PaymentResultDTO(
                success=False,
                order=order_to_dto(order),
                transaction_id=payment_result.transaction_id,
                message=f"Payment declined: {payment_result.message}",
            )

        # Payment approved - mark as paid
        order.mark_as_paid(payment_method_token)

        # Decrement stock for all items
        for line in order.lines:
            product = await self.product_repo.find_by_id(line.product_id)
            if product:
                product.reserve_stock(line.quantity)
                await self.product_repo.save(product)

        # Save order
        await self.order_repo.save(order)

        # Log domain event
        event = OrderPaid(
            order_id=str(order.id),
            customer_id=str(order.customer_id),
            payment_method_token=payment_method_token,
            amount=str(order.total.amount),
            currency=order.total.currency,
        )
        logger.info(f"Domain event: {event.to_dict()}")

        return PaymentResultDTO(
            success=True,
            order=order_to_dto(order),
            transaction_id=payment_result.transaction_id,
            message="Payment successful",
        )


class CancelOrder:
    """Use case for cancelling an order."""

    def __init__(
        self,
        order_repo: OrderRepository,
        product_repo: ProductRepository,
    ) -> None:
        self.order_repo = order_repo
        self.product_repo = product_repo

    async def execute(self, order_id: str, reason: str | None = None) -> OrderDTO:
        """
        Cancel an order.

        If order was paid, releases stock back to inventory.

        Raises:
            EntityNotFoundError: If order not found
            InvalidStateTransition: If order cannot be cancelled
        """
        order = await self.order_repo.find_by_id(OrderId(order_id))
        if not order:
            raise EntityNotFoundError(f"Order {order_id} not found")

        # If order was paid, release stock
        if order.is_paid():
            for line in order.lines:
                product = await self.product_repo.find_by_id(line.product_id)
                if product:
                    product.release_stock(line.quantity)
                    await self.product_repo.save(product)

        # Cancel order
        order.cancel()
        await self.order_repo.save(order)

        # Log domain event
        event = OrderCancelled(
            order_id=str(order.id),
            customer_id=str(order.customer_id),
            reason=reason,
        )
        logger.info(f"Domain event: {event.to_dict()}")

        return order_to_dto(order)


class ShipOrder:
    """Use case for shipping an order."""

    def __init__(
        self,
        order_repo: OrderRepository,
        shipping_service: ShippingService,
    ) -> None:
        self.order_repo = order_repo
        self.shipping_service = shipping_service

    async def execute(self, order_id: str) -> OrderDTO:
        """
        Ship an order.

        Raises:
            EntityNotFoundError: If order not found
            InvalidStateTransition: If order not paid
        """
        order = await self.order_repo.find_by_id(OrderId(order_id))
        if not order:
            raise EntityNotFoundError(f"Order {order_id} not found")

        # Calculate weight
        total_weight = sum(
            (line.quantity.value * 1.0)  # Default 1kg per item if no weight
            for line in order.lines
        )

        # Create shipment
        shipping_info = await self.shipping_service.create_shipment(
            order_id=order_id,
            destination=order.shipping_address,
            weight_kg=total_weight,
            method=order.shipping_method or "standard",
        )

        # Mark as shipped
        order.mark_as_shipped(shipping_info.tracking_number)
        await self.order_repo.save(order)

        # Log domain event
        event = OrderShipped(
            order_id=str(order.id),
            customer_id=str(order.customer_id),
            tracking_number=shipping_info.tracking_number,
        )
        logger.info(f"Domain event: {event.to_dict()}")

        return order_to_dto(order)


class GetOrder:
    """Use case for retrieving an order."""

    def __init__(self, order_repo: OrderRepository) -> None:
        self.order_repo = order_repo

    async def execute(self, order_id: str) -> OrderDTO:
        """
        Get order by ID.

        Raises:
            EntityNotFoundError: If order not found
        """
        order = await self.order_repo.find_by_id(OrderId(order_id))
        if not order:
            raise EntityNotFoundError(f"Order {order_id} not found")

        return order_to_dto(order)


class ListCustomerOrders:
    """Use case for listing customer orders."""

    def __init__(self, order_repo: OrderRepository) -> None:
        self.order_repo = order_repo

    async def execute(
        self,
        customer_id: str,
        limit: int = 100,
        offset: int = 0,
    ) -> list[OrderDTO]:
        """List all orders for a customer."""
        orders = await self.order_repo.find_by_customer(
            customer_id=CustomerId(customer_id),
            limit=limit,
            offset=offset,
        )

        return [order_to_dto(order) for order in orders]
