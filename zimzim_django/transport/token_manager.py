"""Token manager for automatic token acquisition, caching, and refresh."""

from __future__ import annotations

import time
from typing import Any, Callable, Dict, Optional, Tuple

from zimzim_django.conf import settings
from zimzim_django.exceptions import ZimZimAuthError


class TokenManager:
    """Manages ZimZim Bearer tokens with caching support (Django cache or memory)."""

    def __init__(
        self,
        base_url: str,
        phone: str = "",
        password: str = "",
        static_token: str = "",
        cache_key: Optional[str] = None,
        cache_timeout: Optional[int] = None,
        enable_cache: bool = True,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.phone = phone
        self.password = password
        self.static_token = static_token
        self.cache_key = cache_key or settings.cache_key
        self.cache_timeout = cache_timeout or settings.cache_timeout
        self.enable_cache = enable_cache

        # In-memory cache fallback: (token, expiry_timestamp)
        self._memory_token: Optional[Tuple[str, float]] = None

    def _get_cache_backend(self) -> Optional[Any]:
        """Attempt to get Django cache backend if available."""
        if not self.enable_cache:
            return None
        try:
            from django.core.cache import cache  # type: ignore

            return cache
        except Exception:
            return None

    def get_cached_token(self) -> Optional[str]:
        """Retrieve token from static setting, Django cache, or memory."""
        if self.static_token:
            return self.static_token

        cache_backend = self._get_cache_backend()
        if cache_backend is not None:
            try:
                cached = cache_backend.get(self.cache_key)
                if cached:
                    return str(cached)
            except Exception:
                pass

        if self._memory_token is not None:
            token, expiry = self._memory_token
            if time.time() < expiry:
                return token

        return None

    def set_cached_token(self, token: str, ttl: Optional[int] = None) -> None:
        """Store token into cache."""
        timeout = ttl or self.cache_timeout
        cache_backend = self._get_cache_backend()
        if cache_backend is not None:
            try:
                cache_backend.set(self.cache_key, token, timeout=timeout)
            except Exception:
                pass

        self._memory_token = (token, time.time() + timeout)

    def invalidate_token(self) -> None:
        """Clear cached token on authentication failure."""
        cache_backend = self._get_cache_backend()
        if cache_backend is not None:
            try:
                cache_backend.delete(self.cache_key)
            except Exception:
                pass
        self._memory_token = None

    def parse_auth_response(self, response_json: Dict[str, Any]) -> str:
        """Extract token from ZimZim auth response JSON."""
        # Check standard format: {"success": {"token": "..."}}
        if isinstance(response_json, dict):
            success = response_json.get("success")
            if isinstance(success, dict) and success.get("token"):
                return str(success["token"])
            if response_json.get("token"):
                return str(response_json["token"])

        raise ZimZimAuthError(
            message=f"Failed to extract token from sign-in response: {response_json}",
            raw_response=response_json,
        )
