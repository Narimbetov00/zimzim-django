"""Base schema and response models for ZimZim API."""

from __future__ import annotations

from typing import Any, Dict, Generic, List, Optional, TypeVar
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
