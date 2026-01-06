"""Mappers to convert domain entities to DTOs."""

from ...domain.entities import Cart, Customer, Order, Product
from .responses import (
    AddressDTO,
    CartDTO,
    CartItemDTO,
    CustomerDTO,
    MoneyDTO,
    OrderDTO,
    OrderLineDTO,
    ProductDTO,
)


def money_to_dto(money) -> MoneyDTO:
    """Convert Money value object to DTO."""
    return MoneyDTO(
        amount=str(money.amount),
        currency=money.currency,
    )


def address_to_dto(address) -> AddressDTO:
    """Convert Address value object to DTO."""
    return AddressDTO(
        street=address.street,
        city=address.city,
        state=address.state,
        postal_code=address.postal_code,
        country=address.country,
        additional_info=address.additional_info,
    )


def product_to_dto(product: Product) -> ProductDTO:
    """Convert Product entity to DTO."""
    return ProductDTO(
        id=str(product.id),
        sku=str(product.sku),
        name=product.name,
        price=money_to_dto(product.price),
        stock=product.stock,
        description=product.description,
        weight=product.weight,
        category=product.category,
        image_url=product.image_url,
        created_at=product.created_at,
        updated_at=product.updated_at,
    )


def cart_to_dto(cart: Cart) -> CartDTO:
    """Convert Cart entity to DTO."""
    items_dto = [
        CartItemDTO(
            product_id=str(item.product_id),
            product_name=item.product_name,
            sku=item.sku,
            unit_price=money_to_dto(item.unit_price),
            quantity=item.quantity.value,
            subtotal=money_to_dto(item.subtotal),
        )
        for item in cart.items
    ]

    subtotal_dto = None
    if not cart.is_empty():
        subtotal_dto = money_to_dto(cart.calculate_subtotal())

    return CartDTO(
        id=str(cart.id),
        customer_id=str(cart.customer_id),
        items=items_dto,
        subtotal=subtotal_dto,
        item_count=cart.item_count(),
        created_at=cart.created_at,
        updated_at=cart.updated_at,
    )


def order_to_dto(order: Order) -> OrderDTO:
    """Convert Order entity to DTO."""
    lines_dto = [
        OrderLineDTO(
            product_id=str(line.product_id),
            product_name=line.product_name,
            sku=line.sku,
            unit_price=money_to_dto(line.unit_price),
            quantity=line.quantity.value,
            subtotal=money_to_dto(line.subtotal),
        )
        for line in order.lines
    ]

    return OrderDTO(
        id=str(order.id),
        customer_id=str(order.customer_id),
        lines=lines_dto,
        shipping_address=address_to_dto(order.shipping_address),
        status=order.status.value,
        subtotal=money_to_dto(order.subtotal),
        tax_amount=money_to_dto(order.tax_amount),
        shipping_cost=money_to_dto(order.shipping_cost),
        total=money_to_dto(order.total),
        payment_method_token=order.payment_method_token,
        shipping_method=order.shipping_method,
        tracking_number=order.tracking_number,
        created_at=order.created_at,
        updated_at=order.updated_at,
        paid_at=order.paid_at,
        shipped_at=order.shipped_at,
        cancelled_at=order.cancelled_at,
    )


def customer_to_dto(customer: Customer) -> CustomerDTO:
    """Convert Customer entity to DTO."""
    default_address_dto = None
    if customer.default_shipping_address:
        default_address_dto = address_to_dto(customer.default_shipping_address)

    return CustomerDTO(
        id=str(customer.id),
        email=str(customer.email),
        first_name=customer.first_name,
        last_name=customer.last_name,
        full_name=customer.full_name,
        phone=customer.phone,
        default_shipping_address=default_address_dto,
        created_at=customer.created_at,
        updated_at=customer.updated_at,
    )
