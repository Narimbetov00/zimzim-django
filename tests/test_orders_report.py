"""Unit tests for orders report service and schemas."""

import pytest
import respx
import httpx

from zimzim_django.client import AsyncZimZimClient, ZimZimClient
from zimzim_django.schemas.orders import (
    Order,
    OrdersOnTableReportResponse,
    OrdersReportResponse,
    OrderType,
)


MOCK_ORDERS_RESPONSE = {
    "current_page": 1,
    "data": [
        {
            "id": 56761989,
            "organization_id": 1936,
            "client_id": None,
            "user_id": 42476,
            "comment": None,
            "date": 1791795453,
            "price": "96800",
            "goods_price": "88000",
            "tip_price": "8800",
            "delivery_price": "0",
            "status": 1,
            "type": 1,
            "order_number": 57,
            "courier_accepted_at": 1791796840,
            "user": {
                "id": 42476,
                "name": "AYNURA",
            },
            "table": {
                "id": 39823,
                "number": 1,
                "place": {
                    "id": 5224,
                    "name": "ТЕРАССА",
                },
            },
            "goods": [
                {
                    "id": 198297303,
                    "quantity": "2",
                    "price": "30000",
                    "dish": {
                        "id": 407294,
                        "name": "ЭДИСОН ТОРТ",
                        "price": "30000",
                    },
                }
            ],
            "info": {
                "id": 16089128,
                "client_phone": "998884567117",
                "address": "интерактив",
            },
        }
    ],
    "total": 1,
    "per_page": 20,
    "last_page": 1,
}


@respx.mock
def test_sync_orders_report(mock_base_url, mock_credentials):
    # Mock auth check
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )

    orders_route = respx.get(f"{mock_base_url}/api/v1/app/reports/orders").respond(
        status_code=200,
        json=MOCK_ORDERS_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")

    resp = client.reports.get_orders_report(
        start_at=1791745200,
        end_at=1791831599,
        per_page=20,
        include=["goods", "user", "table.place"],
        order_type=1,
    )

    assert isinstance(resp, OrdersReportResponse)
    assert resp.total == 1
    assert len(resp.data) == 1

    order: Order = resp.data[0]
    assert order.id == 56761989
    assert order.order_type_label == "Dine-in"
    assert order.total_price_float == 96800.0
    assert order.goods_price_float == 88000.0
    assert order.tip_price_float == 8800.0
    assert order.user is not None
    assert order.user.name == "AYNURA"
    assert order.table is not None
    assert order.table.number == 1
    assert order.table.place is not None
    assert order.table.place.name == "ТЕРАССА"

    assert len(order.goods) == 1
    good = order.goods[0]
    assert good.numeric_quantity == 2.0
    assert good.numeric_price == 30000.0
    assert good.dish is not None
    assert good.dish.name == "ЭДИСОН ТОРТ"

    assert order.info is not None
    assert order.info.client_phone == "998884567117"

    assert orders_route.called
    req = orders_route.calls.last.request
    assert "start_at=1791745200" in str(req.url)
    assert "end_at=1791831599" in str(req.url)
    assert "filter%5Btype%5D=1" in str(req.url)
    assert "include=goods%2Cuser%2Ctable.place" in str(req.url)


@pytest.mark.asyncio
@respx.mock
async def test_async_orders_report(mock_base_url):
    # Mock auth check
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )

    orders_route = respx.get(f"{mock_base_url}/api/v1/app/reports/orders").respond(
        status_code=200,
        json=MOCK_ORDERS_RESPONSE,
    )

    client = AsyncZimZimClient(base_url=mock_base_url, token="dummy_token")

    resp = await client.reports.get_orders_report(
        start_at=1791745200,
        end_at=1791831599,
    )

    assert isinstance(resp, OrdersReportResponse)
    assert len(resp.data) == 1
    assert resp.data[0].id == 56761989
    assert orders_route.called


MOCK_ORDERS_ON_TABLE_RESPONSE = {
    "current_page": 1,
    "data": [
        {
            "discount_price": "0",
            "loyalty_discount_price": "0",
            "tip_price": "9560",
            "goods_price": "95600",
            "place_price": "0.00",
            "price": "105160",
            "organization_id": 1936,
            "closed_date": 1791795286,
            "number": 4,
            "place": "КАБИНА 20",
            "table_id": 39852,
            "transactions_on_table": [
                {
                    "payment_type_id": 10366,
                    "name": "НАК",
                    "sum": 105160,
                }
            ],
        }
    ],
    "total": 1,
    "per_page": 20,
    "last_page": 1,
}


@respx.mock
def test_sync_orders_on_table_report(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )

    route = respx.get(f"{mock_base_url}/api/v1/app/reports/orders-on-table").respond(
        status_code=200,
        json=MOCK_ORDERS_ON_TABLE_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")

    resp = client.reports.get_orders_on_table_report(
        start_at=1791745200,
        end_at=1791831599,
        per_page=20,
        table_id=39852,
    )

    from zimzim_django.schemas.orders import OrdersOnTableReportResponse

    assert isinstance(resp, OrdersOnTableReportResponse)
    assert resp.total == 1
    assert len(resp.data) == 1

    item = resp.data[0]
    assert item.table_id == 39852
    assert item.number == 4
    assert item.place == "КАБИНА 20"
    assert item.total_price_float == 105160.0
    assert item.goods_price_float == 95600.0
    assert item.tip_price_float == 9560.0
    assert len(item.transactions_on_table) == 1
    tx = item.transactions_on_table[0]
    assert tx.name == "НАК"
    assert tx.numeric_sum == 105160.0

    assert route.called
    req = route.calls.last.request
    assert "start_at=1791745200" in str(req.url)
    assert "end_at=1791831599" in str(req.url)
    assert "sort=-closed_date" in str(req.url)
    assert "table_id=39852" in str(req.url)


@pytest.mark.asyncio
@respx.mock
async def test_async_orders_on_table_report(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )

    route = respx.get(f"{mock_base_url}/api/v1/app/reports/orders-on-table").respond(
        status_code=200,
        json=MOCK_ORDERS_ON_TABLE_RESPONSE,
    )

    client = AsyncZimZimClient(base_url=mock_base_url, token="dummy_token")

    resp = await client.reports.get_orders_on_table_report(
        start_at=1791745200,
        end_at=1791831599,
    )

    assert isinstance(resp, OrdersOnTableReportResponse)
    assert len(resp.data) == 1
    assert resp.data[0].table_id == 39852
    assert route.called


@respx.mock
def test_order_type_enum_filter(mock_base_url):
    respx.get(f"{mock_base_url}/api/v1/app/user/index").respond(
        status_code=200,
        json={"data": [{"id": 1, "name": "Admin"}]},
    )
    orders_route = respx.get(f"{mock_base_url}/api/v1/app/reports/orders").respond(
        status_code=200,
        json=MOCK_ORDERS_RESPONSE,
    )

    client = ZimZimClient(base_url=mock_base_url, token="dummy_token")

    # Pass OrderType Enum directly
    client.reports.get_orders_report(
        start_at=1791745200,
        end_at=1791831599,
        order_type=OrderType.DELIVERY,
    )
    req = orders_route.calls.last.request
    assert "filter%5Btype%5D=3" in str(req.url)

    # Pass OrderType.DINE_IN
    client.reports.get_orders_report(
        start_at=1791745200,
        end_at=1791831599,
        order_type=OrderType.DINE_IN,
    )
    req = orders_route.calls.last.request
    assert "filter%5Btype%5D=1" in str(req.url)

    # Check Enum values
    assert OrderType.values() == [1, 2, 3]
    assert OrderType.DINE_IN == 1
    assert OrderType.TAKEAWAY == 2
    assert OrderType.DELIVERY == 3


