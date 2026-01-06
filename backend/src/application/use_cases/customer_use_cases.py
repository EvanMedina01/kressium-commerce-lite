"""Customer use cases."""

from ...domain.entities import Customer
from ...domain.exceptions import DuplicateEntityError
from ...domain.value_objects import CustomerId, Email
from ..dto.mappers import customer_to_dto
from ..dto.responses import CustomerDTO
from ..ports.repositories import CustomerRepository


class CreateCustomer:
    """Use case for creating a new customer."""

    def __init__(self, customer_repo: CustomerRepository) -> None:
        self.customer_repo = customer_repo

    async def execute(
        self,
        email: str,
        first_name: str,
        last_name: str,
        phone: str | None = None,
    ) -> CustomerDTO:
        """
        Create a new customer.

        Raises:
            DuplicateEntityError: If email already exists
            ValidationError: If any validation fails
        """
        email_vo = Email(email)

        # Check if email already exists
        existing = await self.customer_repo.find_by_email(email_vo)
        if existing:
            raise DuplicateEntityError(f"Customer with email {email} already exists")

        # Create customer
        customer = Customer(
            id=CustomerId.generate(),
            email=email_vo,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
        )

        # Save
        await self.customer_repo.save(customer)

        return customer_to_dto(customer)


class GetCustomer:
    """Use case for retrieving a customer."""

    def __init__(self, customer_repo: CustomerRepository) -> None:
        self.customer_repo = customer_repo

    async def execute(self, customer_id: str) -> CustomerDTO | None:
        """Get customer by ID."""
        customer = await self.customer_repo.find_by_id(CustomerId(customer_id))

        if not customer:
            return None

        return customer_to_dto(customer)
