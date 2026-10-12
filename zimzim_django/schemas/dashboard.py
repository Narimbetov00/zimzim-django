"""Dashboard schemas for ZimZim API."""

from __future__ import annotations

from typing import List, Optional
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema


class DailySaleItem(BaseSchema):
    """Daily sales aggregation record."""

    doy: Optional[str] = Field(default=None, description="Day of year index, e.g. '274'")
    count: Optional[int] = Field(default=0, description="Order count for the day")
    goods_count: Optional[int] = Field(default=0, description="Total goods sold count")
    sum: Optional[str] = Field(default="0", description="Total revenue sum as string/decimal")
    date: Optional[str] = Field(default=None, description="Datetime timestamp string, e.g. '2026-10-01 09:37:07'")


class SalesByDayResponse(BaseSchema):
    """Response list wrapper for sales-by-day."""

    items: List[DailySaleItem] = Field(default_factory=list)
