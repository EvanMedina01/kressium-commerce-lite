"""External service port interfaces."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal

from ...domain.value_objects import Address, Money


@dataclass
class PaymentResult:
    """Result of a payment transaction."""

    success: bool
    transaction_id: str
    message: str


@dataclass
class ShippingQuote:
    """Shipping cost quote."""

    method: str
    cost: Money
    estimated_days: int


@dataclass
class ShippingInfo:
    """Shipping information after dispatch."""

    tracking_number: str
    carrier: str
    estimated_delivery: str


class PaymentGateway(ABC):
    """Port for payment processing."""

    @abstractmethod
    async def process_payment(
        self,
        amount: Money,
        payment_method_token: str,
        order_id: str,
    ) -> PaymentResult:
        """
        Process a payment.

        Args:
            amount: Amount to charge
            payment_method_token: Payment method token
            order_id: Order identifier for reference

        Returns:
            PaymentResult with success status and details
        """
        pass

    @abstractmethod
    async def refund_payment(
        self,
        transaction_id: str,
        amount: Money,
    ) -> PaymentResult:
        """
        Refund a payment.

        Args:
            transaction_id: Original transaction ID
            amount: Amount to refund

        Returns:
            PaymentResult with refund status
        """
        pass


class ShippingService(ABC):
    """Port for shipping operations."""

    @abstractmethod
    async def get_shipping_quote(
        self,
        origin: Address,
        destination: Address,
        weight_kg: float,
        method: str | None = None,
    ) -> ShippingQuote:
        """
        Get shipping cost quote.

        Args:
            origin: Origin address
            destination: Destination address
            weight_kg: Package weight in kilograms
            method: Shipping method (optional)

        Returns:
            ShippingQuote with cost and delivery time
        """
        pass

    @abstractmethod
    async def create_shipment(
        self,
        order_id: str,
        destination: Address,
        weight_kg: float,
        method: str,
    ) -> ShippingInfo:
        """
        Create a shipment and get tracking info.

        Args:
            order_id: Order identifier
            destination: Shipping destination
            weight_kg: Package weight
            method: Shipping method

        Returns:
            ShippingInfo with tracking number
        """
        pass


class TaxService(ABC):
    """Port for tax calculations."""

    @abstractmethod
    async def calculate_tax(
        self,
        subtotal: Money,
        shipping_address: Address,
    ) -> Money:
        """
        Calculate tax amount.

        Args:
            subtotal: Order subtotal
            shipping_address: Shipping address for tax jurisdiction

        Returns:
            Tax amount in same currency as subtotal
        """
        pass

    @abstractmethod
    async def get_tax_rate(self, address: Address) -> Decimal:
        """
        Get tax rate for an address.

        Args:
            address: Address to determine tax rate

        Returns:
            Tax rate as decimal (e.g., 0.16 for 16%)
        """
        pass
