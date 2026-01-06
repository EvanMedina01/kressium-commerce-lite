"""External services (fake implementations)."""

from .fake_payment_gateway import FakePaymentGateway
from .fake_shipping_service import FakeShippingService
from .fake_tax_service import FakeTaxService

__all__ = [
    "FakePaymentGateway",
    "FakeShippingService",
    "FakeTaxService",
]