"""Authentication service implementations."""

from __future__ import annotations

from typing import Any, Dict, Optional

from zimzim_django.schemas.auth import SignInRequest, SignInResponse
from zimzim_django.services.base import BaseAsyncService, BaseService


class AuthService(BaseService):
    """Synchronous authentication operations."""

    ENDPOINT = "api/v1/app/auth/sign-in"

    def sign_in(self, phone: str, password: str) -> SignInResponse:
        """Authenticate user and return SignInResponse with token."""
        payload = SignInRequest(phone=phone, password=password).model_dump()
        raw = self.transport.request(
            method="POST",
            path=self.ENDPOINT,
            json_data=payload,
            require_auth=False,
        )
        return SignInResponse.model_validate(raw)

    def get_token(self) -> str:
        """Retrieve active Bearer token."""
        return self.transport.get_token()


class AsyncAuthService(BaseAsyncService):
    """Asynchronous authentication operations."""

    ENDPOINT = "api/v1/app/auth/sign-in"

    async def sign_in(self, phone: str, password: str) -> SignInResponse:
        """Authenticate user and return SignInResponse with token asynchronously."""
        payload = SignInRequest(phone=phone, password=password).model_dump()
        raw = await self.transport.request(
            method="POST",
            path=self.ENDPOINT,
            json_data=payload,
            require_auth=False,
        )
        return SignInResponse.model_validate(raw)

    async def get_token(self) -> str:
        """Retrieve active Bearer token asynchronously."""
        return await self.transport.get_token()
