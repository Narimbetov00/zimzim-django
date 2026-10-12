"""Base schema and response models for ZimZim API."""

from __future__ import annotations

from typing import Any, Dict, Generic, List, Optional, TypeVar, Union
from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class BaseSchema(BaseModel):
    """Base schema for ZimZim models."""

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        extra="allow",  # Allow extra fields for forward compatibility with API changes
    )


class APIResponseEnvelope(BaseSchema, Generic[T]):
    """Standard envelope for ZimZim responses."""

    success: Optional[T] = None
    data: Optional[T] = None
    message: Optional[str] = None
    error: Optional[Any] = None
    status: Optional[int] = None


class PaginationLink(BaseSchema):
    """Link element in pagination links list."""

    url: Optional[str] = None
    label: Optional[str] = None
    page: Optional[Union[int, str]] = None
    active: Optional[bool] = None


class PaginatedResponse(BaseSchema, Generic[T]):
    """Standard paginated collection response (e.g., places, categories, user/all)."""

    current_page: Optional[int] = None
    data: List[T] = Field(default_factory=list)
    first_page_url: Optional[str] = None
    from_: Optional[int] = Field(default=None, alias="from")
    last_page: Optional[int] = None
    last_page_url: Optional[str] = None
    links: Optional[List[PaginationLink]] = Field(default_factory=list)
    next_page_url: Optional[str] = None
    path: Optional[str] = None
    per_page: Optional[int] = None
    prev_page_url: Optional[str] = None
    to: Optional[int] = None
    total: Optional[int] = None

