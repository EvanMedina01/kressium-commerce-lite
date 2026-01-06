"""Cart API router."""

from fastapi import APIRouter, HTTPException, Path, status

from ....application.dto.responses import CartDTO
from ....application.use_cases.cart_use_cases import (
    AddToCart,
    ClearCart,
    CreateCart,
    GetCart,
    RemoveFromCart,
    UpdateCartItemQuantity,
)
from ....domain.exceptions import DomainException, EntityNotFoundError, InsufficientStockError
from ..dependencies import CartRepositoryDep, ProductRepositoryDep
from ..schemas import AddToCartRequest, MessageResponse, UpdateCartItemRequest

router = APIRouter(prefix="/carts", tags=["carts"])


@router.post(
    "/customer/{customer_id}",
    response_model=CartDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Create or get cart for customer",
)
async def create_cart(
    customer_id: str = Path(..., description="Customer ID"),
    cart_repo: CartRepositoryDep = None,
) -> CartDTO:
    """Create a new cart for a customer or return existing one."""
    try:
        use_case = CreateCart(cart_repo)
        return await use_case.execute(customer_id)
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/{cart_id}",
    response_model=CartDTO,
    summary="Get cart",
)
async def get_cart(
    cart_id: str = Path(..., description="Cart ID"),
    cart_repo: CartRepositoryDep = None,
) -> CartDTO:
    """Get cart details with all items."""
    try:
        use_case = GetCart(cart_repo)
        return await use_case.execute(cart_id)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/{cart_id}/items",
    response_model=CartDTO,
    summary="Add item to cart",
)
async def add_to_cart(
    request: AddToCartRequest,
    cart_id: str = Path(..., description="Cart ID"),
    cart_repo: CartRepositoryDep = None,
    product_repo: ProductRepositoryDep = None,
) -> CartDTO:
    """Add a product to the cart or increase quantity if already present."""
    try:
        use_case = AddToCart(cart_repo, product_repo)
        return await use_case.execute(
            cart_id=cart_id,
            product_id=request.product_id,
            quantity=request.quantity,
        )
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InsufficientStockError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete(
    "/{cart_id}/items/{product_id}",
    response_model=CartDTO,
    summary="Remove item from cart",
)
async def remove_from_cart(
    cart_id: str = Path(..., description="Cart ID"),
    product_id: str = Path(..., description="Product ID"),
    cart_repo: CartRepositoryDep = None,
) -> CartDTO:
    """Remove a product from the cart."""
    try:
        use_case = RemoveFromCart(cart_repo)
        return await use_case.execute(cart_id, product_id)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.put(
    "/{cart_id}/items/{product_id}",
    response_model=CartDTO,
    summary="Update cart item quantity",
)
async def update_cart_item(
    request: UpdateCartItemRequest,
    cart_id: str = Path(..., description="Cart ID"),
    product_id: str = Path(..., description="Product ID"),
    cart_repo: CartRepositoryDep = None,
    product_repo: ProductRepositoryDep = None,
) -> CartDTO:
    """Update the quantity of an item in the cart."""
    try:
        use_case = UpdateCartItemQuantity(cart_repo, product_repo)
        return await use_case.execute(
            cart_id=cart_id,
            product_id=product_id,
            new_quantity=request.quantity,
        )
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InsufficientStockError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete(
    "/{cart_id}",
    response_model=MessageResponse,
    summary="Clear cart",
)
async def clear_cart(
    cart_id: str = Path(..., description="Cart ID"),
    cart_repo: CartRepositoryDep = None,
) -> MessageResponse:
    """Remove all items from the cart."""
    try:
        use_case = ClearCart(cart_repo)
        await use_case.execute(cart_id)
        return MessageResponse(message="Cart cleared successfully")
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except DomainException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
