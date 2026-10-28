"""Unified ZimZim API clients (Synchronous and Asynchronous)."""

from __future__ import annotations

import types
from typing import Any, Self

import httpx

from zimzim_django.services.auth import AsyncAuthService, AuthService
from zimzim_django.services.categories import AsyncCategoryService, CategoryService
from zimzim_django.services.dashboard import AsyncDashboardService, DashboardService
from zimzim_django.services.dishes import AsyncDishService, DishService
from zimzim_django.services.places import AsyncPlaceService, PlaceService
from zimzim_django.services.products import AsyncProductService, ProductService
from zimzim_django.services.reports import AsyncReportService, ReportService
from zimzim_django.services.statistics import AsyncStatisticsService, StatisticsService
from zimzim_django.services.users import AsyncUserService, UserService
from zimzim_django.transport.async_transport import AsyncTransport
from zimzim_django.transport.sync_transport import SyncTransport


class ZimZimClient:
    """Enterprise-grade synchronous client for the ZimZim API.

    Usage:
        client = ZimZimClient(
            base_url="https://api-kafe.zim-zim.uz",
            phone="998912553205",
            password="secret_password",
        )
        # or relying on Django settings / environment variables:
        client = ZimZimClient()

        # Call services:
        users = client.users.get_users()
        cashiers = client.users.get_cashiers()
        kitcheners = client.users.get_kitcheners()
        places = client.places.get_places()
        categories = client.categories.get_categories(category_type=5)
        dishes = client.dishes.get_dishes()
        products = client.products.get_products(product_type=4)
        z_report = client.reports.get_z_report_by_cashier(cashier_ids=42129, start_at=..., end_at=...)
        sales = client.dashboard.get_sales_by_day(start_at=..., end_at=...)
        stats = client.statistics.get_main_statistics(start_at=..., end_at=...)
        payments = client.statistics.get_sales_detail(start_at=..., end_at=...)
    """

    def __init__(
        self,
        base_url: str | None = None,
        phone: str | None = None,
        password: str | None = None,
        token: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        self.transport = SyncTransport(
            base_url=base_url,
            phone=phone,
            password=password,
            token=token,
            timeout=timeout,
            max_retries=max_retries,
            client=http_client,
        )

        # Attach domain services
        self.auth = AuthService(self.transport)
        self.users = UserService(self.transport)
        self.places = PlaceService(self.transport)
        self.categories = CategoryService(self.transport)
        self.dishes = DishService(self.transport)
        self.products = ProductService(self.transport)
        self.reports = ReportService(self.transport)
        self.dashboard = DashboardService(self.transport)
        self.statistics = StatisticsService(self.transport)

    def authenticate(self) -> str:
        """Explicitly authenticate and refresh internal token."""
        return self.transport.authenticate()

    def get_token(self) -> str:
        """Get currently active or cached token."""
        return self.transport.get_token()

    @property
    def token(self) -> str:
        """Get currently active or cached token."""
        return self.transport.get_token()

    def close(self) -> None:
        """Release underlying HTTP client connections."""
        self.transport.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: types.TracebackType | None,
    ) -> None:
        self.close()


class AsyncZimZimClient:
    """Enterprise-grade asynchronous client for the ZimZim API.

    Usage:
        async with AsyncZimZimClient() as client:
            users = await client.users.get_users()
            kitcheners = await client.users.get_kitcheners()
            places = await client.places.get_places()
            categories = await client.categories.get_categories()
            dishes = await client.dishes.get_dishes()
            products = await client.products.get_products()
            z_report = await client.reports.get_z_report_by_cashier(cashier_ids=42129, start_at=..., end_at=...)
            reports = await client.reports.get_courier_report(start_at=..., end_at=...)
            stats = await client.statistics.get_main_statistics(start_at=..., end_at=...)
    """

    def __init__(
        self,
        base_url: str | None = None,
        phone: str | None = None,
        password: str | None = None,
        token: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self.transport = AsyncTransport(
            base_url=base_url,
            phone=phone,
            password=password,
            token=token,
            timeout=timeout,
            max_retries=max_retries,
            client=http_client,
        )

        # Attach domain services
        self.auth = AsyncAuthService(self.transport)
        self.users = AsyncUserService(self.transport)
        self.places = AsyncPlaceService(self.transport)
        self.categories = AsyncCategoryService(self.transport)
        self.dishes = AsyncDishService(self.transport)
        self.products = AsyncProductService(self.transport)
        self.reports = AsyncReportService(self.transport)
        self.dashboard = AsyncDashboardService(self.transport)
        self.statistics = AsyncStatisticsService(self.transport)

    async def authenticate(self) -> str:
        """Explicitly authenticate and refresh internal token asynchronously."""
        return await self.transport.authenticate()

    async def get_token(self) -> str:
        """Get currently active or cached token asynchronously."""
        return await self.transport.get_token()

    async def close(self) -> None:
        """Release underlying HTTP client connections asynchronously."""
        await self.transport.close()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: types.TracebackType | None,
    ) -> None:
        await self.close()
