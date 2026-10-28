"""Categories and menu hierarchy service implementations."""

from __future__ import annotations

from typing import Any, Dict, Optional, Union

from zimzim_django.schemas.categories import Category, CategoryListResponse
from zimzim_django.services.base import BaseAsyncService, BaseService


class CategoryService(BaseService):
    """Synchronous categories service."""

    ENDPOINT = "api/v1/app/categories"

    def get_categories(
        self,
        category_type: Optional[int] = None,
        parent_id: Optional[int] = None,
        status: Optional[Union[int, str]] = None,
        sort: str = "name",
        page: int = 1,
        per_page: int = 15,
        lang: str = "en",
        format_type: str = "json",
        extra_filters: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[CategoryListResponse, Dict[str, Any]]:
        """Retrieve paginated list of categories with optional filtering."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if category_type is not None:
            params["filter[type]"] = category_type
        if parent_id is not None:
            params["filter[parent_id]"] = parent_id
        if status is not None:
            params["filter[status]"] = status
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
            return CategoryListResponse.model_validate(data)
        elif isinstance(data, list):
            return CategoryListResponse(data=[Category.model_validate(c) for c in data])
        return CategoryListResponse()

    def get_menu_categories(self, **kwargs: Any) -> Union[CategoryListResponse, Dict[str, Any]]:
        """Shortcut to retrieve menu categories (type=5)."""
        return self.get_categories(category_type=5, **kwargs)

    def get_category_by_id(
        self,
        category_id: int,
        lang: str = "en",
        format_type: str = "json",
    ) -> Optional[Category]:
        """Fetch single category by identifier."""
        data = self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{category_id}",
            params={"_l": lang, "_f": format_type},
        )
        if isinstance(data, dict):
            category_data = data.get("data") or data
            return Category.model_validate(category_data)
        return None


class AsyncCategoryService(BaseAsyncService):
    """Asynchronous categories service."""

    ENDPOINT = "api/v1/app/categories"

    async def get_categories(
        self,
        category_type: Optional[int] = None,
        parent_id: Optional[int] = None,
        status: Optional[Union[int, str]] = None,
        sort: str = "name",
        page: int = 1,
        per_page: int = 15,
        lang: str = "en",
        format_type: str = "json",
        extra_filters: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[CategoryListResponse, Dict[str, Any]]:
        """Retrieve paginated list of categories asynchronously."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if category_type is not None:
            params["filter[type]"] = category_type
        if parent_id is not None:
            params["filter[parent_id]"] = parent_id
        if status is not None:
            params["filter[status]"] = status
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
            return CategoryListResponse.model_validate(data)
        elif isinstance(data, list):
            return CategoryListResponse(data=[Category.model_validate(c) for c in data])
        return CategoryListResponse()

    async def get_menu_categories(self, **kwargs: Any) -> Union[CategoryListResponse, Dict[str, Any]]:
        """Shortcut to retrieve menu categories (type=5) asynchronously."""
        return await self.get_categories(category_type=5, **kwargs)

    async def get_category_by_id(
        self,
        category_id: int,
        lang: str = "en",
        format_type: str = "json",
    ) -> Optional[Category]:
        """Fetch single category by identifier asynchronously."""
        data = await self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{category_id}",
            params={"_l": lang, "_f": format_type},
        )
        if isinstance(data, dict):
            category_data = data.get("data") or data
            return Category.model_validate(category_data)
        return None
