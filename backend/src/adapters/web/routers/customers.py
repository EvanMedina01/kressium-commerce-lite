"""Customer API router."""

from fastapi import APIRouter, HTTPException, status

from ....application.dto.responses import CustomerDTO
from ....application.use_cases.customer_use_cases import CreateCustomer
from ....domain.exceptions import DomainException, DuplicateEntityError
from ..dependencies import CustomerRepositoryDep
from ..schemas import CreateCustomerRequest

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post(
    "",
    response_model=CustomerDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new customer",
)
async def create_customer(
    request: CreateCustomerRequest,
    customer_repo: CustomerRepositoryDep,
) -> CustomerDTO:
    """Create a new customer."""
    try:
        use_case = CreateCustomer(customer_repo)
        return await use_case.execute(
            email=request.email,
            first_name=request.first_name,
            last_name=request.last_name,
            phone=request.phone,
        )
    except DuplicateEntityError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
