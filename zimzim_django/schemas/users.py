"""User and staff schemas for ZimZim API."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Union
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema


class UserRole(BaseSchema):
    """Role definition for a user."""

    id: Optional[int] = None
    name: Optional[str] = None
    role: Optional[str] = None
    title: Optional[str] = None


class Organization(BaseSchema):
    """Organization attached to user."""

    id: Optional[int] = None
    name: Optional[str] = None
    title: Optional[str] = None


class Storage(BaseSchema):
    """Storage or warehouse attached to user."""

    id: Optional[int] = None
    name: Optional[str] = None
    organization_id: Optional[int] = None


class UserFile(BaseSchema):
    """File attachment (avatar, photo) for user."""

    id: Optional[int] = None
    url: Optional[str] = None
    path: Optional[str] = None


class User(BaseSchema):
    """User entity in ZimZim."""

    id: int
    name: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[Union[str, int]] = None
    role_id: Optional[int] = None
    role: Optional[UserRole] = None
    file: Optional[UserFile] = None
    organizations: Optional[List[Organization]] = Field(default_factory=list)
    storages: Optional[List[Storage]] = Field(default_factory=list)
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None


class UserPaginationMeta(BaseSchema):
    """Pagination metadata if returned by ZimZim."""

    current_page: Optional[int] = None
    from_: Optional[int] = Field(default=None, alias="from")
    last_page: Optional[int] = None
    per_page: Optional[int] = None
    to: Optional[int] = None
    total: Optional[int] = None


class UserListResponse(BaseSchema):
    """Response payload for user list endpoint."""

    data: List[User] = Field(default_factory=list)
    meta: Optional[UserPaginationMeta] = None
    total: Optional[int] = None
