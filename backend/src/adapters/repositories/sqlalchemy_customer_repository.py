"""SQLAlchemy-backed CustomerRepository implementation."""
from __future__ import annotations

from sqlalchemy import select

from ...application.ports.repositories import CustomerRepository
from ...domain.entities import Customer
from ...domain.value_objects import CustomerId, Email
from ...infrastructure.db import async_session
from ...infrastructure.db.models import CustomerModel


class SqlAlchemyCustomerRepository(CustomerRepository):
    def __init__(self) -> None:
        self._session_factory = async_session

    async def save(self, customer: Customer) -> None:
        async with self._session_factory() as session:
            db = await session.get(CustomerModel, str(customer.id))
            if db is None:
                db = CustomerModel(
                    id=str(customer.id),
                    email=str(customer.email),
                    first_name=customer.first_name,
                    last_name=customer.last_name,
                    phone=customer.phone,
                    default_shipping_address=(customer.default_shipping_address.__dict__ if customer.default_shipping_address else None),
                )
                session.add(db)
            else:
                db.email = str(customer.email)
                db.first_name = customer.first_name
                db.last_name = customer.last_name
                db.phone = customer.phone
                db.default_shipping_address = (customer.default_shipping_address.__dict__ if customer.default_shipping_address else None)

            await session.commit()

    async def find_by_id(self, customer_id: CustomerId) -> Customer | None:
        async with self._session_factory() as session:
            db = await session.get(CustomerModel, str(customer_id))
            if db is None:
                return None
            return self._to_entity(db)

    async def find_by_email(self, email: str) -> Customer | None:
        async with self._session_factory() as session:
            q = select(CustomerModel).where(CustomerModel.email == email.lower())
            result = await session.execute(q)
            db = result.scalars().first()
            if db is None:
                return None
            return self._to_entity(db)

    async def exists_by_email(self, email: str) -> bool:
        async with self._session_factory() as session:
            q = select(CustomerModel).where(CustomerModel.email == email.lower())
            result = await session.execute(q)
            return result.scalars().first() is not None

    async def delete(self, customer_id: CustomerId) -> None:
        async with self._session_factory() as session:
            db = await session.get(CustomerModel, str(customer_id))
            if db is not None:
                await session.delete(db)
                await session.commit()

    def _to_entity(self, db: CustomerModel) -> Customer:
        from ...domain.value_objects import CustomerId as CId, Email as VEmail, Address

        addr = None
        if db.default_shipping_address:
            addr = Address(**db.default_shipping_address)

        return Customer(
            id=CId(db.id),
            email=VEmail(db.email),
            first_name=db.first_name,
            last_name=db.last_name,
            phone=db.phone,
            default_shipping_address=addr,
            created_at=db.created_at,
            updated_at=db.updated_at,
        )
