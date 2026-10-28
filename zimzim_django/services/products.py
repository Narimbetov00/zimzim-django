"""Product, inventory, and recipe catalog service implementations."""

from __future__ import annotations

from typing import Any

from zimzim_django.schemas.products import (
    Product,
    ProductListResponse,
    ProductType,
)
from zimzim_django.services.base import BaseAsyncService, BaseService

DEFAULT_PRODUCT_INCLUDES = (
    "unit,file,storageCategory,recipes.storage,recipes.outputProduct.unit,uses.storage,uses.product.unit"
)


class ProductService(BaseService):
    """Synchronous product and inventory service."""

    ENDPOINT = "api/v1/app/products"

    def get_products(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: str = "sort",
        product_type: ProductType | int | str | None = None,
        status: int | str | None = None,
        storage_category_id: int | str | None = None,
        search: str | None = None,
        include: str | list[str] | None = DEFAULT_PRODUCT_INCLUDES,
        with_cost_price: bool = True,
        extra_filters: dict[str, Any] | None = None,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> ProductListResponse | dict[str, Any]:
        """Retrieve paginated list of products, semi-finished goods, or raw materials.

        :param page: Page number (default: 1).
        :param per_page: Items per page (default: 15).
        :param sort: Sort field, e.g. 'sort', 'name', '-id' (default: 'sort').
        :param product_type: Filter by product type (ProductType enum, 4=semi-finished, 2=raw material, 5=dish).
        :param status: Filter by product status (1=active, 0=inactive).
        :param storage_category_id: Filter by warehouse storage category ID.
        :param search: Filter products by name.
        :param include: Relation inclusion string or list (e.g. recipes, uses, unit, storageCategory).
        :param with_cost_price: If True, includes calculated cost price for components.
        :param extra_filters: Custom extra query parameters.
        :param lang: Language code (_l parameter, default: 'en').
        :param format_type: Response format (_f parameter, default: 'json').
        :param raw: If True, returns raw response dict.
        :return: ProductListResponse instance or raw dict.
        """
        params: dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if product_type is not None:
            type_val = product_type.value if hasattr(product_type, "value") else product_type
            params["filter[type]"] = type_val
        if status is not None:
            params["filter[status]"] = status
        if storage_category_id is not None:
            params["filter[storage_category_id]"] = storage_category_id
        if search is not None:
            params["filter[name]"] = search
        if with_cost_price:
            params["with_cost_price"] = 1
        if include:
            params["include"] = ",".join(include) if isinstance(include, list) else include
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
            return ProductListResponse.model_validate(data)
        elif isinstance(data, list):
            return ProductListResponse(data=[Product.model_validate(p) for p in data])
        return ProductListResponse()

    def get_product(
        self,
        product_id: int,
        include: str | list[str] | None = DEFAULT_PRODUCT_INCLUDES,
        with_cost_price: bool = True,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Product | dict[str, Any]:
        """Retrieve full details of a single product with recipes and usage breakdown.

        :param product_id: Unique product ID.
        :param include: Relation inclusions string or list.
        :param with_cost_price: Include calculated cost price.
        :param lang: Language code.
        :param format_type: Response format.
        :param raw: Return raw dict response.
        :return: Product instance or raw dictionary.
        """
        params: dict[str, Any] = {
            "_l": lang,
            "_f": format_type,
        }
        if with_cost_price:
            params["with_cost_price"] = 1
        if include:
            params["include"] = ",".join(include) if isinstance(include, list) else include

        data = self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{product_id}",
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            prod_data = data.get("data") or data
            return Product.model_validate(prod_data)
        return Product(id=product_id)

    def get_semi_finished_products(
        self,
        status: int | str | None = 1,
        **kwargs: Any,
    ) -> ProductListResponse | dict[str, Any]:
        """Shortcut to retrieve semi-finished products (type=4 / Polufabrikat / П/Ф)."""
        return self.get_products(product_type=ProductType.SEMI_FINISHED, status=status, **kwargs)

    def get_raw_materials(
        self,
        status: int | str | None = 1,
        **kwargs: Any,
    ) -> ProductListResponse | dict[str, Any]:
        """Shortcut to retrieve raw materials / ingredients (type=2)."""
        return self.get_products(product_type=ProductType.RAW_MATERIAL, status=status, **kwargs)

    def get_all_products(
        self,
        product_type: ProductType | int | str | None = None,
        status: int | str | None = None,
        storage_category_id: int | str | None = None,
        sort: str = "sort",
        per_page: int = 50,
        max_pages: int = 100,
        **kwargs: Any,
    ) -> list[Product]:
        """Automatically fetch and aggregate all products across multiple pages."""
        all_items: list[Product] = []
        current_page = 1

        while current_page <= max_pages:
            resp = self.get_products(
                page=current_page,
                per_page=per_page,
                sort=sort,
                product_type=product_type,
                status=status,
                storage_category_id=storage_category_id,
                raw=False,
                **kwargs,
            )
            if not isinstance(resp, ProductListResponse):
                break

            all_items.extend(resp.data)

            if not resp.last_page or current_page >= resp.last_page:
                break
            current_page += 1

        return all_items


class AsyncProductService(BaseAsyncService):
    """Asynchronous product and inventory service."""

    ENDPOINT = "api/v1/app/products"

    async def get_products(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: str = "sort",
        product_type: ProductType | int | str | None = None,
        status: int | str | None = None,
        storage_category_id: int | str | None = None,
        search: str | None = None,
        include: str | list[str] | None = DEFAULT_PRODUCT_INCLUDES,
        with_cost_price: bool = True,
        extra_filters: dict[str, Any] | None = None,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> ProductListResponse | dict[str, Any]:
        """Retrieve paginated list of products asynchronously."""
        params: dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if product_type is not None:
            type_val = product_type.value if hasattr(product_type, "value") else product_type
            params["filter[type]"] = type_val
        if status is not None:
            params["filter[status]"] = status
        if storage_category_id is not None:
            params["filter[storage_category_id]"] = storage_category_id
        if search is not None:
            params["filter[name]"] = search
        if with_cost_price:
            params["with_cost_price"] = 1
        if include:
            params["include"] = ",".join(include) if isinstance(include, list) else include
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
            return ProductListResponse.model_validate(data)
        elif isinstance(data, list):
            return ProductListResponse(data=[Product.model_validate(p) for p in data])
        return ProductListResponse()

    async def get_product(
        self,
        product_id: int,
        include: str | list[str] | None = DEFAULT_PRODUCT_INCLUDES,
        with_cost_price: bool = True,
        lang: str = "en",
        format_type: str = "json",
        raw: bool = False,
    ) -> Product | dict[str, Any]:
        """Retrieve full details of a single product asynchronously."""
        params: dict[str, Any] = {
            "_l": lang,
            "_f": format_type,
        }
        if with_cost_price:
            params["with_cost_price"] = 1
        if include:
            params["include"] = ",".join(include) if isinstance(include, list) else include

        data = await self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{product_id}",
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            prod_data = data.get("data") or data
            return Product.model_validate(prod_data)
        return Product(id=product_id)

    async def get_semi_finished_products(
        self,
        status: int | str | None = 1,
        **kwargs: Any,
    ) -> ProductListResponse | dict[str, Any]:
        """Shortcut to retrieve semi-finished products (type=4 / Polufabrikat / П/Ф) asynchronously."""
        return await self.get_products(product_type=ProductType.SEMI_FINISHED, status=status, **kwargs)

    async def get_raw_materials(
        self,
        status: int | str | None = 1,
        **kwargs: Any,
    ) -> ProductListResponse | dict[str, Any]:
        """Shortcut to retrieve raw materials / ingredients (type=2) asynchronously."""
        return await self.get_products(product_type=ProductType.RAW_MATERIAL, status=status, **kwargs)

    async def get_all_products(
        self,
        product_type: ProductType | int | str | None = None,
        status: int | str | None = None,
        storage_category_id: int | str | None = None,
        sort: str = "sort",
        per_page: int = 50,
        max_pages: int = 100,
        **kwargs: Any,
    ) -> list[Product]:
        """Automatically fetch and aggregate all products asynchronously across pages."""
        all_items: list[Product] = []
        current_page = 1

        while current_page <= max_pages:
            resp = await self.get_products(
                page=current_page,
                per_page=per_page,
                sort=sort,
                product_type=product_type,
                status=status,
                storage_category_id=storage_category_id,
                raw=False,
                **kwargs,
            )
            if not isinstance(resp, ProductListResponse):
                break

            all_items.extend(resp.data)

            if not resp.last_page or current_page >= resp.last_page:
                break
            current_page += 1

        return all_items
