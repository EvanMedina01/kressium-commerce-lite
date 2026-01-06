"""SQLAlchemy-backed ProductRepository implementation."""
from __future__ import annotations

from decimal import Decimal
from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ...application.ports.repositories import ProductRepository
from ...domain.entities import Product
from ...domain.value_objects import ProductId, Sku, Money
from ...infrastructure.db import async_session
from ...infrastructure.db.models import ProductModel


class SqlAlchemyProductRepository(ProductRepository):
    """Simple repository that maps Product <-> ProductModel.

    It creates a new session per operation using the provided session factory.
    """

    def __init__(self) -> None:
        self._session_factory = async_session

    async def save(self, product: Product) -> None:
        async with self._session_factory() as session:
            db = await session.get(ProductModel, str(product.id))
            if db is None:
                db = ProductModel(
                    id=str(product.id),
                    sku=str(product.sku),
                    name=product.name,
                    price_amount=Decimal(product.price.amount),
                    price_currency=product.price.currency,
                    stock=product.stock,
                    description=product.description,
                    weight=product.weight,
                    category=product.category,
                    image_url=product.image_url,
                )
                session.add(db)
            else:
                db.sku = str(product.sku)
                db.name = product.name
                db.price_amount = Decimal(product.price.amount)
                db.price_currency = product.price.currency
                db.stock = product.stock
                db.description = product.description
                db.weight = product.weight
                db.category = product.category
                db.image_url = product.image_url

            await session.commit()

    async def find_by_id(self, product_id: ProductId) -> Product | None:
        async with self._session_factory() as session:
            db = await session.get(ProductModel, str(product_id))
            if db is None:
                return None
            return self._to_entity(db)

    async def find_by_sku(self, sku: Sku) -> Product | None:
        async with self._session_factory() as session:
            q = select(ProductModel).where(ProductModel.sku == str(sku))
            result = await session.execute(q)
            db = result.scalars().first()
            if db is None:
                return None
            return self._to_entity(db)

    async def find_all(self, limit: int = 100, offset: int = 0, search: str | None = None, category: str | None = None) -> List[Product]:
        async with self._session_factory() as session:
            q = select(ProductModel)
            if search:
                q = q.where(ProductModel.name.ilike(f"%{search}%"))
            if category:
                q = q.where(ProductModel.category == category)
            q = q.offset(offset).limit(limit)
            result = await session.execute(q)
            rows = result.scalars().all()
            return [self._to_entity(r) for r in rows]

    async def exists_by_sku(self, sku: Sku) -> bool:
        async with self._session_factory() as session:
            q = select(ProductModel).where(ProductModel.sku == str(sku))
            result = await session.execute(q)
            return result.scalars().first() is not None

    async def delete(self, product_id: ProductId) -> None:
        async with self._session_factory() as session:
            db = await session.get(ProductModel, str(product_id))
            if db is not None:
                await session.delete(db)
                await session.commit()

    def _to_entity(self, db: ProductModel) -> Product:
        # Import here to avoid circular imports
        from ...domain.value_objects import Money
        from ...domain.value_objects import ProductId as PId
        from ...domain.value_objects import Sku as VSku

        price = Money(amount=Decimal(db.price_amount), currency=db.price_currency)
        return Product(
            id=PId(db.id),
            sku=VSku(db.sku),
            name=db.name,
            price=price,
            stock=db.stock,
            description=db.description,
            weight=db.weight,
            category=db.category,
            image_url=db.image_url,
            created_at=db.created_at,
            updated_at=db.updated_at,
        )
