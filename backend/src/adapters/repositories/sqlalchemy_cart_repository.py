"""SQLAlchemy-backed CartRepository implementation."""
from __future__ import annotations

from ...application.ports.repositories import CartRepository
from ...domain.entities import Cart
from ...domain.value_objects import CartId, CustomerId
from decimal import Decimal
from ...infrastructure.db import async_session
from ...infrastructure.db.models import CartModel


class SqlAlchemyCartRepository(CartRepository):
    def __init__(self) -> None:
        self._session_factory = async_session

    async def save(self, cart: Cart) -> None:
        async with self._session_factory() as session:
            db = await session.get(CartModel, str(cart.id))
            items = [
                {
                    "product_id": str(line.product_id),
                    "product_name": line.product_name,
                    "sku": line.sku,
                    "unit_price": line.unit_price.to_dict(),
                    "quantity": line.quantity.value,
                }
                for line in cart.lines
            ] if getattr(cart, "lines", None) else None

            if db is None:
                db = CartModel(id=str(cart.id), customer_id=str(cart.customer_id), items=items)
                session.add(db)
            else:
                db.customer_id = str(cart.customer_id)
                db.items = items

            await session.commit()

    async def find_by_id(self, cart_id: CartId) -> Cart | None:
        async with self._session_factory() as session:
            db = await session.get(CartModel, str(cart_id))
            if db is None:
                return None
            return self._to_entity(db)

    async def find_by_customer(self, customer_id: CustomerId) -> Cart | None:
        async with self._session_factory() as session:
            q = await session.execute(
                "SELECT * FROM carts WHERE customer_id = :cid LIMIT 1",
                {"cid": str(customer_id)},
            )
            row = q.first()
            if not row:
                return None
            db = await session.get(CartModel, row[0])
            return self._to_entity(db)

    async def delete(self, cart_id: CartId) -> None:
        async with self._session_factory() as session:
            db = await session.get(CartModel, str(cart_id))
            if db is not None:
                await session.delete(db)
                await session.commit()

    def _to_entity(self, db: CartModel) -> Cart:
        # Map JSON items back to domain Cart. Import here to avoid cycles.
        from ...domain.entities import Cart as DC
        from ...domain.value_objects import CartId as CId, CustomerId as CstId
        from ...domain.value_objects import Quantity, Money

        # Rebuild lines if present. The project's Cart entity structure is used.
        lines = []
        if db.items:
            for it in db.items:
                # Minimal mapping; CartItem entity is used here
                from ...domain.entities import CartItem
                lines.append(
                    CartItem(
                        product_id=CId(it["product_id"]),
                        product_name=it.get("product_name"),
                        sku=it.get("sku"),
                        unit_price=Money(Decimal(it["unit_price"]["amount"]), it["unit_price"]["currency"]),
                        quantity=Quantity(it["quantity"]),
                    )
                )

        return DC(id=CId(db.id), customer_id=CstId(db.customer_id), lines=lines, created_at=db.created_at, updated_at=db.updated_at)
