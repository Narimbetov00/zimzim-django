"""Dish and menu catalog service implementations."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Union

from zimzim_django.schemas.dishes import Dish, DishListResponse
from zimzim_django.services.base import BaseAsyncService, BaseService


class DishService(BaseService):
    """Synchronous dishes and menu catalog service."""

    ENDPOINT = "api/v1/app/dishes"

    def get_dishes(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: str = "name",
        category_id: Optional[Union[int, str]] = None,
        status: Optional[Union[int, str]] = None,
        dish_type: Optional[Union[int, str]] = None,
        search: Optional[str] = None,
        extra_filters: Optional[Dict[str, Any]] = None,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[DishListResponse, Dict[str, Any]]:
        """Retrieve paginated list of dishes from the menu catalog with rich filtering.

        :param page: Page number (default: 1).
        :param per_page: Items per page (default: 15).
        :param sort: Sort field, e.g. 'name', '-id', 'sort' (default: 'name').
        :param category_id: Filter dishes by category ID (e.g. 25521).
        :param status: Filter dishes by status (1 = active/available, 0 = inactive).
        :param dish_type: Filter dishes by type (5 = regular dish, etc.).
        :param search: Filter dishes by name search keyword.
        :param extra_filters: Custom extra query parameters.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param raw: If True, returns raw response dict.
        :return: DishListResponse instance or raw dict.
        """
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if category_id is not None:
            params["filter[category_id]"] = category_id
        if status is not None:
            params["filter[status]"] = status
        if dish_type is not None:
            params["filter[type]"] = dish_type
        if search is not None:
            params["filter[name]"] = search
        if extra_filters:
            params.update(extra_filters)

        data = self.transport.request(
            method="GET",
            path=self.ENDPOINT,
            params=params,
        )

        if raw:
            return data
        if isinstance(data, dict):
            return DishListResponse.model_validate(data)
        elif isinstance(data, list):
            return DishListResponse(data=[Dish.model_validate(d) for d in data])
        return DishListResponse()

    def get_dish(
        self,
        dish_id: int,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[Dish, Dict[str, Any]]:
        """Retrieve details of a single dish by its unique ID.

        :param dish_id: Unique dish ID.
        :param lang: Language code (_l parameter).
        :param format_type: Format type (_f parameter).
        :param raw: If True, returns raw dict response.
        :return: Dish instance or raw dictionary.
        """
        data = self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{dish_id}",
            params={"_l": lang, "_f": format_type},
        )
        if raw:
            return data
        if isinstance(data, dict):
            return Dish.model_validate(data)
        return Dish(id=dish_id)

    def get_all_dishes(
        self,
        category_id: Optional[Union[int, str]] = None,
        status: Optional[Union[int, str]] = None,
        dish_type: Optional[Union[int, str]] = None,
        sort: str = "name",
        per_page: int = 50,
        max_pages: int = 100,
        **kwargs: Any,
    ) -> List[Dish]:
        """Automatically fetch and aggregate all dishes across multiple pages.

        Ideal for full menu synchronization and catalog caching.
        """
        all_items: List[Dish] = []
        current_page = 1

        while current_page <= max_pages:
            resp = self.get_dishes(
                page=current_page,
                per_page=per_page,
                sort=sort,
                category_id=category_id,
                status=status,
                dish_type=dish_type,
                raw=False,
                **kwargs,
            )
            if not isinstance(resp, DishListResponse):
                break

            all_items.extend(resp.data)

            if not resp.last_page or current_page >= resp.last_page:
                break
            current_page += 1

        return all_items


class AsyncDishService(BaseAsyncService):
    """Asynchronous dishes and menu catalog service."""

    ENDPOINT = "api/v1/app/dishes"

    async def get_dishes(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: str = "name",
        category_id: Optional[Union[int, str]] = None,
        status: Optional[Union[int, str]] = None,
        dish_type: Optional[Union[int, str]] = None,
        search: Optional[str] = None,
        extra_filters: Optional[Dict[str, Any]] = None,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[DishListResponse, Dict[str, Any]]:
        """Retrieve paginated list of dishes asynchronously."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if category_id is not None:
            params["filter[category_id]"] = category_id
        if status is not None:
            params["filter[status]"] = status
        if dish_type is not None:
            params["filter[type]"] = dish_type
        if search is not None:
            params["filter[name]"] = search
        if extra_filters:
            params.update(extra_filters)

        data = await self.transport.request(
            method="GET",
            path=self.ENDPOINT,
            params=params,
        )

        if raw:
            return data
        if isinstance(data, dict):
            return DishListResponse.model_validate(data)
        elif isinstance(data, list):
            return DishListResponse(data=[Dish.model_validate(d) for d in data])
        return DishListResponse()

    async def get_dish(
        self,
        dish_id: int,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Union[Dish, Dict[str, Any]]:
        """Retrieve details of a single dish asynchronously."""
        data = await self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{dish_id}",
            params={"_l": lang, "_f": format_type},
        )
        if raw:
            return data
        if isinstance(data, dict):
            return Dish.model_validate(data)
        return Dish(id=dish_id)

    async def get_all_dishes(
        self,
        category_id: Optional[Union[int, str]] = None,
        status: Optional[Union[int, str]] = None,
        dish_type: Optional[Union[int, str]] = None,
        sort: str = "name",
        per_page: int = 50,
        max_pages: int = 100,
        **kwargs: Any,
    ) -> List[Dish]:
        """Automatically fetch and aggregate all dishes asynchronously across pages."""
        all_items: List[Dish] = []
        current_page = 1

        while current_page <= max_pages:
            resp = await self.get_dishes(
                page=current_page,
                per_page=per_page,
                sort=sort,
                category_id=category_id,
                status=status,
                dish_type=dish_type,
                raw=False,
                **kwargs,
            )
            if not isinstance(resp, DishListResponse):
                break

            all_items.extend(resp.data)

            if not resp.last_page or current_page >= resp.last_page:
                break
            current_page += 1

        return all_items
