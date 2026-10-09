"""Unit tests for asynchronous AsyncZimZimClient."""

import httpx
import pytest

from zimzim_django import AsyncZimZimClient


@pytest.mark.asyncio
async def test_async_client_flow(mock_base_url, sample_auth_response, sample_users_response):
    def mock_handler(request: httpx.Request) -> httpx.Response:
        url_str = str(request.url)
        if "api/v1/app/auth/sign-in" in url_str:
            return httpx.Response(200, json=sample_auth_response)
        elif "api/v1/app/user" in url_str:
            assert request.headers.get("Authorization") == "Bearer mock_jwt_access_token_12345"
            return httpx.Response(200, json=sample_users_response)
        return httpx.Response(404, json={"message": "Not found"})

    mock_http_client = httpx.AsyncClient(transport=httpx.MockTransport(mock_handler))

    async with AsyncZimZimClient(
        base_url=mock_base_url,
        phone="998912553205",
        password="2233",
        http_client=mock_http_client,
    ) as client:
        # Authenticate
        token = await client.authenticate()
        assert token == "mock_jwt_access_token_12345"

        # Fetch users
        users = await client.users.get_users()
        assert len(users.data) == 2
        assert users.data[1].name == "Vali Aliyev"
