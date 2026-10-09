"""ZimZim Django Integration Library.

Enterprise-grade Python SDK and Django application for seamless communication
with ZimZim API.
"""

from zimzim_django.apps import ZimZimConfig
from zimzim_django.client import AsyncZimZimClient, ZimZimClient
from zimzim_django.conf import settings
from zimzim_django.exceptions import (
    ZimZimAPIError,
    ZimZimAuthError,
    ZimZimConnectionError,
    ZimZimError,
    ZimZimNotFoundError,
    ZimZimRateLimitError,
    ZimZimTimeoutError,
    ZimZimValidationError,
)

__version__ = "0.1.0"
default_app_config = "zimzim_django.apps.ZimZimConfig"

__all__ = [
    "AsyncZimZimClient",
    "ZimZimAPIError",
    "ZimZimAuthError",
    "ZimZimClient",
    "ZimZimConfig",
    "ZimZimConnectionError",
    "ZimZimError",
    "ZimZimNotFoundError",
    "ZimZimRateLimitError",
    "ZimZimTimeoutError",
    "ZimZimValidationError",
    "settings",
]
