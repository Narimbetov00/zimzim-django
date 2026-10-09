"""Custom exceptions for ZimZim API integration."""

from typing import Any, Optional


class ZimZimError(Exception):
    """Base exception for all ZimZim errors."""

    def __init__(self, message: str, raw_response: Optional[Any] = None) -> None:
        super().__init__(message)
        self.message = message
        self.raw_response = raw_response


class ZimZimAuthError(ZimZimError):
    """Raised when authentication fails or token is invalid/expired."""

    def __init__(
        self,
        message: str = "ZimZim authentication failed or invalid credentials",
        status_code: int = 401,
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, raw_response)
        self.status_code = status_code


class ZimZimAPIError(ZimZimError):
    """Raised when ZimZim API responds with an error status code or error payload."""

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        error_code: Optional[Any] = None,
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, raw_response)
        self.status_code = status_code
        self.error_code = error_code


class ZimZimNotFoundError(ZimZimAPIError):
    """Raised when requested resource is not found (404)."""

    def __init__(
        self,
        message: str = "Resource not found",
        status_code: int = 404,
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, status_code=status_code, raw_response=raw_response)


class ZimZimValidationError(ZimZimAPIError):
    """Raised when request payload fails validation (422 or bad params)."""

    def __init__(
        self,
        message: str = "Validation failed",
        status_code: int = 422,
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, status_code=status_code, raw_response=raw_response)


class ZimZimRateLimitError(ZimZimAPIError):
    """Raised when ZimZim API rate limit is exceeded (429)."""

    def __init__(
        self,
        message: str = "Too many requests to ZimZim API",
        retry_after: Optional[float] = None,
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, status_code=429, raw_response=raw_response)
        self.retry_after = retry_after


class ZimZimTimeoutError(ZimZimError):
    """Raised when network request times out."""

    def __init__(
        self,
        message: str = "Request to ZimZim API timed out",
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, raw_response)


class ZimZimConnectionError(ZimZimError):
    """Raised when connection to ZimZim API fails."""

    def __init__(
        self,
        message: str = "Failed to connect to ZimZim API",
        raw_response: Optional[Any] = None,
    ) -> None:
        super().__init__(message, raw_response)
