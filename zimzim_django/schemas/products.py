"""Product and inventory schemas for ZimZim products, recipes, and warehouse items."""

from __future__ import annotations

from enum import IntEnum
from typing import Any

from pydantic import Field

from zimzim_django.schemas.common import BaseSchema, PaginatedResponse


class ProductType(IntEnum):
    """ZimZim product types."""

    RAW_MATERIAL = 2
    SEMI_FINISHED = 4
    DISH = 5


class ProductUnit(BaseSchema):
    """Unit of measurement (e.g. kg, liters, pcs)."""

    id: int
    organization_id: int | None = None
    name: str | None = None
    short_name: str | None = None
    sort: int | None = None
    alias: str | None = None
    status: int | None = None
    created_at: str | None = None
    updated_at: str | None = None


class ProductFile(BaseSchema):
    """Attached file / media for a product."""

    id: int
    path: str | None = None
    url: str | None = None
    name: str | None = None
    size: int | None = None
    mime: str | None = None


class ProductStorageCategory(BaseSchema):
    """Warehouse storage category (e.g. 'П/Ф РЕС')."""

    id: int
    organization_id: int | None = None
    name: str | None = None
    description: str | None = None
    unit_id: int | None = None
    parent_id: int | None = None
    sort: int | None = None
    type: int | None = None
    status: int | None = None
    use_tip_price: int | bool | None = None
    online_menu_show: int | bool | None = None
    is_service: bool | None = None
    created_at: str | None = None
    updated_at: str | None = None


class ProductStorage(BaseSchema):
    """Storage location or workshop (e.g. 'Шашлык цех')."""

    id: int
    organization_id: int | None = None
    name: str | None = None
    type: int | None = None
    warehouse_id: int | None = None
    is_default: int | bool | None = None
    status: int | None = None
    created_at: str | None = None
    updated_at: str | None = None


class ProductNestedItem(BaseSchema):
    """Lightweight representation of an ingredient or parent dish in recipes/uses."""

    id: int
    organization_id: int | None = None
    name: str | None = None
    barcode: str | None = None
    file_id: int | None = None
    unit_id: int | None = None
    category_id: int | None = None
    storage_category_id: int | None = None
    amount: str | float | int | None = None
    sort: int | None = None
    price: str | float | int | None = None
    min_price: str | float | int | None = None
    status: int | None = None
    type: int | None = None
    unit: ProductUnit | None = None

    @property
    def numeric_price(self) -> float:
        try:
            return float(self.price or 0)
        except (ValueError, TypeError):
            return 0.0


class ProductRecipe(BaseSchema):
    """Single ingredient entry in a product's recipe (tech-card/kalkulyatsiya)."""

    id: int
    product_id: int | None = None
    output_product_id: int | None = None
    quantity: str | float | int | None = None
    storage_id: int | None = None
    price: str | float | int | None = None
    cost_price: float | int | str | None = Field(default=None, alias="costPrice")
    storage: ProductStorage | None = None
    output_product: ProductNestedItem | None = None
    created_at: str | None = None
    updated_at: str | None = None

    @property
    def numeric_quantity(self) -> float:
        """Parse recipe ingredient quantity as float safely."""
        try:
            return float(self.quantity or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def numeric_cost_price(self) -> float:
        """Parse calculated component cost price as float safely."""
        try:
            return float(self.cost_price or 0)
        except (ValueError, TypeError):
            return 0.0


class ProductUse(BaseSchema):
    """Entry describing where this product is used in another product/dish's recipe."""

    id: int
    product_id: int | None = None
    output_product_id: int | None = None
    quantity: str | float | int | None = None
    storage_id: int | None = None
    price: str | float | int | None = None
    storage: ProductStorage | None = None
    product: ProductNestedItem | None = None
    created_at: str | None = None
    updated_at: str | None = None

    @property
    def numeric_quantity(self) -> float:
        """Parse usage quantity as float safely."""
        try:
            return float(self.quantity or 0)
        except (ValueError, TypeError):
            return 0.0


class Product(BaseSchema):
    """Comprehensive product / warehouse item entity in ZimZim."""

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
    deleted_at: str | None = None
    sales_card_only: int | bool | None = None
    waste_value: str | float | int | None = None
    waste_type: str | None = None
    calorie: str | float | int | None = None
    plu: str | None = None
    mxik: str | None = None
    cost_price: float | int | str | None = Field(default=None, alias="costPrice")
    created_at: str | None = None
    updated_at: str | None = None

    unit: ProductUnit | None = None
    file: ProductFile | None = None
    storage_category: ProductStorageCategory | None = Field(default=None, alias="storageCategory")
    recipes: list[ProductRecipe] = Field(default_factory=list)
    uses: list[ProductUse] = Field(default_factory=list)

    @property
    def numeric_price(self) -> float:
        """Parse price as float safely."""
        try:
            return float(self.price or 0)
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
        """Parse stock quantity as float safely."""
        if self.quantity is None:
            return None
        try:
            return float(self.quantity)
        except (ValueError, TypeError):
            return None

    @property
    def numeric_cost_price(self) -> float:
        """Parse product cost price as float safely."""
        try:
            return float(self.cost_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def total_recipe_cost(self) -> float:
        """Calculate total recipe cost from ingredient components."""
        return sum(r.numeric_cost_price for r in self.recipes)

    @property
    def is_active(self) -> bool:
        """Check if product is active."""
        return self.status == 1

    @property
    def is_semi_finished(self) -> bool:
        """Check if product is a semi-finished product (type 4 / Polufabrikat)."""
        return self.type == ProductType.SEMI_FINISHED

    @property
    def is_raw_material(self) -> bool:
        """Check if product is raw material / ingredient (type 2)."""
        return self.type == ProductType.RAW_MATERIAL

    @property
    def is_dish(self) -> bool:
        """Check if product is a menu dish (type 5)."""
        return self.type == ProductType.DISH


class ProductListResponse(PaginatedResponse[Product]):
    """Paginated response containing list of products."""
