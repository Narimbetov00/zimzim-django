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


class DishesReportItem(BaseSchema):
    """Single dish sales summary within dishes report."""

    product_id: int
    name: Optional[str] = None
    category: Optional[str] = None
    unit: Optional[str] = None
    quantity: Optional[Union[str, float, int]] = 0
    price: Optional[Union[str, float, int]] = 0
    sum: Optional[Union[float, int, str]] = 0
    coming_price: Optional[Union[str, float, int]] = 0
    status: Optional[int] = None
    is_set: Optional[Union[int, bool]] = None
    is_set_child: Optional[Union[int, bool]] = None
    set_product_id: Optional[int] = None
    set_product: Optional[Any] = None

    @property
    def numeric_quantity(self) -> float:
        """Parse quantity as float safely."""
        try:
            return float(self.quantity or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_price(self) -> float:
        """Parse price as float safely."""
        try:
            return float(self.price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_sum(self) -> float:
        """Parse sum as float safely."""
        try:
            return float(self.sum or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_coming_price(self) -> float:
        """Parse coming / cost price as float safely."""
        try:
            return float(self.coming_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def profit(self) -> float:
        """Calculate gross profit (revenue minus cost)."""
        return self.numeric_sum - (self.numeric_coming_price * self.numeric_quantity)

    @property
    def profit_margin(self) -> float:
        """Calculate profit margin percentage."""
        if self.numeric_sum > 0:
            return (self.profit / self.numeric_sum) * 100.0
        return 0.0


class DishesReportResponse(BaseSchema):
    """Aggregated dishes sales report response with analytical helpers."""

    items: List[DishesReportItem] = Field(default_factory=list)
    start_at: Optional[int] = None
    end_at: Optional[int] = None

    def __len__(self) -> int:
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __getitem__(self, index: int) -> DishesReportItem:
        return self.items[index]

    @property
    def total_sum(self) -> float:
        """Calculate total sales revenue across all dishes."""
        return sum(item.numeric_sum for item in self.items)

    @property
    def total_quantity(self) -> float:
        """Calculate total quantity of dishes sold."""
        return sum(item.numeric_quantity for item in self.items)

    @property
    def total_profit(self) -> float:
        """Calculate total gross profit across all dishes."""
        return sum(item.profit for item in self.items)

    @property
    def categories(self) -> List[str]:
        """Return unique category names in the report."""
        seen = set()
        result = []
        for item in self.items:
            cat = item.category or "Uncategorized"
            if cat not in seen:
                seen.add(cat)
                result.append(cat)
        return result

    def by_category(self, category_name: str) -> List[DishesReportItem]:
        """Filter dishes belonging to a specific category (case-insensitive substring or exact)."""
        name_lower = category_name.strip().lower()
        return [
            item for item in self.items
            if item.category and name_lower in item.category.lower()
        ]

    def top_selling(self, limit: int = 10, by: str = "sum") -> List[DishesReportItem]:
        """Return top selling dishes sorted by 'sum' (revenue) or 'quantity'."""
        if by == "quantity":
            return sorted(self.items, key=lambda x: x.numeric_quantity, reverse=True)[:limit]
        return sorted(self.items, key=lambda x: x.numeric_sum, reverse=True)[:limit]


