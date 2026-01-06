"""FastAPI dependency injection."""

from typing import Annotated

from fastapi import Depends

from ...adapters.repositories import (
    SqlAlchemyCartRepository,
    SqlAlchemyCustomerRepository,
    SqlAlchemyOrderRepository,
    SqlAlchemyProductRepository,
)
from ...application.ports.repositories import (
    CartRepository,
    CustomerRepository,
    OrderRepository,
    ProductRepository,
)
from ...application.ports.services import PaymentGateway, ShippingService, TaxService
from ...infrastructure.external import (
    FakePaymentGateway,
    FakeShippingService,
    FakeTaxService,
)

# Repository instances (SQL-backed singletons)
_product_repo = SqlAlchemyProductRepository()
_cart_repo = SqlAlchemyCartRepository()
_order_repo = SqlAlchemyOrderRepository()
_customer_repo = SqlAlchemyCustomerRepository()

# Service instances
_payment_gateway = FakePaymentGateway()
_shipping_service = FakeShippingService()
_tax_service = FakeTaxService()


def get_product_repository() -> ProductRepository:
    """Get product repository instance."""
    return _product_repo


def get_cart_repository() -> CartRepository:
    """Get cart repository instance."""
    return _cart_repo


def get_order_repository() -> OrderRepository:
    """Get order repository instance."""
    return _order_repo


def get_customer_repository() -> CustomerRepository:
    """Get customer repository instance."""
    return _customer_repo


def get_payment_gateway() -> PaymentGateway:
    """Get payment gateway instance."""
    return _payment_gateway


def get_shipping_service() -> ShippingService:
    """Get shipping service instance."""
    return _shipping_service


def get_tax_service() -> TaxService:
    """Get tax service instance."""
    return _tax_service


# Type aliases for dependency injection
ProductRepositoryDep = Annotated[ProductRepository, Depends(get_product_repository)]
CartRepositoryDep = Annotated[CartRepository, Depends(get_cart_repository)]
OrderRepositoryDep = Annotated[OrderRepository, Depends(get_order_repository)]
CustomerRepositoryDep = Annotated[CustomerRepository, Depends(get_customer_repository)]
PaymentGatewayDep = Annotated[PaymentGateway, Depends(get_payment_gateway)]
ShippingServiceDep = Annotated[ShippingService, Depends(get_shipping_service)]
TaxServiceDep = Annotated[TaxService, Depends(get_tax_service)]
