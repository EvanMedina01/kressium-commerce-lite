"""Order domain events."""

from dataclasses import dataclass
from typing import Any

from .base import DomainEvent


@dataclass
class OrderCreated(DomainEvent):
    """Event raised when an order is created."""

    order_id: str
    customer_id: str
    total_amount: str
    currency: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        data = super().to_dict()
        data.update({
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "total_amount": self.total_amount,
            "currency": self.currency,
        })
        return data


@dataclass
class OrderPaid(DomainEvent):
    """Event raised when an order is paid."""

    order_id: str
    customer_id: str
    payment_method_token: str
    amount: str
    currency: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        data = super().to_dict()
        data.update({
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "payment_method_token": self.payment_method_token,
            "amount": self.amount,
            "currency": self.currency,
        })
        return data


@dataclass
class OrderShipped(DomainEvent):
    """Event raised when an order is shipped."""

    order_id: str
    customer_id: str
    tracking_number: str

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        data = super().to_dict()
        data.update({
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "tracking_number": self.tracking_number,
        })
        return data


@dataclass
class OrderCancelled(DomainEvent):
    """Event raised when an order is cancelled."""

    order_id: str
    customer_id: str
    reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        data = super().to_dict()
        data.update({
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "reason": self.reason,
        })
        return data
