"""Report service implementations for couriers and waiters."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List, Optional, Union

from zimzim_django.schemas.orders import (
    OrdersOnTableReportResponse,
    OrdersReportResponse,
    OrderType,
)
from zimzim_django.schemas.reports import (
    CourierDetailResponse,
    CourierReportResponse,
    DishesReportItem,
    DishesReportResponse,
    WaiterDetailResponse,
    WaiterReportResponse,
    ZReportResponse,
)
from zimzim_django.services.base import BaseAsyncService, BaseService


class ReportService(BaseService):
    """Synchronous reports service."""

    COURIER_ENDPOINT = "api/v1/app/reports/courier"
    WAITER_ENDPOINT = "api/v1/app/reports/waiter"
    Z_REPORT_ENDPOINT = "api/v1/app/reports/z-report"
    ORDERS_ENDPOINT = "api/v1/app/reports/orders"
    ORDERS_ON_TABLE_ENDPOINT = "api/v1/app/reports/orders-on-table"
    DISHES_REPORT_ENDPOINT = "api/v1/app/reports/dishes"

    @staticmethod
    def _format_id_param(ids: Optional[Union[int, str, List[Union[int, str]]]]) -> Optional[str]:
        if ids is None:
            return None
        if isinstance(ids, list):
            return ",".join(str(i) for i in ids)
        return str(ids)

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

    def get_z_report(
        self,
        by: str,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        cashier_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        waiter_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        waiter_percent: Optional[Union[int, float]] = None,
        kitchener_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        place_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        menu_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[ZReportResponse, str]:
        """Retrieve printable Z-Report receipt HTML for cashiers, waiters, kitcheners, places, or menu."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "by": by,
            "start_at": start_ts,
            "end_at": end_ts,
            "_l": lang,
            "_f": format_type,
        }
        if cashier_ids is not None:
            params["cashier_ids"] = self._format_id_param(cashier_ids)
        if waiter_ids is not None:
            params["waiter_ids"] = self._format_id_param(waiter_ids)
        if waiter_percent is not None:
            params["waiter_percent"] = waiter_percent
        if kitchener_ids is not None:
            params["kitchener_ids"] = self._format_id_param(kitchener_ids)
        if place_ids is not None:
            params["place_ids"] = self._format_id_param(place_ids)
        if menu_ids is not None:
            params["menu_ids"] = self._format_id_param(menu_ids)
        if extra_params:
            params.update(extra_params)

        content = self.transport.request(
            method="GET",
            path=self.Z_REPORT_ENDPOINT,
            params=params,
            return_text=True,
        )

        if raw:
            return content

        target_ids = (
            cashier_ids or waiter_ids or kitchener_ids or place_ids or menu_ids
        )
        return ZReportResponse(
            html=str(content),
            by=by,
            start_at=start_ts,
            end_at=end_ts,
            target_ids=target_ids,
        )

    def get_z_report_by_cashier(
        self,
        cashier_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific cashier(s)."""
        return self.get_z_report(by="cashier", cashier_ids=cashier_ids, start_at=start_at, end_at=end_at, **kwargs)

    def get_z_report_by_waiter(
        self,
        waiter_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        waiter_percent: Optional[Union[int, float]] = 1,
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific waiter(s)."""
        return self.get_z_report(
            by="waiter",
            waiter_ids=waiter_ids,
            waiter_percent=waiter_percent,
            start_at=start_at,
            end_at=end_at,
            **kwargs,
        )

    def get_z_report_by_kitchener(
        self,
        kitchener_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific kitchener(s) / chef(s)."""
        return self.get_z_report(by="kitchener", kitchener_ids=kitchener_ids, start_at=start_at, end_at=end_at, **kwargs)

    def get_z_report_by_place(
        self,
        place_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific place(s) / dining area(s)."""
        return self.get_z_report(by="place", place_ids=place_ids, start_at=start_at, end_at=end_at, **kwargs)

    def get_z_report_by_menu(
        self,
        menu_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific menu category(ies)."""
        return self.get_z_report(by="menu", menu_ids=menu_ids, start_at=start_at, end_at=end_at, **kwargs)

    def get_orders_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        include: Optional[Union[str, List[str]]] = "goods,goods.dish.category,cashier,courier,info,transactions.paymentType,user,client,table.place",
        per_page: int = 20,
        page: int = 1,
        sort: str = "-id",
        status: Optional[Union[int, str]] = None,
        order_type: Optional[Union[OrderType, int, str]] = None,
        user_id: Optional[Union[int, str]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[OrdersReportResponse, Dict[str, Any]]:
        """Retrieve paginated orders report with goods, dishes, table, cashier and courier details.

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param include: Relation inclusion string or list of relations (e.g. goods, table.place).
        :param per_page: Number of orders per page (default: 20).
        :param page: Page number (default: 1).
        :param sort: Sorting order (default: '-id').
        :param status: Filter by order status.
        :param order_type: Filter by order type (OrderType enum, or 1=dine-in, 2=takeaway, 3=delivery).
        :param user_id: Filter by waiter/user ID.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param extra_params: Additional custom query parameters.
        :param raw: If True, returns raw dict/list response.
        :return: OrdersReportResponse instance or raw dictionary.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "per_page": per_page,
            "page": page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if include:
            if isinstance(include, list):
                params["include"] = ",".join(include)
            else:
                params["include"] = include
        if status is not None:
            params["status"] = status
        if order_type is not None:
            type_val = order_type.value if hasattr(order_type, "value") else order_type
            params["filter[type]"] = type_val
        if user_id is not None:
            params["filter[user_id]"] = user_id
        if extra_params:
            params.update(extra_params)

        data = self.transport.request(
            method="GET",
            path=self.ORDERS_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return OrdersReportResponse.model_validate(data)
        elif isinstance(data, list):
            return OrdersReportResponse(data=data)
        return OrdersReportResponse()

    def get_orders_on_table_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        per_page: int = 20,
        page: int = 1,
        sort: str = "-closed_date",
        table_id: Optional[Union[int, str]] = None,
        place_id: Optional[Union[int, str]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[OrdersOnTableReportResponse, Dict[str, Any]]:
        """Retrieve paginated orders-on-table report (table closures and sales).

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param per_page: Number of items per page (default: 20).
        :param page: Page number (default: 1).
        :param sort: Sorting order (default: '-closed_date').
        :param table_id: Filter by table ID.
        :param place_id: Filter by place/hall ID.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param extra_params: Additional custom query parameters.
        :param raw: If True, returns raw dict/list response.
        :return: OrdersOnTableReportResponse instance or raw dictionary.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "per_page": per_page,
            "page": page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if table_id is not None:
            params["table_id"] = table_id
        if place_id is not None:
            params["place_id"] = place_id
        if extra_params:
            params.update(extra_params)

        data = self.transport.request(
            method="GET",
            path=self.ORDERS_ON_TABLE_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return OrdersOnTableReportResponse.model_validate(data)
        elif isinstance(data, list):
            return OrdersOnTableReportResponse(data=data)
        return OrdersOnTableReportResponse()

    def get_dishes_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        category: Optional[str] = None,
        status: Optional[Union[int, str]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[DishesReportResponse, List[Dict[str, Any]]]:
        """Retrieve aggregated dishes sales report for a specified date range.

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param category: Optional filter by category name (client-side substring match).
        :param status: Optional filter by dish status (e.g. 1, 20).
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param extra_params: Additional query parameters.
        :param raw: If True, returns raw list/dict response.
        :return: DishesReportResponse instance containing items and summary totals.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "_l": lang,
            "_f": format_type,
        }
        if extra_params:
            params.update(extra_params)

        data = self.transport.request(
            method="GET",
            path=self.DISHES_REPORT_ENDPOINT,
            params=params,
        )
        if raw:
            return data

        items_list: List[DishesReportItem] = []
        if isinstance(data, list):
            for raw_item in data:
                if isinstance(raw_item, dict):
                    if category and raw_item.get("category"):
                        if category.strip().lower() not in str(raw_item.get("category", "")).lower():
                            continue
                    if status is not None and raw_item.get("status") is not None:
                        if str(raw_item.get("status")) != str(status):
                            continue
                    items_list.append(DishesReportItem.model_validate(raw_item))
        elif isinstance(data, dict):
            inner_data = data.get("data", [])
            if isinstance(inner_data, list):
                for raw_item in inner_data:
                    if isinstance(raw_item, dict):
                        items_list.append(DishesReportItem.model_validate(raw_item))

        return DishesReportResponse(
            items=items_list,
            start_at=start_ts,
            end_at=end_ts,
        )


class AsyncReportService(BaseAsyncService):
    """Asynchronous reports service."""

    COURIER_ENDPOINT = "api/v1/app/reports/courier"
    WAITER_ENDPOINT = "api/v1/app/reports/waiter"
    Z_REPORT_ENDPOINT = "api/v1/app/reports/z-report"
    ORDERS_ENDPOINT = "api/v1/app/reports/orders"
    ORDERS_ON_TABLE_ENDPOINT = "api/v1/app/reports/orders-on-table"
    DISHES_REPORT_ENDPOINT = "api/v1/app/reports/dishes"

    @staticmethod
    def _format_id_param(ids: Optional[Union[int, str, List[Union[int, str]]]]) -> Optional[str]:
        if ids is None:
            return None
        if isinstance(ids, list):
            return ",".join(str(i) for i in ids)
        return str(ids)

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

    async def get_z_report(
        self,
        by: str,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        cashier_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        waiter_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        waiter_percent: Optional[Union[int, float]] = None,
        kitchener_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        place_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        menu_ids: Optional[Union[int, str, List[Union[int, str]]]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[ZReportResponse, str]:
        """Retrieve printable Z-Report receipt HTML asynchronously."""
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "by": by,
            "start_at": start_ts,
            "end_at": end_ts,
            "_l": lang,
            "_f": format_type,
        }
        if cashier_ids is not None:
            params["cashier_ids"] = self._format_id_param(cashier_ids)
        if waiter_ids is not None:
            params["waiter_ids"] = self._format_id_param(waiter_ids)
        if waiter_percent is not None:
            params["waiter_percent"] = waiter_percent
        if kitchener_ids is not None:
            params["kitchener_ids"] = self._format_id_param(kitchener_ids)
        if place_ids is not None:
            params["place_ids"] = self._format_id_param(place_ids)
        if menu_ids is not None:
            params["menu_ids"] = self._format_id_param(menu_ids)
        if extra_params:
            params.update(extra_params)

        content = await self.transport.request(
            method="GET",
            path=self.Z_REPORT_ENDPOINT,
            params=params,
            return_text=True,
        )

        if raw:
            return content

        target_ids = (
            cashier_ids or waiter_ids or kitchener_ids or place_ids or menu_ids
        )
        return ZReportResponse(
            html=str(content),
            by=by,
            start_at=start_ts,
            end_at=end_ts,
            target_ids=target_ids,
        )

    async def get_z_report_by_cashier(
        self,
        cashier_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific cashier(s) asynchronously."""
        return await self.get_z_report(by="cashier", cashier_ids=cashier_ids, start_at=start_at, end_at=end_at, **kwargs)

    async def get_z_report_by_waiter(
        self,
        waiter_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        waiter_percent: Optional[Union[int, float]] = 1,
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific waiter(s) asynchronously."""
        return await self.get_z_report(
            by="waiter",
            waiter_ids=waiter_ids,
            waiter_percent=waiter_percent,
            start_at=start_at,
            end_at=end_at,
            **kwargs,
        )

    async def get_z_report_by_kitchener(
        self,
        kitchener_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific kitchener(s) / chef(s) asynchronously."""
        return await self.get_z_report(by="kitchener", kitchener_ids=kitchener_ids, start_at=start_at, end_at=end_at, **kwargs)

    async def get_z_report_by_place(
        self,
        place_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific place(s) / dining area(s) asynchronously."""
        return await self.get_z_report(by="place", place_ids=place_ids, start_at=start_at, end_at=end_at, **kwargs)

    async def get_z_report_by_menu(
        self,
        menu_ids: Union[int, str, List[Union[int, str]]],
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        **kwargs: Any,
    ) -> Union[ZReportResponse, str]:
        """Retrieve Z-Report for specific menu category(ies) asynchronously."""
        return await self.get_z_report(by="menu", menu_ids=menu_ids, start_at=start_at, end_at=end_at, **kwargs)

    async def get_orders_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        include: Optional[Union[str, List[str]]] = "goods,goods.dish.category,cashier,courier,info,transactions.paymentType,user,client,table.place",
        per_page: int = 20,
        page: int = 1,
        sort: str = "-id",
        status: Optional[Union[int, str]] = None,
        order_type: Optional[Union[OrderType, int, str]] = None,
        user_id: Optional[Union[int, str]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[OrdersReportResponse, Dict[str, Any]]:
        """Retrieve paginated orders report asynchronously.

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param include: Relation inclusion string or list of relations (e.g. goods, table.place).
        :param per_page: Number of orders per page (default: 20).
        :param page: Page number (default: 1).
        :param sort: Sorting order (default: '-id').
        :param status: Filter by order status.
        :param order_type: Filter by order type (OrderType enum, or 1=dine-in, 2=takeaway, 3=delivery).
        :param user_id: Filter by waiter/user ID.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param extra_params: Additional custom query parameters.
        :param raw: If True, returns raw dict/list response.
        :return: OrdersReportResponse instance or raw dictionary.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "per_page": per_page,
            "page": page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if include:
            if isinstance(include, list):
                params["include"] = ",".join(include)
            else:
                params["include"] = include
        if status is not None:
            params["status"] = status
        if order_type is not None:
            type_val = order_type.value if hasattr(order_type, "value") else order_type
            params["filter[type]"] = type_val
        if user_id is not None:
            params["filter[user_id]"] = user_id
        if extra_params:
            params.update(extra_params)

        data = await self.transport.request(
            method="GET",
            path=self.ORDERS_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return OrdersReportResponse.model_validate(data)
        elif isinstance(data, list):
            return OrdersReportResponse(data=data)
        return OrdersReportResponse()

    async def get_orders_on_table_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        per_page: int = 20,
        page: int = 1,
        sort: str = "-closed_date",
        table_id: Optional[Union[int, str]] = None,
        place_id: Optional[Union[int, str]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[OrdersOnTableReportResponse, Dict[str, Any]]:
        """Retrieve paginated orders-on-table report asynchronously.

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param per_page: Number of items per page (default: 20).
        :param page: Page number (default: 1).
        :param sort: Sorting order (default: '-closed_date').
        :param table_id: Filter by table ID.
        :param place_id: Filter by place/hall ID.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param extra_params: Additional custom query parameters.
        :param raw: If True, returns raw dict/list response.
        :return: OrdersOnTableReportResponse instance or raw dictionary.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "per_page": per_page,
            "page": page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if table_id is not None:
            params["table_id"] = table_id
        if place_id is not None:
            params["place_id"] = place_id
        if extra_params:
            params.update(extra_params)

        data = await self.transport.request(
            method="GET",
            path=self.ORDERS_ON_TABLE_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return OrdersOnTableReportResponse.model_validate(data)
        elif isinstance(data, list):
            return OrdersOnTableReportResponse(data=data)
        return OrdersOnTableReportResponse()

    async def get_dishes_report(
        self,
        start_at: Union[int, float, datetime, date],
        end_at: Union[int, float, datetime, date],
        category: Optional[str] = None,
        status: Optional[Union[int, str]] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[DishesReportResponse, List[Dict[str, Any]]]:
        """Retrieve aggregated dishes sales report asynchronously.

        :param start_at: Start timestamp or date/datetime.
        :param end_at: End timestamp or date/datetime.
        :param category: Optional filter by category name.
        :param status: Optional filter by dish status.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param extra_params: Additional query parameters.
        :param raw: If True, returns raw list/dict response.
        :return: DishesReportResponse instance containing items and summary totals.
        """
        start_ts = self.to_timestamp(start_at)
        end_ts = self.to_timestamp(end_at)
        params: Dict[str, Any] = {
            "start_at": start_ts,
            "end_at": end_ts,
            "_l": lang,
            "_f": format_type,
        }
        if extra_params:
            params.update(extra_params)

        data = await self.transport.request(
            method="GET",
            path=self.DISHES_REPORT_ENDPOINT,
            params=params,
        )
        if raw:
            return data

        items_list: List[DishesReportItem] = []
        if isinstance(data, list):
            for raw_item in data:
                if isinstance(raw_item, dict):
                    if category and raw_item.get("category"):
                        if category.strip().lower() not in str(raw_item.get("category", "")).lower():
                            continue
                    if status is not None and raw_item.get("status") is not None:
                        if str(raw_item.get("status")) != str(status):
                            continue
                    items_list.append(DishesReportItem.model_validate(raw_item))
        elif isinstance(data, dict):
            inner_data = data.get("data", [])
            if isinstance(inner_data, list):
                for raw_item in inner_data:
                    if isinstance(raw_item, dict):
                        items_list.append(DishesReportItem.model_validate(raw_item))

        return DishesReportResponse(
            items=items_list,
            start_at=start_ts,
            end_at=end_ts,
        )


