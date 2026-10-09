"""Unit tests for TokenManager."""

import pytest
from zimzim_django.exceptions import ZimZimAuthError
from zimzim_django.transport.token_manager import TokenManager


def test_token_manager_static_token():
    tm = TokenManager(base_url="https://api.test", static_token="my_static_token")
    assert tm.get_cached_token() == "my_static_token"


def test_token_manager_memory_cache():
    tm = TokenManager(base_url="https://api.test", enable_cache=True, cache_timeout=60)
    assert tm.get_cached_token() is None

    tm.set_cached_token("new_token_123")
    assert tm.get_cached_token() == "new_token_123"

    tm.invalidate_token()
    assert tm.get_cached_token() is None


def test_token_manager_parse_auth_response():
    tm = TokenManager(base_url="https://api.test")
    # Success format
    assert tm.parse_auth_response({"success": {"token": "token_abc"}}) == "token_abc"
    # Direct format
    assert tm.parse_auth_response({"token": "token_xyz"}) == "token_xyz"

    with pytest.raises(ZimZimAuthError):
        tm.parse_auth_response({"error": "invalid_credentials"})
