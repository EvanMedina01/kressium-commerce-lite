"""Pydantic schemas for API requests and responses."""

from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field


# Request schemas
class CreateProductRequest(BaseModel):
    """Request schema for creating a product."""

    sku: str = Field(..., min_length=3, max_length=50)
    name: str = Field(..., min_length=3, max_length=200)
    price: Decimal = Field(..., ge=0)
    currency: str = Field(..., min_length=3, max_length=3)
    stock: int = Field(..., ge=0)
    description: str | None = Field(None, max_length=2000)
    weight: float | None = Field(None, ge=0)
    category: str | None = None
    image_url: str | None = None


class AddToCartRequest(BaseModel):
    """Request schema for adding item to cart."""

    product_id: str
    quantity: int = Field(..., gt=0)


class UpdateCartItemRequest(BaseModel):
    """Request schema for updating cart item quantity."""

    quantity: int = Field(..., gt=0)


class CheckoutRequest(BaseModel):
    """Request schema for checkout."""

    street: str = Field(..., min_length=1, max_length=200)
    city: str = Field(..., min_length=1, max_length=100)
    state: str = Field(..., min_length=1, max_length=100)
    postal_code: str = Field(..., min_length=1, max_length=20)
    country: str = Field(..., min_length=2, max_length=2)
    additional_info: str | None = Field(None, max_length=500)
    shipping_method: str = Field(default="standard")


class PayOrderRequest(BaseModel):
    """Request schema for paying an order."""

    payment_method_token: str = Field(..., min_length=1)


class CancelOrderRequest(BaseModel):
    """Request schema for cancelling an order."""

    reason: str | None = None


class CreateCustomerRequest(BaseModel):
    """Request schema for creating a customer."""

    email: EmailStr
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    phone: str | None = Field(None, max_length=20)


# Response schemas inherit from DTOs via separate mapping
class ErrorResponse(BaseModel):
    """Error response schema."""

    error: str
    detail: str | None = None
    status_code: int


class MessageResponse(BaseModel):
    """Simple message response."""

    message: str
