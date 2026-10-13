"""Order schemas for ZimZim orders report and order details."""

from enum import Enum
from typing import Any, Dict, List, Optional, Union
from pydantic import Field

from zimzim_django.schemas.categories import Category
from zimzim_django.schemas.common import BaseSchema, PaginatedResponse
from zimzim_django.schemas.places import Place


class OrderType(int, Enum):
    """ZimZim order type classifications.

    DINE_IN (1): Zalda o'tirish (stollar)
    TAKEAWAY (2): Olib ketish (samovivoz)
    DELIVERY (3): Yetkazib berish (dostavka)
    """

    DINE_IN = 1
    TAKEAWAY = 2
    DELIVERY = 3

    @classmethod
    def values(cls) -> List[int]:
        """Return list of all registered integer type values."""
        return [item.value for item in cls]


class OrderUser(BaseSchema):
    """User / staff snapshot attached to an order (waiter, cashier, courier)."""

    id: int
    name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None


class OrderDishUnit(BaseSchema):
    """Measurement unit for a dish."""

    id: int
    organization_id: Optional[int] = None
    name: Optional[str] = None
    short_name: Optional[str] = None
    sort: Optional[int] = None
    alias: Optional[str] = None
    status: Optional[int] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None


class OrderDish(BaseSchema):
    """Dish definition within an ordered item."""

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
    waste_type: Optional[Any] = None
    calorie: Optional[Any] = None
    plu: Optional[Any] = None
    file: Optional[Dict[str, Any]] = None
    category: Optional[Category] = None
    unit: Optional[OrderDishUnit] = None


class OrderGood(BaseSchema):
    """Ordered item / product record in an order."""

    id: int
    organization_id: Optional[int] = None
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[Union[str, float, int]] = None
    price: Optional[Union[str, float, int]] = None
    coming_price: Optional[Union[str, float, int]] = None
    is_printed: Optional[Union[int, bool]] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    kitchener_id: Optional[int] = None
    status: Optional[int] = None
    set_id: Optional[int] = None
    is_set: Optional[Union[int, bool]] = None
    is_set_child: Optional[Union[int, bool]] = None
    is_takeaway: Optional[Union[int, bool]] = None
    comment: Optional[str] = None
    marking_codes: Optional[Any] = None
    marking_code: Optional[List[Any]] = Field(default_factory=list)
    part: Optional[str] = None
    deleted_at: Optional[Union[str, int]] = None
    uuid: Optional[str] = None
    dish: Optional[OrderDish] = None
    children: Optional[List[Dict[str, Any]]] = Field(default_factory=list)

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


class OrderTable(BaseSchema):
    """Table assigned to the order."""

    id: int
    organization_id: Optional[int] = None
    place_id: Optional[int] = None
    number: Optional[Union[int, str]] = None
    capacity: Optional[int] = None
    status: Optional[int] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    occupied_time: Optional[Union[int, str]] = None
    deleted_at: Optional[Union[str, int]] = None
    place: Optional[Place] = None


class OrderDeliveryInfo(BaseSchema):
    """Delivery address, client contact and geolocation info for the order."""

    id: Optional[int] = None
    organization_id: Optional[int] = None
    courier_id: Optional[int] = None
    order_id: Optional[int] = None
    comment: Optional[str] = None
    client_phone: Optional[str] = None
    landmark: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[Union[float, str]] = None
    longitude: Optional[Union[float, str]] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None


class PaymentType(BaseSchema):
    """Payment type classification (Cash, Payme, Click, Terminal, etc.)."""

    id: Optional[int] = None
    name: Optional[str] = None
    title: Optional[str] = None
    type: Optional[int] = None


class OrderTransaction(BaseSchema):
    """Payment transaction associated with the order."""

    id: Optional[int] = None
    organization_id: Optional[int] = None
    order_id: Optional[int] = None
    amount: Optional[Union[str, float, int]] = None
    payment_type_id: Optional[int] = None
    payment_type: Optional[Union[PaymentType, Dict[str, Any]]] = None
    paymentType: Optional[Union[PaymentType, Dict[str, Any]]] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None


class Order(BaseSchema):
    """Order entity in ZimZim reports and order listings."""

    id: int
    organization_id: Optional[int] = None
    client_id: Optional[int] = None
    user_id: Optional[int] = None
    comment: Optional[str] = None
    date: Optional[Union[int, str]] = None
    closed_date: Optional[Union[int, str]] = None
    quantity: Optional[Union[int, float]] = None
    price: Optional[Union[str, float, int]] = None
    delivery_price: Optional[Union[str, float, int]] = None
    goods_price: Optional[Union[str, float, int]] = None
    tip_price: Optional[Union[str, float, int]] = None
    status: Optional[int] = None
    type: Optional[int] = None
    printed: Optional[Union[int, bool]] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    table_id: Optional[int] = None
    check: Optional[int] = None
    goods_price_without_tip: Optional[Union[str, float, int]] = None
    order_number: Optional[int] = None
    place_price: Optional[Union[str, float, int]] = None
    is_external: Optional[Union[int, bool]] = None
    finished_date: Optional[Union[int, str]] = None
    cashier_id: Optional[int] = None
    courier_id: Optional[int] = None
    courier_accepted_at: Optional[Union[str, int]] = None
    courier_delivered_at: Optional[Union[str, int]] = None
    courier_dispatched_at: Optional[Union[str, int]] = None
    client_organization_id: Optional[int] = None
    fiscal_sign: Optional[str] = None
    qr_code_url: Optional[str] = None
    terminal_id: Optional[int] = None
    tip_percent: Optional[Union[str, float, int]] = None
    restored_at: Optional[Union[str, int]] = None
    printed_at: Optional[Union[str, int]] = None
    reservation_id: Optional[int] = None
    deleted_at: Optional[Union[str, int]] = None
    treat_as_expense: Optional[Union[int, bool]] = None
    from_offline: Optional[Union[int, bool]] = None
    expense_type: Optional[int] = None
    discount_price: Optional[Union[str, float, int]] = None
    offline_order_number: Optional[Union[str, int]] = None
    executed_date: Optional[Union[int, str]] = None
    uuid: Optional[str] = None
    installment_price: Optional[Union[str, float, int]] = None
    parent_order_id: Optional[int] = None
    first_printed_at: Optional[Union[str, int]] = None
    loyalty_discount_price: Optional[Union[str, float, int]] = None
    loyalty_discount_percent: Optional[Union[str, float, int]] = None
    loyalty_counted: Optional[bool] = None
    loyalty_id: Optional[int] = None
    loyalty_snapshot: Optional[Any] = None
    external_status: Optional[str] = None
    external_payment_method: Optional[str] = None

    # Nested relations
    user: Optional[OrderUser] = None
    client: Optional[Dict[str, Any]] = None
    cashier: Optional[OrderUser] = None
    courier: Optional[OrderUser] = None
    table: Optional[OrderTable] = None
    info: Optional[OrderDeliveryInfo] = None
    goods: List[OrderGood] = Field(default_factory=list)
    goods_with_set: List[OrderGood] = Field(default_factory=list)
    transactions: List[OrderTransaction] = Field(default_factory=list)
    removed_goods: List[Dict[str, Any]] = Field(default_factory=list)

    @property
    def total_price_float(self) -> float:
        """Parse total price as float."""
        try:
            return float(self.price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def goods_price_float(self) -> float:
        """Parse goods price as float."""
        try:
            return float(self.goods_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def tip_price_float(self) -> float:
        """Parse tip price as float."""
        try:
            return float(self.tip_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def delivery_price_float(self) -> float:
        """Parse delivery price as float."""
        try:
            return float(self.delivery_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def discount_price_float(self) -> float:
        """Parse discount price as float."""
        try:
            return float(self.discount_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def order_type_label(self) -> str:
        """Human-readable order type."""
        if self.type is None:
            return "Unknown"
        mapping: Dict[int, str] = {
            OrderType.DINE_IN.value: "Dine-in",
            OrderType.TAKEAWAY.value: "Takeaway",
            OrderType.DELIVERY.value: "Delivery",
        }
        return mapping.get(self.type, f"Type {self.type}")


class OrdersReportResponse(PaginatedResponse[Order]):
    """Paginated response for orders report endpoint."""
    pass


class TableTransaction(BaseSchema):
    """Payment transaction details on a closed table."""

    payment_type_id: Optional[int] = None
    name: Optional[str] = None
    sum: Optional[Union[float, int, str]] = None

    @property
    def numeric_sum(self) -> float:
        """Parse sum as float safely."""
        try:
            return float(self.sum or 0)
        except (ValueError, TypeError):
            return 0.0


class OrderOnTable(BaseSchema):
    """Aggregated sales and closure record for a specific table."""

    table_id: Optional[int] = None
    organization_id: Optional[int] = None
    number: Optional[Union[int, str]] = None
    place: Optional[str] = None
    closed_date: Optional[Union[int, str]] = None
    price: Optional[Union[str, float, int]] = None
    goods_price: Optional[Union[str, float, int]] = None
    tip_price: Optional[Union[str, float, int]] = None
    discount_price: Optional[Union[str, float, int]] = None
    loyalty_discount_price: Optional[Union[str, float, int]] = None
    place_price: Optional[Union[str, float, int]] = None
    transactions_on_table: List[TableTransaction] = Field(default_factory=list)

    @property
    def total_price_float(self) -> float:
        """Parse total price as float."""
        try:
            return float(self.price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def goods_price_float(self) -> float:
        """Parse goods price as float."""
        try:
            return float(self.goods_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def tip_price_float(self) -> float:
        """Parse tip price as float."""
        try:
            return float(self.tip_price or 0)
        except (ValueError, TypeError):
            return 0.0

    @property
    def discount_price_float(self) -> float:
        """Parse discount price as float."""
        try:
            return float(self.discount_price or 0)
        except (ValueError, TypeError):
            return 0.0


class OrdersOnTableReportResponse(PaginatedResponse[OrderOnTable]):
    """Paginated response for orders-on-table report endpoint."""
    pass

