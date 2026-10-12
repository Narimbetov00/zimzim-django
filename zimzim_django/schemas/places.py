"""Places and seating areas schemas for ZimZim API."""

from __future__ import annotations

from typing import Optional, Union
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema, PaginatedResponse


class Place(BaseSchema):
    """Restaurant zone, hall, table, or seating place."""

    id: int
    organization_id: Optional[int] = None
    name: Optional[str] = None
    tip: Optional[Union[float, int]] = None
    sort: Optional[int] = None
    status: Optional[int] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    price_type: Optional[str] = None
    extra_price: Optional[Union[float, int, str]] = None
    per_hour_price: Optional[Union[float, int, str]] = None
    online_place_id: Optional[Union[int, str]] = None
    deleted_at: Optional[str] = None


class PlaceListResponse(PaginatedResponse[Place]):
    """Paginated list of places."""
    pass
