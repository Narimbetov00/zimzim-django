"""Authentication schemas for ZimZim API."""

from __future__ import annotations

from typing import Optional
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema


class SignInRequest(BaseSchema):
    """Payload for sign-in request."""

    phone: str = Field(..., description="User phone number without plus sign, e.g. 998912553205")
    password: str = Field(..., description="User password")


class AuthTokenSuccess(BaseSchema):
    """Token response content inside success field."""

    token: str = Field(..., description="Bearer access token")
    token_type: Optional[str] = Field(default="Bearer", description="Token type")
    expires_in: Optional[int] = Field(default=None, description="Expiration time in seconds if provided")


class SignInResponse(BaseSchema):
    """Response structure for /api/v1/app/auth/sign-in."""

    success: Optional[AuthTokenSuccess] = None
    token: Optional[str] = None  # Direct token fallback if API changes
    message: Optional[str] = None

    def get_token(self) -> Optional[str]:
        """Extract token safely."""
        if self.success and self.success.token:
            return self.success.token
        return self.token
