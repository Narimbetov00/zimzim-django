"""Exported schemas for ZimZim API."""

from zimzim_django.schemas.auth import (
    AuthTokenSuccess,
    SignInRequest,
    SignInResponse,
)
from zimzim_django.schemas.common import (
    APIResponseEnvelope,
    BaseSchema,
)
from zimzim_django.schemas.dashboard import (
    DailySaleItem,
    SalesByDayResponse,
)
from zimzim_django.schemas.reports import (
    CourierDetailResponse,
    CourierReportResponse,
    CourierSummary,
    WaiterDetailResponse,
    WaiterReportResponse,
    WaiterSummary,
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
    Storage,
    User,
    UserFile,
    UserListResponse,
    UserPaginationMeta,
    UserRole,
)

__all__ = [
    "APIResponseEnvelope",
    "AuthTokenSuccess",
    "BaseSchema",
    "CourierDetailResponse",
    "CourierReportResponse",
    "CourierSummary",
    "DailySaleItem",
    "DebtorCreditor",
    "DebtorCreditorAmount",
    "MainStatisticsResponse",
    "Organization",
    "SalesByDayResponse",
    "SalesDetailResponse",
    "SignInRequest",
    "SignInResponse",
    "StatisticsPercentage",
    "StatisticsPeriodMetrics",
    "Storage",
    "User",
    "UserFile",
    "UserListResponse",
    "UserPaginationMeta",
    "UserRole",
    "WaiterDetailResponse",
    "WaiterReportResponse",
    "WaiterSummary",
]
