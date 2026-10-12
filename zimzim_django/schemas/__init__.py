"""Exported schemas for ZimZim API."""

from zimzim_django.schemas.auth import (
    AuthTokenSuccess,
    SignInRequest,
    SignInResponse,
)
from zimzim_django.schemas.categories import (
    Category,
    CategoryListResponse,
)
from zimzim_django.schemas.common import (
    APIResponseEnvelope,
    BaseSchema,
    PaginatedResponse,
    PaginationLink,
)
from zimzim_django.schemas.dashboard import (
    DailySaleItem,
    SalesByDayResponse,
)
from zimzim_django.schemas.orders import (
    Order,
    OrderDeliveryInfo,
    OrderDish,
    OrderDishUnit,
    OrderGood,
    OrderOnTable,
    OrdersOnTableReportResponse,
    OrdersReportResponse,
    OrderTable,
    OrderTransaction,
    OrderUser,
    PaymentType,
    TableTransaction,
)
from zimzim_django.schemas.places import (
    Place,
    PlaceListResponse,
)
from zimzim_django.schemas.reports import (
    CourierDetailResponse,
    CourierReportResponse,
    CourierSummary,
    WaiterDetailResponse,
    WaiterReportResponse,
    WaiterSummary,
    ZReportResponse,
)
from zimzim_django.schemas.statistics import (
    DebtorCreditor,
    DebtorCreditorAmount,
    MainStatisticsResponse,
    SalesDetailResponse,
    StatisticsPercentage,
    StatisticsPeriodMetrics,
)
from zimzim_django.schemas.users import (
    Organization,
    RolePermission,
    Storage,
    User,
    UserAllListResponse,
    UserFile,
    UserListResponse,
    UserPaginationMeta,
    UserRole,
)

__all__ = [
    "APIResponseEnvelope",
    "AuthTokenSuccess",
    "BaseSchema",
    "Category",
    "CategoryListResponse",
    "CourierDetailResponse",
    "CourierReportResponse",
    "CourierSummary",
    "DailySaleItem",
    "DebtorCreditor",
    "DebtorCreditorAmount",
    "MainStatisticsResponse",
    "Order",
    "OrderDeliveryInfo",
    "OrderDish",
    "OrderDishUnit",
    "OrderGood",
    "OrderOnTable",
    "OrdersOnTableReportResponse",
    "OrdersReportResponse",
    "OrderTable",
    "OrderTransaction",
    "OrderUser",
    "Organization",
    "PaginatedResponse",
    "PaginationLink",
    "PaymentType",
    "Place",
    "PlaceListResponse",
    "RolePermission",
    "SalesByDayResponse",
    "SalesDetailResponse",
    "SignInRequest",
    "SignInResponse",
    "StatisticsPercentage",
    "StatisticsPeriodMetrics",
    "Storage",
    "TableTransaction",
    "User",
    "UserAllListResponse",
    "UserFile",
    "UserListResponse",
    "UserPaginationMeta",
    "UserRole",
    "WaiterDetailResponse",
    "WaiterReportResponse",
    "WaiterSummary",
    "ZReportResponse",
]
