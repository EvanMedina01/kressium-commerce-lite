"""Domain exceptions for Kressium Commerce Lite."""


class DomainException(Exception):
    """Base exception for all domain errors."""

    pass


class ValidationError(DomainException):
    """Raised when a domain validation fails."""

    pass


class InvariantViolation(DomainException):
    """Raised when a domain invariant is violated."""

    pass


class InsufficientStockError(DomainException):
    """Raised when there is not enough stock for an operation."""

    pass


class InvalidStateTransition(DomainException):
    """Raised when an invalid state transition is attempted."""

    pass


class EntityNotFoundError(DomainException):
    """Raised when an entity cannot be found."""

    pass


class DuplicateEntityError(DomainException):
    """Raised when attempting to create a duplicate entity."""

    pass


class InvalidQuantityError(ValidationError):
    """Raised when quantity is invalid (e.g., zero or negative)."""

    pass


class InvalidPriceError(ValidationError):
    """Raised when price is invalid (e.g., negative)."""

    pass


class InvalidCurrencyError(ValidationError):
    """Raised when currency is invalid or inconsistent."""

    pass


class InvalidEmailError(ValidationError):
    """Raised when email format is invalid."""

    pass


class InvalidSkuError(ValidationError):
    """Raised when SKU is invalid."""

    pass
