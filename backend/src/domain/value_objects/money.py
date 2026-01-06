"""Money value object with currency and amount."""

from dataclasses import dataclass
from decimal import Decimal
from typing import Self

from ..exceptions import InvalidCurrencyError, InvalidPriceError


@dataclass(frozen=True)
class Money:
    """
    Value object representing monetary amount with currency.

    Invariants:
    - Amount must be >= 0
    - Currency must be valid 3-letter ISO code
    - Operations only allowed between same currencies
    """

    amount: Decimal
    currency: str

    def __post_init__(self) -> None:
        """Validate money invariants."""
        if self.amount < 0:
            raise InvalidPriceError(f"Amount cannot be negative: {self.amount}")

        if not self.currency or len(self.currency) != 3 or not self.currency.isupper():
            raise InvalidCurrencyError(
                f"Currency must be 3-letter uppercase ISO code, got: {self.currency}"
            )

    def __add__(self, other: Self) -> Self:
        """Add two money objects (same currency required)."""
        if not isinstance(other, Money):
            raise TypeError(f"Cannot add Money to {type(other)}")

        if self.currency != other.currency:
            raise InvalidCurrencyError(
                f"Cannot add different currencies: {self.currency} and {other.currency}"
            )

        return Money(amount=self.amount + other.amount, currency=self.currency)

    def __sub__(self, other: Self) -> Self:
        """Subtract two money objects (same currency required)."""
        if not isinstance(other, Money):
            raise TypeError(f"Cannot subtract {type(other)} from Money")

        if self.currency != other.currency:
            raise InvalidCurrencyError(
                f"Cannot subtract different currencies: {self.currency} and {other.currency}"
            )

        result_amount = self.amount - other.amount
        if result_amount < 0:
            raise InvalidPriceError("Subtraction would result in negative amount")

        return Money(amount=result_amount, currency=self.currency)

    def __mul__(self, multiplier: int | Decimal) -> Self:
        """Multiply money by a scalar."""
        if not isinstance(multiplier, (int, Decimal)):
            raise TypeError(f"Cannot multiply Money by {type(multiplier)}")

        if multiplier < 0:
            raise InvalidPriceError("Cannot multiply by negative number")

        return Money(amount=self.amount * Decimal(str(multiplier)), currency=self.currency)

    def __eq__(self, other: object) -> bool:
        """Check equality (amount and currency)."""
        if not isinstance(other, Money):
            return False
        return self.amount == other.amount and self.currency == other.currency

    def __lt__(self, other: Self) -> bool:
        """Compare money amounts (same currency required)."""
        if not isinstance(other, Money):
            raise TypeError(f"Cannot compare Money to {type(other)}")

        if self.currency != other.currency:
            raise InvalidCurrencyError(
                f"Cannot compare different currencies: {self.currency} and {other.currency}"
            )

        return self.amount < other.amount

    def __le__(self, other: Self) -> bool:
        """Less than or equal comparison."""
        return self == other or self < other

    def __gt__(self, other: Self) -> bool:
        """Greater than comparison."""
        return not self <= other

    def __ge__(self, other: Self) -> bool:
        """Greater than or equal comparison."""
        return not self < other

    @classmethod
    def zero(cls, currency: str) -> Self:
        """Create a zero money object."""
        return cls(amount=Decimal("0"), currency=currency)

    def is_zero(self) -> bool:
        """Check if amount is zero."""
        return self.amount == 0

    def to_dict(self) -> dict[str, str]:
        """Convert to dictionary representation."""
        return {
            "amount": str(self.amount),
            "currency": self.currency,
        }

    def __str__(self) -> str:
        """String representation."""
        return f"{self.currency} {self.amount:.2f}"
