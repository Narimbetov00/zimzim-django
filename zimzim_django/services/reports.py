"""Report service implementations for couriers and waiters."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, Optional, Union

from zimzim_django.schemas.reports import (
    CourierDetailResponse,
    CourierReportResponse,
    WaiterDetailResponse,
    WaiterReportResponse,
)
from zimzim_django.services.base import BaseAsyncService, BaseService


class ReportService(BaseService):
    """Synchronous reports service."""

    COURIER_ENDPOINT = "api/v1/app/reports/courier"
    WAITER_ENDPOINT = "api/v1/app/reports/waiter"

    def get_courier_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[CourierReportResponse, Dict[str, Any]]:
        """Retrieve aggregated courier performance report for date range."""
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
            path=self.COURIER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return CourierReportResponse.model_validate(data)
        elif isinstance(data, list):
            return CourierReportResponse(data=data, start_at=start_ts, end_at=end_ts)
        return CourierReportResponse()

    def get_courier_detail(
        self,
        user_id: int,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[CourierDetailResponse, Dict[str, Any]]:
        """Retrieve detailed delivery orders breakdown for a specific courier."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "user_id": user_id,
            "start_at": start_ts,
            "end_at": end_ts,
            "detail": 1,
            "_l": lang,
            "_f": format_type,
        }
        data = self.transport.request(
            method="GET",
            path=self.COURIER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return CourierDetailResponse.model_validate(data)
        elif isinstance(data, list):
            return CourierDetailResponse(orders=data, user_id=user_id, start_at=start_ts, end_at=end_ts)
        return CourierDetailResponse()

    def get_waiter_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[WaiterReportResponse, Dict[str, Any]]:
        """Retrieve aggregated waiter performance report for date range."""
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
            path=self.WAITER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return WaiterReportResponse.model_validate(data)
        elif isinstance(data, list):
            return WaiterReportResponse(data=data, start_at=start_ts, end_at=end_ts)
        return WaiterReportResponse()

    def get_waiter_detail(
        self,
        user_id: int,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[WaiterDetailResponse, Dict[str, Any]]:
        """Retrieve detailed orders breakdown for a specific waiter."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "user_id": user_id,
            "start_at": start_ts,
            "end_at": end_ts,
            "detail": 1,
            "_l": lang,
            "_f": format_type,
        }
        data = self.transport.request(
            method="GET",
            path=self.WAITER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return WaiterDetailResponse.model_validate(data)
        elif isinstance(data, list):
            return WaiterDetailResponse(orders=data, user_id=user_id, start_at=start_ts, end_at=end_ts)
        return WaiterDetailResponse()


class AsyncReportService(BaseAsyncService):
    """Asynchronous reports service."""

    COURIER_ENDPOINT = "api/v1/app/reports/courier"
    WAITER_ENDPOINT = "api/v1/app/reports/waiter"

    async def get_courier_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[CourierReportResponse, Dict[str, Any]]:
        """Retrieve aggregated courier performance report asynchronously."""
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
            path=self.COURIER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return CourierReportResponse.model_validate(data)
        elif isinstance(data, list):
            return CourierReportResponse(data=data, start_at=start_ts, end_at=end_ts)
        return CourierReportResponse()

    async def get_courier_detail(
        self,
        user_id: int,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[CourierDetailResponse, Dict[str, Any]]:
        """Retrieve detailed delivery orders breakdown for a specific courier asynchronously."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "user_id": user_id,
            "start_at": start_ts,
            "end_at": end_ts,
            "detail": 1,
            "_l": lang,
            "_f": format_type,
        }
        data = await self.transport.request(
            method="GET",
            path=self.COURIER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return CourierDetailResponse.model_validate(data)
        elif isinstance(data, list):
            return CourierDetailResponse(orders=data, user_id=user_id, start_at=start_ts, end_at=end_ts)
        return CourierDetailResponse()

    async def get_waiter_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[WaiterReportResponse, Dict[str, Any]]:
        """Retrieve aggregated waiter performance report asynchronously."""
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
            path=self.WAITER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return WaiterReportResponse.model_validate(data)
        elif isinstance(data, list):
            return WaiterReportResponse(data=data, start_at=start_ts, end_at=end_ts)
        return WaiterReportResponse()

    async def get_waiter_detail(
        self,
        user_id: int,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[WaiterDetailResponse, Dict[str, Any]]:
        """Retrieve detailed orders breakdown for a specific waiter asynchronously."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "user_id": user_id,
            "start_at": start_ts,
            "end_at": end_ts,
            "detail": 1,
            "_l": lang,
            "_f": format_type,
        }
        data = await self.transport.request(
            method="GET",
            path=self.WAITER_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return WaiterDetailResponse.model_validate(data)
        elif isinstance(data, list):
            return WaiterDetailResponse(orders=data, user_id=user_id, start_at=start_ts, end_at=end_ts)
        return WaiterDetailResponse()
