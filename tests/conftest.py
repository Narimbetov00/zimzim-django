"""Pytest fixtures and configuration."""

import pytest


@pytest.fixture
def mock_base_url():
    return "https://mock.zimzim.uz"


@pytest.fixture
def mock_credentials():
    return {
        "phone": "998912553205",
        "password": "secret_password",
    }


@pytest.fixture
def sample_auth_response():
    return {
        "success": {
            "token": "mock_jwt_access_token_12345",
            "token_type": "Bearer",
        }
    }


@pytest.fixture
def sample_users_response():
    return {
        "data": [
            {
                "id": 101,
                "name": "Ali Valiyev",
                "phone": "998901234567",
                "role": {"id": 1, "name": "Kassir", "role": "cashier"},
                "organizations": [{"id": 1, "name": "Markaziy Filial"}],
                "storages": [{"id": 1, "name": "Asosiy Ombor"}],
            },
            {
                "id": 102,
                "name": "Vali Aliyev",
                "phone": "998909876543",
                "role": {"id": 2, "name": "Kuryer", "role": "courier"},
                "organizations": [],
                "storages": [],
            },
        ],
        "meta": {"total": 2, "current_page": 1, "per_page": 50},
    }


@pytest.fixture
def sample_courier_report():
    return {
        "data": [
            {
                "user_id": 42490,
                "user_name": "Kuryer 1",
                "orders_count": 12,
                "total_amount": 1500000.0,
            }
        ],
        "total": {"orders_count": 12, "total_amount": 1500000.0},
    }
