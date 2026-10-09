"""Unit tests for synchronous ZimZimClient."""

import json
import httpx
import pytest

from zimzim_django import ZimZimClient
from zimzim_django.exceptions import ZimZimAuthError, ZimZimNotFoundError


def test_sync_client_auth_and_users(mock_base_url, sample_auth_response, sample_users_response):
    def mock_handler(request: httpx.Request) -> httpx.Response:
        url_str = str(request.url)
        if "api/v1/app/auth/sign-in" in url_str:
            return httpx.Response(200, json=sample_auth_response)
        elif "api/v1/app/user" in url_str:
            assert request.headers.get("Authorization") == "Bearer mock_jwt_access_token_12345"
            return httpx.Response(200, json=sample_users_response)
        return httpx.Response(404, json={"message": "Not found"})

    mock_http_client = httpx.Client(transport=httpx.MockTransport(mock_handler))

    with ZimZimClient(
        base_url=mock_base_url,
        phone="998912553205",
        password="2233",
        http_client=mock_http_client,
    ) as client:
        # Authenticate
        token = client.authenticate()
        assert token == "mock_jwt_access_token_12345"

        # Fetch users
        users = client.users.get_users()
        assert len(users.data) == 2
        assert users.data[0].name == "Ali Valiyev"
        assert users.data[0].role.role == "cashier"

        # Fetch cashiers
        cashiers = client.users.get_cashiers()
        assert len(cashiers.data) == 2


def test_sync_client_courier_report(mock_base_url, sample_auth_response, sample_courier_report):
    def mock_handler(request: httpx.Request) -> httpx.Response:
        url_str = str(request.url)
        if "api/v1/app/auth/sign-in" in url_str:
            return httpx.Response(200, json=sample_auth_response)
        elif "api/v1/app/reports/courier" in url_str:
            return httpx.Response(200, json=sample_courier_report)
        return httpx.Response(404)

    mock_http_client = httpx.Client(transport=httpx.MockTransport(mock_handler))

    client = ZimZimClient(
        base_url=mock_base_url,
        phone="998912553205",
        password="2233",
        http_client=mock_http_client,
    )

    report = client.reports.get_courier_report(start_at=1791331200, end_at=1791417599)
    assert len(report.data) == 1
    assert report.data[0]["user_id"] == 42490
    client.close()


def test_sync_client_404_error(mock_base_url, sample_auth_response):
    def mock_handler(request: httpx.Request) -> httpx.Response:
        if "sign-in" in str(request.url):
            return httpx.Response(200, json=sample_auth_response)
        return httpx.Response(404, json={"message": "Order not found"})

    mock_http_client = httpx.Client(transport=httpx.MockTransport(mock_handler))
    client = ZimZimClient(
        base_url=mock_base_url,
        phone="998912553205",
        password="2233",
        http_client=mock_http_client,
    )

    with pytest.raises(ZimZimNotFoundError):
        client.users.get_user_by_id(99999)
    client.close()
