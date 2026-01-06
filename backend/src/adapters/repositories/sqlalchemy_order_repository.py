"""SQLAlchemy-backed OrderRepository implementation."""
from __future__ import annotations

from decimal import Decimal
from typing import List

from sqlalchemy import select

from ...application.ports.repositories import OrderRepository
from ...domain.entities import Order
from ...domain.value_objects import OrderId, CustomerId, Money
from ...infrastructure.db import async_session
from ...infrastructure.db.models import OrderModel


class SqlAlchemyOrderRepository(OrderRepository):
    def __init__(self) -> None:
        self._session_factory = async_session

    async def save(self, order: Order) -> None:
        async with self._session_factory() as session:
            db = await session.get(OrderModel, str(order.id))
            lines = [
                {
                    "product_id": str(line.product_id),
                    "product_name": line.product_name,
                    "sku": line.sku,
                    "unit_price": line.unit_price.to_dict(),
                    "quantity": line.quantity.value,
                }
                for line in order.lines
            ]

            if db is None:
                db = OrderModel(
                    id=str(order.id),
                    customer_id=str(order.customer_id),
                    lines=lines,
                    status=order.status.value,
                    subtotal_amount=Decimal(order.subtotal.amount),
                    subtotal_currency=order.subtotal.currency,
                    tax_amount=Decimal(order.tax_amount.amount),
                    tax_currency=order.tax_amount.currency,
                    shipping_cost_amount=Decimal(order.shipping_cost.amount),
                    shipping_cost_currency=order.shipping_cost.currency,
                    total_amount=Decimal(order.total.amount),
                    total_currency=order.total.currency,
                    payment_method_token=order.payment_method_token,
                    shipping_method=order.shipping_method,
                    tracking_number=order.tracking_number,
                )
                session.add(db)
            else:
                db.lines = lines
                db.status = order.status.value
                db.subtotal_amount = Decimal(order.subtotal.amount)
                db.subtotal_currency = order.subtotal.currency
                db.tax_amount = Decimal(order.tax_amount.amount)
                db.tax_currency = order.tax_amount.currency
                db.shipping_cost_amount = Decimal(order.shipping_cost.amount)
                db.shipping_cost_currency = order.shipping_cost.currency
                db.total_amount = Decimal(order.total.amount)
                db.total_currency = order.total.currency
                db.payment_method_token = order.payment_method_token
                db.shipping_method = order.shipping_method
                db.tracking_number = order.tracking_number

            await session.commit()

    async def find_by_id(self, order_id: OrderId) -> Order | None:
        async with self._session_factory() as session:
            db = await session.get(OrderModel, str(order_id))
            if db is None:
                return None
            return self._to_entity(db)

    async def find_by_customer(self, customer_id: CustomerId, limit: int = 100, offset: int = 0) -> List[Order]:
        async with self._session_factory() as session:
            q = select(OrderModel).where(OrderModel.customer_id == str(customer_id)).offset(offset).limit(limit)
            result = await session.execute(q)
            rows = result.scalars().all()
            return [self._to_entity(r) for r in rows]

    async def find_all(self, limit: int = 100, offset: int = 0) -> List[Order]:
        async with self._session_factory() as session:
            q = select(OrderModel).offset(offset).limit(limit)
            result = await session.execute(q)
            rows = result.scalars().all()
            return [self._to_entity(r) for r in rows]

    def _to_entity(self, db: OrderModel) -> Order:
        # Map JSON lines back to domain Order and OrderLine
        from ...domain.value_objects import OrderId as OId, CustomerId as CId, Quantity, ProductId as PId
        from ...domain.entities import Order as DOrder, OrderLine
        from ...domain.value_objects import Money as VMoney

        lines = []
        for it in db.lines:
            lines.append(
                OrderLine(
                    product_id=PId(it["product_id"]),
                    product_name=it.get("product_name"),
                    sku=it.get("sku"),
                    unit_price=VMoney(Decimal(it["unit_price"]["amount"]), it["unit_price"]["currency"]),
                    quantity=Quantity(it["quantity"]),
                )
            )

        order = DOrder(
            id=OId(db.id),
            customer_id=CId(db.customer_id),
            lines=lines,
            shipping_address=None,  # orders created via checkout set address elsewhere
            status=None,  # will be set next
        )
        # Set amounts and status manually
        order.set_amounts(
            VMoney(Decimal(db.subtotal_amount), db.subtotal_currency),
            VMoney(Decimal(db.tax_amount), db.tax_currency),
            VMoney(Decimal(db.shipping_cost_amount), db.shipping_cost_currency),
            VMoney(Decimal(db.total_amount), db.total_currency),
        )
        # Set status
        try:
            from ...domain.entities.order import OrderStatus

            order.status = OrderStatus(db.status)
        except Exception:
            order.status = db.status

        return order
