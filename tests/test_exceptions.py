"""Unit tests for exception handling."""

import pytest
from zimzim_django.exceptions import (
    ZimZimAPIError,
    ZimZimAuthError,
    ZimZimNotFoundError,
    ZimZimRateLimitError,
    ZimZimValidationError,
)
from zimzim_django.transport.base import BaseTransport


def test_transport_error_handling():
    bt = BaseTransport(base_url="https://api.test")

    with pytest.raises(ZimZimAuthError):
        bt.handle_error_response(401, {"message": "Unauthenticated"}, "")

    with pytest.raises(ZimZimNotFoundError):
        bt.handle_error_response(404, {"message": "Not Found"}, "")

    with pytest.raises(ZimZimValidationError):
        bt.handle_error_response(422, {"message": "Unprocessable entity"}, "")

    with pytest.raises(ZimZimRateLimitError):
        bt.handle_error_response(429, {"message": "Too Many Requests"}, "")

    with pytest.raises(ZimZimAPIError):
        bt.handle_error_response(500, {"message": "Server error"}, "")
