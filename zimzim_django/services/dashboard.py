"""Dashboard service implementations."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List, Union

from zimzim_django.schemas.dashboard import DailySaleItem, SalesByDayResponse
from zimzim_django.services.base import BaseAsyncService, BaseService


class DashboardService(BaseService):
    """Synchronous dashboard metrics service."""

    SALES_BY_DAY_ENDPOINT = "api/v1/app/dashboard/sales-by-day"

    def get_sales_by_day(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> SalesByDayResponse:
        """Retrieve daily sales breakdown between start_at and end_at."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "_l": lang,
            "_f": format_type,
        }

        data = self.transport.request(
            method="GET",
            path=self.SALES_BY_DAY_ENDPOINT,
            params=params,
        )

        if raw:
            return data  # type: ignore

        if isinstance(data, list):
            items = [DailySaleItem.model_validate(item) for item in data]
            return SalesByDayResponse(items=items)
        elif isinstance(data, dict):
            # If wrapped in "data" or items
            items_raw = data.get("data") or data.get("items") or []
            if isinstance(items_raw, list):
                return SalesByDayResponse(items=[DailySaleItem.model_validate(i) for i in items_raw])
            return SalesByDayResponse.model_validate(data)

        return SalesByDayResponse()


class AsyncDashboardService(BaseAsyncService):
    """Asynchronous dashboard metrics service."""

    SALES_BY_DAY_ENDPOINT = "api/v1/app/dashboard/sales-by-day"

    async def get_sales_by_day(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> SalesByDayResponse:
        """Retrieve daily sales breakdown asynchronously."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "_l": lang,
            "_f": format_type,
        }

        data = await self.transport.request(
            method="GET",
            path=self.SALES_BY_DAY_ENDPOINT,
            params=params,
        )

        if raw:
            return data  # type: ignore

        if isinstance(data, list):
            items = [DailySaleItem.model_validate(item) for item in data]
            return SalesByDayResponse(items=items)
        elif isinstance(data, dict):
            items_raw = data.get("data") or data.get("items") or []
            if isinstance(items_raw, list):
                return SalesByDayResponse(items=[DailySaleItem.model_validate(i) for i in items_raw])
            return SalesByDayResponse.model_validate(data)

        return SalesByDayResponse()
