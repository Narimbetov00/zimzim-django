"""Base transport definitions and error handling."""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional
from urllib.parse import urljoin

from zimzim_django.exceptions import (
    ZimZimAPIError,
    ZimZimAuthError,
    ZimZimNotFoundError,
    ZimZimRateLimitError,
    ZimZimValidationError,
)

logger = logging.getLogger("zimzim_django")


class BaseTransport:
    """Abstract base class for ZimZim transports."""

    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")

    def build_url(self, path: str) -> str:
        """Compose absolute URL from path or relative endpoint."""
        clean_path = path.lstrip("/")
        return f"{self.base_url}/{clean_path}"

    def prepare_params(self, params: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Format and sanitize query parameters."""
        if not params:
            return {}
        cleaned: Dict[str, Any] = {}
        for key, val in params.items():
            if val is None:
                continue
            if isinstance(val, bool):
                cleaned[key] = "1" if val else "0"
            else:
                cleaned[key] = str(val)
        return cleaned

    def handle_error_response(self, status_code: int, response_json: Any, raw_text: str) -> None:
        """Parse HTTP status code and raise appropriate ZimZim exception."""
        message = ""
        error_code = None

        if isinstance(response_json, dict):
            # Check standard fields: message, error, description
            message = (
                response_json.get("message")
                or response_json.get("error_description")
                or response_json.get("description")
                or str(response_json.get("error") or "")
            )
            error_code = response_json.get("error_code") or response_json.get("code")

        if not message:
            message = raw_text[:300] or f"HTTP {status_code} error from ZimZim"

        if status_code in (401, 403):
            raise ZimZimAuthError(
                message=f"ZimZim authentication error ({status_code}): {message}",
                status_code=status_code,
                raw_response=response_json or raw_text,
            )
        elif status_code == 404:
            raise ZimZimNotFoundError(
                message=f"ZimZim resource not found (404): {message}",
                status_code=404,
                raw_response=response_json or raw_text,
            )
        elif status_code in (422, 400):
            raise ZimZimValidationError(
                message=f"ZimZim validation error ({status_code}): {message}",
                status_code=status_code,
                raw_response=response_json or raw_text,
            )
        elif status_code == 429:
            raise ZimZimRateLimitError(
                message=f"ZimZim rate limit reached (429): {message}",
                raw_response=response_json or raw_text,
            )
        else:
            raise ZimZimAPIError(
                message=f"ZimZim API request failed ({status_code}): {message}",
                status_code=status_code,
                error_code=error_code,
                raw_response=response_json or raw_text,
            )
