"""Fake tax service for testing and development."""

from decimal import Decimal

from ...application.ports.services import TaxService
from ...domain.value_objects import Address, Money


class FakeTaxService(TaxService):
    """
    Fake tax service that simulates tax calculations.

    Tax rates by country:
    - MX (Mexico): 16% IVA
    - US (United States): 8% (average state + local)
    - CA (Canada): 13% (average HST/GST+PST)
    - Default: 10%
    """

    TAX_RATES = {
        "MX": Decimal("0.16"),  # Mexico IVA
        "US": Decimal("0.08"),  # Average US sales tax
        "CA": Decimal("0.13"),  # Average Canada HST
    }

    DEFAULT_TAX_RATE = Decimal("0.10")

    async def calculate_tax(
        self,
        subtotal: Money,
        shipping_address: Address,
    ) -> Money:
        """Calculate tax amount based on shipping address."""
        tax_rate = await self.get_tax_rate(shipping_address)
        tax_amount = subtotal.amount * tax_rate

        return Money(amount=tax_amount, currency=subtotal.currency)

    async def get_tax_rate(self, address: Address) -> Decimal:
        """Get tax rate for an address."""
        country_code = address.country.upper()
        return self.TAX_RATES.get(country_code, self.DEFAULT_TAX_RATE)
