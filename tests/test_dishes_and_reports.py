"""Unit tests for dishes catalog service and dishes sales report."""

from __future__ import annotations

import httpx
import pytest
import respx

from zimzim_django.client import AsyncZimZimClient, ZimZimClient
from zimzim_django.schemas.dishes import Dish, DishListResponse
from zimzim_django.schemas.reports import DishesReportItem, DishesReportResponse


MOCK_DISHES_RESPONSE = {
    "current_page": 1,
    "last_page": 2,
    "total": 2,
    "per_page": 1,
    "data": [
        {
            "id": 315679,
            "organization_id": 1936,
            "name": "баклажан шашлык",
            "barcode": None,
            "file_id": None,
            "unit_id": 7006,
            "category_id": 25527,
            "amount": "0",
            "sort": 449,
            "price": "15000",
            "min_price": "0",
            "status": 1,
            "type": 5,
            "created_at": "2026-05-11T14:20:03.000000Z",
            "updated_at": "2026-09-05T11:30:44.000000Z",
            "printer_id": 4038,
            "auto_crop": 1,
            "quantity": "50",
            "printer": {
                "id": 4038,
                "organization_id": 1936,
                "name": "SHASHLIK",
                "ip_address": "192.168.1.251",
                "status": 1,
                "cash_register": 0,
                "kitchener_id": 42679,
                "type": "lan",
                "kitchener": {
                    "id": 42679,
                    "name": "BURGER LAVASH",
                    "phone": "998936091308",
                    "status": 10,
                },
            },
        }
    ],
}

MOCK_DISH_PAGE_2 = {
    "current_page": 2,
    "last_page": 2,
    "total": 2,
    "per_page": 1,
    "data": [
        {
            "id": 235099,
            "organization_id": 1936,
            "name": "БАУЫР",
            "category_id": 25524,
            "price": "150000",
            "min_price": "0",
            "status": 1,
            "type": 5,
        }
    ],
}

MOCK_SINGLE_DISH = {
    "id": 315679,
    "organization_id": 1936,
    "name": "баклажан шашлык",
    "price": "15000",
    "status": 1,
    "category_id": 25527,
}

MOCK_DISHES_REPORT_RESPONSE = [
    {
        "product_id": 220330,
        "is_set_child": 0,
        "set_product_id": None,
        "is_set": 0,
        "status": 1,
        "quantity": "2",
        "price": "34600.00",
        "coming_price": "14600.00",
        "name": "Макароны с мясом",
        "category": "Диетический Блюда",
        "unit": "Штуки (шт)",
        "sum": 69200,
        "set_product": None,
    },
    {
        "product_id": 220181,
        "is_set_child": 0,
        "set_product_id": None,
        "is_set": 0,
        "status": 20,
        "quantity": "3",
        "price": "30000.00",
        "coming_price": "15000.00",
        "name": "Классический Бургер",
        "category": "Фаст Фуд БУРГЕР",
        "unit": "Штуки (шт)",
        "sum": 90000,
        "set_product": None,
    },
]


@respx.mock
def test_sync_dish_service_get_dishes(mock_base_url):
    # Mock auth check
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )

    dishes_route = respx.get(f"{mock_base_url}/api/v1/app/dishes").respond(
        status_code=200,
        json=MOCK_DISHES_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")

    resp = client.dishes.get_dishes(
        page=1,
        per_page=15,
        sort="name",
        category_id=25527,
        status=1,
        dish_type=5,
    )

    assert isinstance(resp, DishListResponse)
    assert resp.total == 2
    assert len(resp.data) == 1

    dish: Dish = resp.data[0]
    assert dish.id == 315679
    assert dish.name == "баклажан шашлык"
    assert dish.numeric_price == 15000.0
    assert dish.numeric_quantity == 50.0
    assert dish.is_active is True
    assert dish.printer is not None
    assert dish.printer.name == "SHASHLIK"
    assert dish.printer.kitchener is not None
    assert dish.printer.kitchener.name == "BURGER LAVASH"

    assert dishes_route.called
    req = dishes_route.calls.last.request
    assert "filter%5Bcategory_id%5D=25527" in str(req.url)
    assert "filter%5Bstatus%5D=1" in str(req.url)
    assert "filter%5Btype%5D=5" in str(req.url)
    assert "sort=name" in str(req.url)


@respx.mock
def test_sync_dish_service_get_single_dish(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )
    respx.get(f"{mock_base_url}/api/v1/app/dishes/315679").respond(
        status_code=200,
        json=MOCK_SINGLE_DISH,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")
    dish = client.dishes.get_dish(315679)

    assert isinstance(dish, Dish)
    assert dish.id == 315679
    assert dish.name == "баклажан шашлык"
    assert dish.numeric_price == 15000.0


@respx.mock
def test_sync_dish_service_get_all_dishes(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )

    def dishes_side_effect(request: httpx.Request) -> httpx.Response:
        page = request.url.params.get("page")
        if page == "2":
            return httpx.Response(200, json=MOCK_DISH_PAGE_2)
        return httpx.Response(200, json=MOCK_DISHES_RESPONSE)

    respx.get(f"{mock_base_url}/api/v1/app/dishes").mock(side_effect=dishes_side_effect)

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")
    all_dishes = client.dishes.get_all_dishes()

    assert len(all_dishes) == 2
    assert all_dishes[0].id == 315679
    assert all_dishes[1].id == 235099


@respx.mock
def test_sync_dishes_report(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )
    report_route = respx.get(f"{mock_base_url}/api/v1/app/reports/dishes").respond(
        status_code=200,
        json=MOCK_DISHES_REPORT_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")
    report = client.reports.get_dishes_report(start_at=1793127600, end_at=1793213999)

    assert isinstance(report, DishesReportResponse)
    assert len(report) == 2
    assert report.total_sum == 159200.0
    assert report.total_quantity == 5.0

    # Test item calculations
    item1 = report[0]
    assert item1.product_id == 220330
    assert item1.name == "Макароны с мясом"
    assert item1.numeric_price == 34600.0
    assert item1.numeric_sum == 69200.0
    assert item1.numeric_coming_price == 14600.0
    # Profit: 69200 - (14600 * 2) = 40000
    assert item1.profit == 40000.0

    item2 = report[1]
    # Profit: 90000 - (15000 * 3) = 45000
    assert item2.profit == 45000.0

    assert report.total_profit == 85000.0
    assert "Диетический Блюда" in report.categories
    assert "Фаст Фуд БУРГЕР" in report.categories

    # Filtering helper by category
    burger_items = report.by_category("БУРГЕР")
    assert len(burger_items) == 1
    assert burger_items[0].product_id == 220181

    # Top selling
    top_by_sum = report.top_selling(limit=1, by="sum")
    assert len(top_by_sum) == 1
    assert top_by_sum[0].product_id == 220181  # 90000 > 69200

    assert report_route.called


@pytest.mark.asyncio
@respx.mock
async def test_async_dishes_and_report(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )
    respx.get(f"{mock_base_url}/api/v1/app/dishes").respond(
        status_code=200,
        json=MOCK_DISHES_RESPONSE,
    )
    respx.get(f"{mock_base_url}/api/v1/app/reports/dishes").respond(
        status_code=200,
        json=MOCK_DISHES_REPORT_RESPONSE,
    )

    client = AsyncZimZimClient(base_url=mock_base_url, token="dummy_token")

    # Async get dishes
    dishes_resp = await client.dishes.get_dishes(category_id=25527)
    assert isinstance(dishes_resp, DishListResponse)
    assert len(dishes_resp.data) == 1
    assert dishes_resp.data[0].id == 315679

    # Async get dishes report
    report_resp = await client.reports.get_dishes_report(start_at=1793127600, end_at=1793213999)
    assert isinstance(report_resp, DishesReportResponse)
    assert len(report_resp.items) == 2
    assert isinstance(report_resp.items[0], DishesReportItem)
    assert report_resp.total_sum == 159200.0
