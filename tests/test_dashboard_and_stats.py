"""Unit tests for dashboard and statistics services."""

import httpx
import pytest

from zimzim_django import ZimZimClient
from zimzim_django.schemas import StatisticsDetailKey


@pytest.fixture
def sample_sales_by_day_response():
    return [
        {
            "doy": "274",
            "count": 209,
            "goods_count": 209,
            "sum": "54212901.666",
            "date": "2026-10-01 09:37:07",
        },
        {
            "doy": "275",
            "count": 177,
            "goods_count": 177,
            "sum": "33739535.899",
            "date": "2026-10-02 09:59:41",
        },
    ]


@pytest.fixture
def sample_main_statistics_response():
    return {
        "current": {
            "date": "12.10.2026 00:00 - 12.10.2026 23:59",
            "operating_profit": 1913646,
            "social_profit": 1913646,
            "orders": 8424822,
            "sales": 2188159,
            "cashboxes": 2188159,
        },
        "previous": {
            "sales": 0,
        },
        "percentage": {
            "sales": 100,
        },
    }


@pytest.fixture
def sample_sales_detail_response():
    return {
        "НАК": "947899",
        "UZUM": "132900",
        "YANDEX": "35000",
        "UZCARD": "130000",
        "HUMO": "491900",
        "CLICK": "450460",
    }


def test_dashboard_and_statistics_flow(
    mock_base_url,
    sample_auth_response,
    sample_sales_by_day_response,
    sample_main_statistics_response,
    sample_sales_detail_response,
):
    captured_keys = []

    def mock_handler(request: httpx.Request) -> httpx.Response:
        url_str = str(request.url)
        if "api/v1/app/auth/sign-in" in url_str:
            return httpx.Response(200, json=sample_auth_response)
        elif "api/v1/app/dashboard/sales-by-day" in url_str:
            assert request.headers.get("Authorization") == "Bearer mock_jwt_access_token_12345"
            return httpx.Response(200, json=sample_sales_by_day_response)
        elif "api/v1/app/statistics/main" in url_str:
            return httpx.Response(200, json=sample_main_statistics_response)
        elif "api/v1/app/statistics/detail" in url_str:
            captured_keys.append(request.url.params.get("key"))
            if request.url.params.get("key") == "salesDetail":
                return httpx.Response(200, json=sample_sales_detail_response)
            return httpx.Response(200, json={"mock_data": True, "key": request.url.params.get("key")})
        return httpx.Response(404)

    mock_http_client = httpx.Client(transport=httpx.MockTransport(mock_handler))

    with ZimZimClient(
        base_url=mock_base_url,
        phone="998901234567",
        password="test_password",
        http_client=mock_http_client,
    ) as client:
        # 1. Sales by day
        sales_resp = client.dashboard.get_sales_by_day(start_at=1790794800, end_at=1793473199)
        assert len(sales_resp.items) == 2
        assert sales_resp.items[0].doy == "274"
        assert sales_resp.items[0].count == 209

        # 2. Main statistics
        stats_resp = client.statistics.get_main_statistics(start_at=1791763200, end_at=1791849599)
        assert stats_resp.current is not None
        assert stats_resp.current.sales == 2188159
        assert stats_resp.current.operating_profit == 1913646

        # 3. Sales detail payments
        payments_resp = client.statistics.get_sales_detail(start_at=1791763200, end_at=1791849599)
        assert payments_resp.cash == "947899"
        assert payments_resp.click == "450460"
        assert payments_resp.uzum == "132900"

        # 4. Detail statistics with StatisticsDetailKey Enum
        orders_detail = client.statistics.get_detail_statistics(
            start_at=1791763200,
            end_at=1791849599,
            key=StatisticsDetailKey.ORDERS,
        )
        assert orders_detail["key"] == "ordersDetail"

        # 5. Detail statistics with custom future string key
        custom_detail = client.statistics.get_detail_statistics(
            start_at=1791763200,
            end_at=1791849599,
            key="customNewKey2026",
        )
        assert custom_detail["key"] == "customNewKey2026"

        # 6. Shortcut methods
        res_orders = client.statistics.get_orders_detail(start_at=1791763200, end_at=1791849599)
        assert res_orders["key"] == "ordersDetail"

        res_cashbox = client.statistics.get_cashboxes_detail(start_at=1791763200, end_at=1791849599)
        assert res_cashbox["key"] == "cashboxesDetail"

        res_in = client.statistics.get_input_transactions_detail(start_at=1791763200, end_at=1791849599)
        assert res_in["key"] == "inputTransactionsDetail"

        res_out = client.statistics.get_output_transactions_detail(start_at=1791763200, end_at=1791849599)
        assert res_out["key"] == "outputTransactionsDetail"

        res_bank = client.statistics.get_bank_history_detail(start_at=1791763200, end_at=1791849599)
        assert res_bank["key"] == "bankHistoryDetail"

        assert "salesDetail" in captured_keys
        assert "ordersDetail" in captured_keys
        assert "customNewKey2026" in captured_keys
        assert "cashboxesDetail" in captured_keys


def test_statistics_detail_key_enum_values():
    assert "salesDetail" in StatisticsDetailKey.values()
    assert "ordersDetail" in StatisticsDetailKey.values()
    assert "cashboxesDetail" in StatisticsDetailKey.values()
    assert StatisticsDetailKey.SALES == "salesDetail"
    assert StatisticsDetailKey.ORDERS.value == "ordersDetail"
