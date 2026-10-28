"""Exported services for ZimZim API."""

from zimzim_django.services.auth import AsyncAuthService, AuthService
from zimzim_django.services.base import BaseAsyncService, BaseService
from zimzim_django.services.categories import AsyncCategoryService, CategoryService
from zimzim_django.services.dashboard import AsyncDashboardService, DashboardService
from zimzim_django.services.dishes import AsyncDishService, DishService
from zimzim_django.services.places import AsyncPlaceService, PlaceService
from zimzim_django.services.products import AsyncProductService, ProductService
from zimzim_django.services.reports import AsyncReportService, ReportService
from zimzim_django.services.statistics import AsyncStatisticsService, StatisticsService
from zimzim_django.services.users import AsyncUserService, UserService

__all__ = [
    "AsyncAuthService",
    "AsyncCategoryService",
    "AsyncDashboardService",
    "AsyncDishService",
    "AsyncPlaceService",
    "AsyncProductService",
    "AsyncReportService",
    "AsyncStatisticsService",
    "AsyncUserService",
    "AuthService",
    "BaseAsyncService",
    "BaseService",
    "CategoryService",
    "DashboardService",
    "DishService",
    "PlaceService",
    "ProductService",
    "ReportService",
    "StatisticsService",
    "UserService",
]
