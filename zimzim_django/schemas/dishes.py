"""Dish schemas for ZimZim menu dishes catalog."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Union
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema, PaginatedResponse


class DishKitchener(BaseSchema):
    """Kitchener / chef details attached to a printer."""

    id: int
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    login: Optional[str] = None
    address: Optional[str] = None
    company_name: Optional[str] = None
    type: Optional[int] = None
    status: Optional[int] = None
    organization_id: Optional[int] = None
    is_main_print: Optional[Union[int, bool]] = None
    can_remove_dish: Optional[Union[int, bool]] = None
    percent: Optional[Union[str, float]] = None
    payment_type: Optional[str] = None
    guarantee: Optional[Union[str, float]] = None
    roles: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    salary: Optional[Union[str, float]] = None
    working_days: Optional[int] = None
    working_hours: Optional[int] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None


class DishPrinter(BaseSchema):
    """Kitchen / station printer configured for a dish."""

    id: int
    organization_id: Optional[int] = None
    name: Optional[str] = None
    ip_address: Optional[str] = None
    status: Optional[int] = None
    cash_register: Optional[int] = None
    kitchener_id: Optional[int] = None
    type: Optional[str] = None
    kitchener: Optional[DishKitchener] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None


class Dish(BaseSchema):
    """Menu dish entity in ZimZim dishes catalog."""

    id: int
    organization_id: Optional[int] = None
    name: Optional[str] = None
    barcode: Optional[str] = None
    file_id: Optional[int] = None
    unit_id: Optional[int] = None
    category_id: Optional[int] = None
    amount: Optional[Union[str, float, int]] = None
    sort: Optional[int] = None
    price: Optional[Union[str, float, int]] = None
    min_price: Optional[Union[str, float, int]] = None
    status: Optional[int] = None
    type: Optional[int] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    printer_id: Optional[int] = None
    auto_crop: Optional[Union[int, bool]] = None
    quantity: Optional[Union[str, float, int]] = None
    storage_category_id: Optional[int] = None
    rm_storage_id: Optional[int] = None
    telegram_status: Optional[int] = None
    telegram_sort: Optional[int] = None
    telegram_price: Optional[Union[str, float, int]] = None
    telegram_category_id: Optional[int] = None
    is_set: Optional[Union[int, bool]] = None
    linking_code: Optional[str] = None
    production_quantity: Optional[Union[str, float, int]] = None
    cooking_time: Optional[int] = None
    has_marking_code: Optional[Union[int, bool]] = None
    deficit_threshold: Optional[Union[str, float, int]] = None
    average_quantity: Optional[Union[str, float, int]] = None
    old_price: Optional[Union[str, float, int]] = None
    old_organization_id: Optional[int] = None
    deleted_at: Optional[Union[str, int]] = None
    sales_card_only: Optional[Union[int, bool]] = None
    waste_value: Optional[Union[str, float, int]] = None
    waste_type: Optional[str] = None
    calorie: Optional[Union[str, float, int]] = None
    plu: Optional[str] = None
    mxik: Optional[str] = None
    printer: Optional[DishPrinter] = None

    @property
    def numeric_price(self) -> float:
        """Parse price as float safely."""
        try:
            return float(self.price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_min_price(self) -> float:
        """Parse minimum price as float safely."""
        try:
            return float(self.min_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_amount(self) -> float:
        """Parse amount as float safely."""
        try:
            return float(self.amount or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_quantity(self) -> Optional[float]:
        """Parse quantity stock as float safely (None if not tracked)."""
        if self.quantity is None:
            return None
        try:
            return float(self.quantity)
        except (ValueError, TypeError):
            return None

    @property
    def is_active(self) -> bool:
        """Check if dish is active in menu."""
        return self.status == 1


class DishListResponse(PaginatedResponse[Dish]):
    """Paginated response containing list of dishes."""

    pass
