"""Fake payment gateway for testing and development."""

import uuid
from decimal import Decimal

from ...application.ports.services import PaymentGateway, PaymentResult
from ...domain.value_objects import Money


class FakePaymentGateway(PaymentGateway):
    """
    Fake payment gateway that simulates payment processing.

    Rules:
    - Amounts ending in .00 are approved
    - Amounts ending in .99 are declined
    - All others are approved
    - Token "declined" forces decline
    """

    async def process_payment(
        self,
        amount: Money,
        payment_method_token: str,
        order_id: str,
    ) -> PaymentResult:
        """Simulate payment processing."""
        # Force decline if token is "declined"
        if payment_method_token.lower() == "declined":
            return PaymentResult(
                success=False,
                transaction_id=str(uuid.uuid4()),
                message="Card declined by issuer",
            )

        # Decline if amount ends in .99
        if amount.amount % 1 == Decimal("0.99"):
            return PaymentResult(
                success=False,
                transaction_id=str(uuid.uuid4()),
                message="Insufficient funds",
            )

        # Approve otherwise
        return PaymentResult(
            success=True,
            transaction_id=f"txn_{uuid.uuid4()}",
            message=f"Payment of {amount} approved",
        )

    async def refund_payment(
        self,
        transaction_id: str,
        amount: Money,
    ) -> PaymentResult:
        """Simulate refund processing."""
        return PaymentResult(
            success=True,
            transaction_id=f"refund_{uuid.uuid4()}",
            message=f"Refund of {amount} processed for transaction {transaction_id}",
        )
