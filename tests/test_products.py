"""Unit tests for product, recipe, and inventory service."""

from __future__ import annotations

import httpx
import pytest
import respx

from zimzim_django.client import AsyncZimZimClient, ZimZimClient
from zimzim_django.schemas.products import (
    Product,
    ProductListResponse,
    ProductType,
)


MOCK_PRODUCT_ITEM = {
    "id": 226189,
    "organization_id": 1936,
    "name": "ШАШЛЫК ФИЛЕ П/Ф",
    "barcode": None,
    "file_id": None,
    "unit_id": 7003,
    "category_id": None,
    "amount": "0",
    "sort": 1,
    "price": "0",
    "min_price": "0",
    "status": 1,
    "type": 4,
    "created_at": "2026-01-02T12:30:17.000000Z",
    "updated_at": "2026-01-02T12:30:17.000000Z",
    "printer_id": None,
    "auto_crop": 0,
    "quantity": "25.5",
    "storage_category_id": 25560,
    "rm_storage_id": None,
    "telegram_status": 0,
    "telegram_sort": 1,
    "telegram_price": "0",
    "telegram_category_id": None,
    "is_set": 0,
    "linking_code": None,
    "production_quantity": "1",
    "cooking_time": 0,
    "has_marking_code": 0,
    "deficit_threshold": None,
    "average_quantity": None,
    "old_price": None,
    "old_organization_id": None,
    "deleted_at": None,
    "sales_card_only": 0,
    "waste_value": "0.00",
    "waste_type": None,
    "calorie": None,
    "plu": None,
    "mxik": None,
    "costPrice": 12500,
    "unit": {
        "id": 7003,
        "organization_id": 1936,
        "name": "Килограммы (кг)",
        "short_name": "кг",
        "sort": 1,
        "alias": None,
        "status": 1,
        "created_at": "2025-12-22T07:27:30.000000Z",
        "updated_at": None,
    },
    "storageCategory": {
        "id": 25560,
        "organization_id": 1936,
        "name": "П/Ф РЕС",
        "description": None,
        "unit_id": None,
        "parent_id": None,
        "sort": None,
        "type": 4,
        "status": 1,
        "use_tip_price": 1,
        "online_menu_show": 1,
        "is_service": False,
        "created_at": "2025-12-22T11:54:50.000000Z",
        "updated_at": "2025-12-22T11:54:50.000000Z",
    },
    "recipes": [
        {
            "id": 94977,
            "product_id": 226189,
            "output_product_id": 225961,
            "quantity": "0.015",
            "created_at": "2026-01-02T12:30:34.000000Z",
            "updated_at": "2026-01-02T12:30:34.000000Z",
            "storage_id": 1819,
            "price": "0",
            "costPrice": 250,
            "storage": {
                "id": 1819,
                "organization_id": 1936,
                "name": "Шашлык цех",
                "type": 1,
                "warehouse_id": None,
                "is_default": 0,
                "status": 1,
            },
            "output_product": {
                "id": 225961,
                "organization_id": 1936,
                "name": "ПОДСОЛНЕЧНЫЕ МАСЛО Л",
                "unit_id": 7005,
                "price": "0",
                "status": 1,
                "type": 2,
                "unit": {
                    "id": 7005,
                    "name": "Литры (л)",
                    "short_name": "л",
                },
            },
        }
    ],
    "uses": [
        {
            "id": 95163,
            "product_id": 221707,
            "output_product_id": 226189,
            "quantity": "0.155",
            "storage_id": 1819,
            "price": "0",
            "storage": {
                "id": 1819,
                "name": "Шашлык цех",
            },
            "product": {
                "id": 221707,
                "name": "ШАШЛЫК ФИЛЕ",
                "price": "19000",
                "status": 1,
                "type": 5,
            },
        }
    ],
}

MOCK_PRODUCTS_RESPONSE = {
    "current_page": 1,
    "last_page": 2,
    "total": 2,
    "per_page": 1,
    "data": [MOCK_PRODUCT_ITEM],
}


@respx.mock
def test_sync_product_service_get_products(mock_base_url: str):
    """Test retrieving products with filters and recipe details."""
    request_route = respx.get(f"{mock_base_url}/api/v1/app/products").respond(
        status_code=200,
        json=MOCK_PRODUCTS_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")
    result = client.products.get_products(
        product_type=ProductType.SEMI_FINISHED,
        status=1,
        page=1,
        per_page=50,
    )

    assert request_route.called
    assert isinstance(result, ProductListResponse)
    assert result.total == 2
    assert len(result.data) == 1

    prod = result.data[0]
    assert prod.id == 226189
    assert prod.name == "ШАШЛЫК ФИЛЕ П/Ф"
    assert prod.is_semi_finished is True
    assert prod.is_raw_material is False
    assert prod.numeric_quantity == 25.5
    assert prod.numeric_cost_price == 12500.0

    # Test unit & storageCategory
    assert prod.unit is not None
    assert prod.unit.short_name == "кг"
    assert prod.storage_category is not None
    assert prod.storage_category.name == "П/Ф РЕС"

    # Test recipes & uses
    assert len(prod.recipes) == 1
    recipe = prod.recipes[0]
    assert recipe.numeric_quantity == 0.015
    assert recipe.numeric_cost_price == 250.0
    assert recipe.storage is not None
    assert recipe.storage.name == "Шашлык цех"
    assert recipe.output_product is not None
    assert recipe.output_product.name == "ПОДСОЛНЕЧНЫЕ МАСЛО Л"
    assert prod.total_recipe_cost == 250.0

    assert len(prod.uses) == 1
    usage = prod.uses[0]
    assert usage.numeric_quantity == 0.155
    assert usage.product is not None
    assert usage.product.name == "ШАШЛЫК ФИЛЕ"


@respx.mock
def test_sync_product_service_get_single_product(mock_base_url: str):
    """Test retrieving single product by identifier."""
    respx.get(f"{mock_base_url}/api/v1/app/products/226189").respond(
        status_code=200,
        json={"data": MOCK_PRODUCT_ITEM},
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")
    product = client.products.get_product(226189)

    assert isinstance(product, Product)
    assert product.id == 226189
    assert product.name == "ШАШЛЫК ФИЛЕ П/Ф"


@respx.mock
def test_sync_product_shortcuts(mock_base_url: str):
    """Test get_semi_finished_products and get_raw_materials shortcut helpers."""
    route = respx.get(f"{mock_base_url}/api/v1/app/products").respond(
        status_code=200,
        json=MOCK_PRODUCTS_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")

    semi_res = client.products.get_semi_finished_products()
    assert isinstance(semi_res, ProductListResponse)
    assert route.calls[-1].request.url.params["filter[type]"] == "4"

    raw_res = client.products.get_raw_materials()
    assert isinstance(raw_res, ProductListResponse)
    assert route.calls[-1].request.url.params["filter[type]"] == "2"


@respx.mock
def test_sync_product_service_get_all_products(mock_base_url: str):
    """Test automatic multi-page product pagination."""
    page1 = {
        "current_page": 1,
        "last_page": 2,
        "total": 2,
        "data": [MOCK_PRODUCT_ITEM],
    }
    p2_item = dict(MOCK_PRODUCT_ITEM)
    p2_item["id"] = 226190
    p2_item["name"] = "ФАРШ П/Ф"
    page2 = {
        "current_page": 2,
        "last_page": 2,
        "total": 2,
        "data": [p2_item],
    }

    def side_effect(request: httpx.Request):
        page = request.url.params.get("page", "1")
        if page == "1":
            return httpx.Response(200, json=page1)
        return httpx.Response(200, json=page2)

    respx.get(f"{mock_base_url}/api/v1/app/products").mock(side_effect=side_effect)

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")
    all_products = client.products.get_all_products(product_type=4)

    assert len(all_products) == 2
    assert all_products[0].id == 226189
    assert all_products[1].id == 226190
    assert all_products[1].name == "ФАРШ П/Ф"


@respx.mock
@pytest.mark.asyncio
async def test_async_product_service(mock_base_url: str):
    """Test async products service fetching and validation."""
    respx.get(f"{mock_base_url}/api/v1/app/products").respond(
        status_code=200,
        json=MOCK_PRODUCTS_RESPONSE,
    )
    respx.get(f"{mock_base_url}/api/v1/app/products/226189").respond(
        status_code=200,
        json={"data": MOCK_PRODUCT_ITEM},
    )

    client = AsyncZimZimClient(base_url=mock_base_url, token="dummy_token")

    list_resp = await client.products.get_products(product_type=4)
    assert isinstance(list_resp, ProductListResponse)
    assert len(list_resp.data) == 1

    single_resp = await client.products.get_product(226189)
    assert isinstance(single_resp, Product)
    assert single_resp.id == 226189
