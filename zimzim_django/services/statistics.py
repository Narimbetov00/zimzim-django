"""Statistics service implementations."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, Optional, Union

from zimzim_django.schemas.statistics import (
    MainStatisticsResponse,
    SalesDetailResponse,
    StatisticsDetailKey,
)
from zimzim_django.services.base import BaseAsyncService, BaseService


class StatisticsService(BaseService):
    """Synchronous business statistics service."""

    MAIN_ENDPOINT = "api/v1/app/statistics/main"
    DETAIL_ENDPOINT = "api/v1/app/statistics/detail"

    def get_main_statistics(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> MainStatisticsResponse:
        """Retrieve main business performance statistics for a date period."""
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
            path=self.MAIN_ENDPOINT,
            params=params,
        )

        if raw:
            return data  # type: ignore

        if isinstance(data, dict):
            return MainStatisticsResponse.model_validate(data)
        return MainStatisticsResponse()

    def get_detail_statistics(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        key: Union[StatisticsDetailKey, str] = StatisticsDetailKey.SALES,
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Retrieve granular statistics breakdown for a specific key.

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param key: Registered StatisticsDetailKey enum or custom string key (e.g. 'salesDetail', 'cashboxesDetail').
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Format type (_f parameter, default: 'json').
        :return: Dictionary containing detail data.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        key_str = key.value if hasattr(key, "value") else str(key)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "key": key_str,
            "_l": lang,
            "_f": format_type,
        }

        data = self.transport.request(
            method="GET",
            path=self.DETAIL_ENDPOINT,
            params=params,
        )
        return data if isinstance(data, dict) else {}

    def get_sales_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> SalesDetailResponse:
        """Retrieve detailed payment method breakdown (Cash, Uzum, Yandex, Uzcard, Humo, Click)."""
        raw_dict = self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.SALES,
            lang=lang,
            format_type=format_type,
        )

        if raw:
            return raw_dict  # type: ignore

        res = SalesDetailResponse.model_validate(raw_dict)
        res.raw_details = raw_dict
        return res

    def get_orders_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve detailed orders breakdown (ordersDetail)."""
        return self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.ORDERS,
            lang=lang,
            format_type=format_type,
        )

    def get_cashboxes_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve cashboxes detail breakdown (cashboxesDetail)."""
        return self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.CASHBOXES,
            lang=lang,
            format_type=format_type,
        )

    def get_input_transactions_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve input transactions detail (inputTransactionsDetail)."""
        return self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.INPUT_TRANSACTIONS,
            lang=lang,
            format_type=format_type,
        )

    def get_output_transactions_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve output transactions detail (outputTransactionsDetail)."""
        return self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.OUTPUT_TRANSACTIONS,
            lang=lang,
            format_type=format_type,
        )

    def get_bank_history_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve bank transaction history detail (bankHistoryDetail)."""
        return self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.BANK_HISTORY,
            lang=lang,
            format_type=format_type,
        )


class AsyncStatisticsService(BaseAsyncService):
    """Asynchronous business statistics service."""

    MAIN_ENDPOINT = "api/v1/app/statistics/main"
    DETAIL_ENDPOINT = "api/v1/app/statistics/detail"

    async def get_main_statistics(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> MainStatisticsResponse:
        """Retrieve main business performance statistics asynchronously."""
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
            path=self.MAIN_ENDPOINT,
            params=params,
        )

        if raw:
            return data  # type: ignore

        if isinstance(data, dict):
            return MainStatisticsResponse.model_validate(data)
        return MainStatisticsResponse()

    async def get_detail_statistics(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        key: Union[StatisticsDetailKey, str] = StatisticsDetailKey.SALES,
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Retrieve granular statistics breakdown asynchronously."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        key_str = key.value if hasattr(key, "value") else str(key)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "key": key_str,
            "_l": lang,
            "_f": format_type,
        }

        data = await self.transport.request(
            method="GET",
            path=self.DETAIL_ENDPOINT,
            params=params,
        )
        return data if isinstance(data, dict) else {}

    async def get_sales_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> SalesDetailResponse:
        """Retrieve detailed payment method breakdown asynchronously."""
        raw_dict = await self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.SALES,
            lang=lang,
            format_type=format_type,
        )

        if raw:
            return raw_dict  # type: ignore

        res = SalesDetailResponse.model_validate(raw_dict)
        res.raw_details = raw_dict
        return res

    async def get_orders_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve detailed orders breakdown asynchronously."""
        return await self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.ORDERS,
            lang=lang,
            format_type=format_type,
        )

    async def get_cashboxes_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve cashboxes detail breakdown asynchronously."""
        return await self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.CASHBOXES,
            lang=lang,
            format_type=format_type,
        )

    async def get_input_transactions_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve input transactions detail asynchronously."""
        return await self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.INPUT_TRANSACTIONS,
            lang=lang,
            format_type=format_type,
        )

    async def get_output_transactions_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve output transactions detail asynchronously."""
        return await self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.OUTPUT_TRANSACTIONS,
            lang=lang,
            format_type=format_type,
        )

    async def get_bank_history_detail(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        lang: str = "en",
        format_type: str = "json",
    ) -> Dict[str, Any]:
        """Shortcut to retrieve bank transaction history detail asynchronously."""
        return await self.get_detail_statistics(
            start_at=start_at,
            end_at=end_at,
            key=StatisticsDetailKey.BANK_HISTORY,
            lang=lang,
            format_type=format_type,
        )
