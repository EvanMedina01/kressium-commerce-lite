"""In-memory customer repository implementation."""

from typing import Dict

from ...application.ports.repositories import CustomerRepository
from ...domain.entities import Customer
from ...domain.value_objects import CustomerId


class InMemoryCustomerRepository(CustomerRepository):
    """In-memory implementation of CustomerRepository."""

    def __init__(self) -> None:
        self._customers: Dict[str, Customer] = {}
        self._email_index: Dict[str, str] = {}  # email -> customer_id

    async def save(self, customer: Customer) -> None:
        """Save or update a customer."""
        customer_id_str = str(customer.id)
        email_str = str(customer.email)

        # Update email index
        self._email_index[email_str] = customer_id_str
        # Save customer
        self._customers[customer_id_str] = customer

    async def find_by_id(self, customer_id: CustomerId) -> Customer | None:
        """Find customer by ID."""
        return self._customers.get(str(customer_id))

    async def find_by_email(self, email: str) -> Customer | None:
        """Find customer by email."""
        customer_id = self._email_index.get(email.lower())
        if customer_id:
            return self._customers.get(customer_id)
        return None

    async def exists_by_email(self, email: str) -> bool:
        """Check if customer with email exists."""
        return email.lower() in self._email_index

    async def delete(self, customer_id: CustomerId) -> None:
        """Delete a customer."""
        customer_id_str = str(customer_id)
        customer = self._customers.get(customer_id_str)

        if customer:
            # Remove from email index
            email_str = str(customer.email)
            if email_str in self._email_index:
                del self._email_index[email_str]

            # Remove customer
            del self._customers[customer_id_str]
