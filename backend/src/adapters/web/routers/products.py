"""Product API router."""

from typing import List

from fastapi import APIRouter, HTTPException, Query, status

from ....application.dto.responses import ProductDTO
from ....application.use_cases.product_use_cases import (
    CreateProduct,
    GetProduct,
    ListProducts,
)
from ....domain.exceptions import DomainException, DuplicateEntityError, EntityNotFoundError
from ..dependencies import ProductRepositoryDep
from ..schemas import CreateProductRequest

router = APIRouter(prefix="/products", tags=["products"])


@router.post(
    "",
    response_model=ProductDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
)
async def create_product(
    request: CreateProductRequest,
    product_repo: ProductRepositoryDep,
) -> ProductDTO:
    """Create a new product in the catalog."""
    try:
        use_case = CreateProduct(product_repo)
        return await use_case.execute(
            sku=request.sku,
            name=request.name,
            price=request.price,
            currency=request.currency,
            stock=request.stock,
            description=request.description,
            weight=request.weight,
            category=request.category,
            image_url=request.image_url,
        )
    except DuplicateEntityError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "",
    response_model=List[ProductDTO],
    summary="List products",
)
async def list_products(
    product_repo: ProductRepositoryDep,
    limit: int = Query(default=100, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    search: str | None = Query(default=None, max_length=200),
    category: str | None = Query(default=None, max_length=100),
) -> List[ProductDTO]:
    """
    List products with optional filters.

    - **limit**: Maximum number of products to return
    - **offset**: Number of products to skip
    - **search**: Search in product name or SKU
    - **category**: Filter by category
    """
    try:
        use_case = ListProducts(product_repo)
        return await use_case.execute(
            limit=limit,
            offset=offset,
            search=search,
            category=category,
        )
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/{product_id}",
    response_model=ProductDTO,
    summary="Get product by ID",
)
async def get_product(
    product_id: str,
    product_repo: ProductRepositoryDep,
) -> ProductDTO:
    """Get detailed information about a specific product."""
    try:
        use_case = GetProduct(product_repo)
        return await use_case.execute(product_id)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
