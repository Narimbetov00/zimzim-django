"""Dish schemas for ZimZim menu dishes catalog."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from zimzim_django.schemas.common import BaseSchema, PaginatedResponse


class DishKitchener(BaseSchema):
    """Kitchener / chef details attached to a printer."""

    id: int
    name: str | None = None
    phone: str | None = None
    email: str | None = None
    login: str | None = None
    address: str | None = None
    company_name: str | None = None
    type: int | None = None
    status: int | None = None
    organization_id: int | None = None
    is_main_print: int | bool | None = None
    can_remove_dish: int | bool | None = None
    percent: str | float | None = None
    payment_type: str | None = None
    guarantee: str | float | None = None
    roles: list[dict[str, Any]] | None = Field(default_factory=list)
    salary: str | float | None = None
    working_days: int | None = None
    working_hours: int | None = None
    created_at: str | int | None = None
    updated_at: str | int | None = None


class DishPrinter(BaseSchema):
    """Kitchen / station printer configured for a dish."""

    id: int
    organization_id: int | None = None
    name: str | None = None
    ip_address: str | None = None
    status: int | None = None
    cash_register: int | None = None
    kitchener_id: int | None = None
    type: str | None = None
    kitchener: DishKitchener | None = None
    created_at: str | int | None = None
    updated_at: str | int | None = None


class Dish(BaseSchema):
    """Menu dish entity in ZimZim dishes catalog."""

    id: int
    organization_id: int | None = None
    name: str | None = None
    barcode: str | None = None
    file_id: int | None = None
    unit_id: int | None = None
    category_id: int | None = None
    amount: str | float | int | None = None
    sort: int | None = None
    price: str | float | int | None = None
    min_price: str | float | int | None = None
    status: int | None = None
    type: int | None = None
    created_at: str | int | None = None
    updated_at: str | int | None = None
    printer_id: int | None = None
    auto_crop: int | bool | None = None
    quantity: str | float | int | None = None
    storage_category_id: int | None = None
    rm_storage_id: int | None = None
    telegram_status: int | None = None
    telegram_sort: int | None = None
    telegram_price: str | float | int | None = None
    telegram_category_id: int | None = None
    is_set: int | bool | None = None
    linking_code: str | None = None
    production_quantity: str | float | int | None = None
    cooking_time: int | None = None
    has_marking_code: int | bool | None = None
    deficit_threshold: str | float | int | None = None
    average_quantity: str | float | int | None = None
    old_price: str | float | int | None = None
    old_organization_id: int | None = None
    deleted_at: str | int | None = None
    sales_card_only: int | bool | None = None
    waste_value: str | float | int | None = None
    waste_type: str | None = None
    calorie: str | float | int | None = None
    plu: str | None = None
    mxik: str | None = None
    printer: DishPrinter | None = None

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
    def numeric_quantity(self) -> float | None:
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
