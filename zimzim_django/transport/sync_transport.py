"""Synchronous HTTP transport for ZimZim API."""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional

import httpx

from zimzim_django.conf import settings
from zimzim_django.exceptions import (
    ZimZimAuthError,
    ZimZimConnectionError,
    ZimZimTimeoutError,
)
from zimzim_django.transport.base import BaseTransport
from zimzim_django.transport.token_manager import TokenManager

logger = logging.getLogger("zimzim_django.transport")


class SyncTransport(BaseTransport):
    """Synchronous transport utilizing httpx.Client."""

    AUTH_ENDPOINT = "api/v1/app/auth/sign-in"

    def __init__(
        self,
        base_url: Optional[str] = None,
        phone: Optional[str] = None,
        password: Optional[str] = None,
        token: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
        client: Optional[httpx.Client] = None,
    ) -> None:
        resolved_base_url = (base_url or settings.base_url).rstrip("/")
        super().__init__(resolved_base_url)

        self.phone = phone if phone is not None else settings.phone
        self.password = password if password is not None else settings.password
        self.timeout = timeout if timeout is not None else settings.timeout
        self.max_retries = max_retries if max_retries is not None else settings.max_retries

        self.token_manager = TokenManager(
            base_url=self.base_url,
            phone=self.phone,
            password=self.password,
            static_token=token if token is not None else settings.token,
        )

        self._client = client or httpx.Client(
            timeout=httpx.Timeout(self.timeout),
            headers={"Accept": "application/json"},
        )
        self._owns_client = client is None

    def authenticate(self) -> str:
        """Perform sign-in request to retrieve fresh token."""
        if not self.phone or not self.password:
            raise ZimZimAuthError(
                "Phone and password are required for ZimZim authentication."
            )

        url = self.build_url(self.AUTH_ENDPOINT)
        payload = {"phone": self.phone, "password": self.password}
        logger.debug("Requesting ZimZim token for phone: %s", self.phone)

        try:
            response = self._client.post(url, json=payload)
        except httpx.TimeoutException as exc:
            raise ZimZimTimeoutError(f"Authentication timed out: {exc}") from exc
        except httpx.RequestError as exc:
            raise ZimZimConnectionError(f"Authentication connection error: {exc}") from exc

        try:
            data = response.json()
        except Exception:
            data = {}

        if response.status_code != 200:
            self.handle_error_response(response.status_code, data, response.text)

        token = self.token_manager.parse_auth_response(data)
        self.token_manager.set_cached_token(token)
        return token

    def get_token(self) -> str:
        """Get valid token from cache or authenticate."""
        token = self.token_manager.get_cached_token()
        if not token:
            token = self.authenticate()
        return token

    def request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        require_auth: bool = True,
        return_text: bool = False,
    ) -> Any:
        """Execute HTTP request with authentication and retry logic."""
        url = self.build_url(path)
        req_headers = {"Accept": "application/json, text/html, */*"}
        if headers:
            req_headers.update(headers)

        if require_auth:
            token = self.get_token()
            req_headers["Authorization"] = f"Bearer {token}"

        clean_params = self.prepare_params(params)

        for attempt in range(self.max_retries + 1):
            try:
                response = self._client.request(
                    method=method.upper(),
                    url=url,
                    params=clean_params,
                    json=json_data,
                    headers=req_headers,
                )
            except httpx.TimeoutException as exc:
                if attempt == self.max_retries:
                    raise ZimZimTimeoutError(f"Request to {url} timed out: {exc}") from exc
                continue
            except httpx.RequestError as exc:
                if attempt == self.max_retries:
                    raise ZimZimConnectionError(f"Request to {url} failed: {exc}") from exc
                continue

            # Handle 401 Unauthorized token expiry with 1 automatic retry
            if response.status_code == 401 and require_auth and attempt == 0:
                logger.info("Received 401 from ZimZim. Refreshing token and retrying...")
                self.token_manager.invalidate_token()
                new_token = self.authenticate()
                req_headers["Authorization"] = f"Bearer {new_token}"
                continue

            # Check if text is explicitly requested
            if return_text:
                if response.status_code >= 400:
                    self.handle_error_response(response.status_code, {}, response.text)
                return response.text

            # Process JSON response
            try:
                data = response.json()
            except Exception:
                data = {}

            if response.status_code >= 400:
                self.handle_error_response(response.status_code, data, response.text)

            # If response is HTML or text and JSON couldn't be parsed
            content_type = response.headers.get("content-type", "").lower()
            if ("text/html" in content_type or "text/plain" in content_type) and not data:
                return response.text

            return data

    def close(self) -> None:
        """Close HTTP client session."""
        if self._owns_client and not self._client.is_closed:
            self._client.close()

    def __enter__(self) -> SyncTransport:
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        self.close()
