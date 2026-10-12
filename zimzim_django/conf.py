"""Configuration module for ZimZim Django integration.

Allows reading configuration seamlessly from Django settings or environment variables,
with fallback default values.
"""

from __future__ import annotations

import os
from typing import Any, Dict, Optional


class ZimZimSettings:
    """Settings wrapper for ZimZim integration."""

    DEFAULTS: Dict[str, Any] = {
        "BASE_URL": "https://api-kafe.zim-zim.uz",
        "PHONE": "",
        "PASSWORD": "",
        "TOKEN": "",
        "TIMEOUT": 30.0,
        "MAX_RETRIES": 3,
        "RETRY_BACKOFF_FACTOR": 0.5,
        "DEFAULT_LANGUAGE": "en",
        "DEFAULT_FORMAT": "json",
        "CACHE_ENABLED": True,
        "CACHE_TIMEOUT": 43200,  # 12 hours
        "CACHE_KEY": "zimzim_auth_token",
    }

    def __init__(self, overrides: Optional[Dict[str, Any]] = None) -> None:
        self._overrides = overrides or {}

    def _get_django_settings(self) -> Dict[str, Any]:
        """Attempt to read from django.conf.settings.ZIMZIM."""
        try:
            from django.conf import settings  # type: ignore

            if hasattr(settings, "ZIMZIM") and isinstance(settings.ZIMZIM, dict):
                return settings.ZIMZIM
            # Fallback to separate ZIMZIM_* variables
            extracted: Dict[str, Any] = {}
            for key in self.DEFAULTS:
                django_key = f"ZIMZIM_{key}"
                if hasattr(settings, django_key):
                    extracted[key] = getattr(settings, django_key)
            return extracted
        except Exception:
            return {}

    def get(self, key: str, default: Any = None) -> Any:
        """Get setting value with resolution order: overrides -> django settings -> env -> defaults."""
        key_upper = key.upper()

        # 1. Direct explicit overrides
        if key_upper in self._overrides and self._overrides[key_upper] is not None:
            return self._overrides[key_upper]

        # 2. Django settings
        django_cfg = self._get_django_settings()
        if key_upper in django_cfg and django_cfg[key_upper] is not None:
            return django_cfg[key_upper]

        # 3. Environment variables (e.g. ZIMZIM_BASE_URL)
        env_val = os.getenv(f"ZIMZIM_{key_upper}")
        if env_val is not None:
            # Handle int/float/bool conversion if needed
            default_val = self.DEFAULTS.get(key_upper)
            if isinstance(default_val, bool):
                return env_val.lower() in ("true", "1", "yes")
            if isinstance(default_val, int):
                try:
                    return int(env_val)
                except ValueError:
                    return env_val
            if isinstance(default_val, float):
                try:
                    return float(env_val)
                except ValueError:
                    return env_val
            return env_val

        # 4. Default configuration
        if key_upper in self.DEFAULTS:
            return self.DEFAULTS[key_upper]

        return default

    @property
    def base_url(self) -> str:
        url = str(self.get("BASE_URL") or "").rstrip("/")
        return url

    @property
    def phone(self) -> str:
        return str(self.get("PHONE") or "").strip()

    @property
    def password(self) -> str:
        return str(self.get("PASSWORD") or "").strip()

    @property
    def token(self) -> str:
        return str(self.get("TOKEN") or "").strip()

    @property
    def timeout(self) -> float:
        return float(self.get("TIMEOUT", 30.0))

    @property
    def max_retries(self) -> int:
        return int(self.get("MAX_RETRIES", 3))

    @property
    def retry_backoff_factor(self) -> float:
        return float(self.get("RETRY_BACKOFF_FACTOR", 0.5))

    @property
    def default_language(self) -> str:
        return str(self.get("DEFAULT_LANGUAGE", "en"))

    @property
    def default_format(self) -> str:
        return str(self.get("DEFAULT_FORMAT", "json"))

    @property
    def cache_enabled(self) -> bool:
        return bool(self.get("CACHE_ENABLED", True))

    @property
    def cache_timeout(self) -> int:
        return int(self.get("CACHE_TIMEOUT", 43200))

    @property
    def cache_key(self) -> str:
        return str(self.get("CACHE_KEY", "zimzim_auth_token"))


# Default global settings instance
settings = ZimZimSettings()
