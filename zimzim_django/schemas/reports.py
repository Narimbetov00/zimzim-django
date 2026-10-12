"""Report schemas for ZimZim courier and waiter metrics."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Union
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema


class CourierSummary(BaseSchema):
    """Aggregated courier performance record."""

    user_id: Optional[int] = None
    user_name: Optional[str] = None
    orders_count: Optional[int] = None
    total_amount: Optional[float] = None
    delivered_count: Optional[int] = None
    canceled_count: Optional[int] = None
    delivery_fee: Optional[float] = None


class CourierReportResponse(BaseSchema):
    """Response structure for general courier report."""

    data: List[Dict[str, Any]] = Field(default_factory=list)
    total: Optional[Dict[str, Any]] = None
    start_at: Optional[int] = None
    end_at: Optional[int] = None


class CourierDetailResponse(BaseSchema):
    """Detailed breakdown for a specific courier."""

    user_id: Optional[int] = None
    user_name: Optional[str] = None
    orders: List[Dict[str, Any]] = Field(default_factory=list)
    summary: Optional[Dict[str, Any]] = None
    start_at: Optional[int] = None
    end_at: Optional[int] = None


class WaiterSummary(BaseSchema):
    """Aggregated waiter performance record."""

    user_id: Optional[int] = None
    user_name: Optional[str] = None
    orders_count: Optional[int] = None
    total_amount: Optional[float] = None
    service_amount: Optional[float] = None
    discount_amount: Optional[float] = None


class WaiterReportResponse(BaseSchema):
    """Response structure for general waiter report."""

    data: List[Dict[str, Any]] = Field(default_factory=list)
    total: Optional[Dict[str, Any]] = None
    start_at: Optional[int] = None
    end_at: Optional[int] = None


class WaiterDetailResponse(BaseSchema):
    """Detailed breakdown for a specific waiter."""

    user_id: Optional[int] = None
    user_name: Optional[str] = None
    orders: List[Dict[str, Any]] = Field(default_factory=list)
    summary: Optional[Dict[str, Any]] = None
    start_at: Optional[int] = None
    end_at: Optional[int] = None


class ZReportResponse(BaseSchema):
    """Z-Report printable receipt response containing HTML."""

    html: str
    by: str
    start_at: Optional[int] = None
    end_at: Optional[int] = None
    target_ids: Optional[Union[int, str, List[Union[int, str]]]] = None

    def __str__(self) -> str:
        return self.html

    def save_html(self, file_path: str) -> None:
        """Save HTML receipt to a local file."""
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(self.html)

