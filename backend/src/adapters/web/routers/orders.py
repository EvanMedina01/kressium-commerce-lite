"""Order API router."""

from typing import List

from fastapi import APIRouter, HTTPException, Path, Query, status

from ....application.dto.responses import CheckoutResultDTO, OrderDTO, PaymentResultDTO
from ....application.use_cases.checkout_use_case import Checkout
from ....application.use_cases.order_use_cases import (
    CancelOrder,
    GetOrder,
    ListCustomerOrders,
    PayOrder,
    ShipOrder,
)
from ....domain.exceptions import (
    DomainException,
    EntityNotFoundError,
    InvalidStateTransition,
)
from ..dependencies import (
    CartRepositoryDep,
    OrderRepositoryDep,
    PaymentGatewayDep,
    ProductRepositoryDep,
    ShippingServiceDep,
    TaxServiceDep,
)
from ..schemas import CancelOrderRequest, CheckoutRequest, PayOrderRequest

router = APIRouter(tags=["orders"])


@router.post(
    "/carts/{cart_id}/checkout",
    response_model=CheckoutResultDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Checkout cart",
)
async def checkout(
    request: CheckoutRequest,
    cart_id: str = Path(..., description="Cart ID"),
    cart_repo: CartRepositoryDep = None,
    order_repo: OrderRepositoryDep = None,
    product_repo: ProductRepositoryDep = None,
    tax_service: TaxServiceDep = None,
    shipping_service: ShippingServiceDep = None,
) -> CheckoutResultDTO:
    """
    Convert cart to order with tax and shipping calculations.

    Order will be created in PENDING_PAYMENT status.
    """
    try:
        use_case = Checkout(
            cart_repo,
            order_repo,
            product_repo,
            tax_service,
            shipping_service,
        )
        return await use_case.execute(
            cart_id=cart_id,
            street=request.street,
            city=request.city,
            state=request.state,
            postal_code=request.postal_code,
            country=request.country,
            additional_info=request.additional_info,
            shipping_method=request.shipping_method,
        )
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/orders/{order_id}/pay",
    response_model=PaymentResultDTO,
    summary="Pay for order",
)
async def pay_order(
    request: PayOrderRequest,
    order_id: str = Path(..., description="Order ID"),
    order_repo: OrderRepositoryDep = None,
    product_repo: ProductRepositoryDep = None,
    payment_gateway: PaymentGatewayDep = None,
) -> PaymentResultDTO:
    """
    Process payment for an order.

    If payment is approved, order status changes to PAID and stock is decremented.
    """
    try:
        use_case = PayOrder(order_repo, product_repo, payment_gateway)
        return await use_case.execute(
            order_id=order_id,
            payment_method_token=request.payment_method_token,
        )
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidStateTransition as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/orders/{order_id}/cancel",
    response_model=OrderDTO,
    summary="Cancel order",
)
async def cancel_order(
    request: CancelOrderRequest,
    order_id: str = Path(..., description="Order ID"),
    order_repo: OrderRepositoryDep = None,
    product_repo: ProductRepositoryDep = None,
) -> OrderDTO:
    """
    Cancel an order.

    If order was paid, stock is released back to inventory.
    """
    try:
        use_case = CancelOrder(order_repo, product_repo)
        return await use_case.execute(order_id, request.reason)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidStateTransition as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/orders/{order_id}/ship",
    response_model=OrderDTO,
    summary="Ship order",
)
async def ship_order(
    order_id: str = Path(..., description="Order ID"),
    order_repo: OrderRepositoryDep = None,
    shipping_service: ShippingServiceDep = None,
) -> OrderDTO:
    """
    Mark order as shipped and generate tracking number.

    Only paid orders can be shipped.
    """
    try:
        use_case = ShipOrder(order_repo, shipping_service)
        return await use_case.execute(order_id)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidStateTransition as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/orders/{order_id}",
    response_model=OrderDTO,
    summary="Get order",
)
async def get_order(
    order_id: str = Path(..., description="Order ID"),
    order_repo: OrderRepositoryDep = None,
) -> OrderDTO:
    """Get detailed information about an order."""
    try:
        use_case = GetOrder(order_repo)
        return await use_case.execute(order_id)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/customers/{customer_id}/orders",
    response_model=List[OrderDTO],
    summary="List customer orders",
)
async def list_customer_orders(
    customer_id: str = Path(..., description="Customer ID"),
    limit: int = Query(default=100, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    order_repo: OrderRepositoryDep = None,
) -> List[OrderDTO]:
    """List all orders for a customer."""
    try:
        use_case = ListCustomerOrders(order_repo)
        return await use_case.execute(customer_id, limit, offset)
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
