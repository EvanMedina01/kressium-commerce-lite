"""Fake shipping service for testing and development."""

import uuid
from datetime import datetime, timedelta
from decimal import Decimal

from ...application.ports.services import ShippingInfo, ShippingQuote, ShippingService
from ...domain.value_objects import Address, Money


class FakeShippingService(ShippingService):
    """
    Fake shipping service that simulates shipping operations.

    Shipping methods and costs:
    - standard: $5 per kg, 5-7 days
    - express: $10 per kg, 2-3 days
    - overnight: $20 per kg, 1 day
    """

    RATES = {
        "standard": {"cost_per_kg": Decimal("5.00"), "days": 6},
        "express": {"cost_per_kg": Decimal("10.00"), "days": 2},
        "overnight": {"cost_per_kg": Decimal("20.00"), "days": 1},
    }

    async def get_shipping_quote(
        self,
        origin: Address,
        destination: Address,
        weight_kg: float,
        method: str | None = None,
    ) -> ShippingQuote:
        """Get shipping cost quote."""
        # Default to standard if method not provided
        shipping_method = method or "standard"

        if shipping_method not in self.RATES:
            shipping_method = "standard"

        rate_info = self.RATES[shipping_method]
        cost_per_kg = rate_info["cost_per_kg"]
        estimated_days = rate_info["days"]

        # Calculate cost
        total_cost = cost_per_kg * Decimal(str(weight_kg))

        # International shipping adds 50%
        if not destination.is_same_country(origin):
            total_cost *= Decimal("1.5")
            estimated_days += 3

        return ShippingQuote(
            method=shipping_method,
            cost=Money(amount=total_cost, currency="USD"),
            estimated_days=estimated_days,
        )

    async def create_shipment(
        self,
        order_id: str,
        destination: Address,
        weight_kg: float,
        method: str,
    ) -> ShippingInfo:
        """Create shipment and get tracking info."""
        # Generate fake tracking number
        tracking_number = f"TRK{uuid.uuid4().hex[:12].upper()}"

        # Calculate estimated delivery
        rate_info = self.RATES.get(method, self.RATES["standard"])
        estimated_days = rate_info["days"]
        estimated_delivery_date = datetime.utcnow() + timedelta(days=estimated_days)

        # Determine carrier based on method
        carrier_map = {
            "standard": "FedEx Ground",
            "express": "FedEx Express",
            "overnight": "FedEx Overnight",
        }
        carrier = carrier_map.get(method, "FedEx Ground")

        return ShippingInfo(
            tracking_number=tracking_number,
            carrier=carrier,
            estimated_delivery=estimated_delivery_date.strftime("%Y-%m-%d"),
        )
