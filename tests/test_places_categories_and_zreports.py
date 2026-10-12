"""Unit tests for Places, Categories, User/All, and Z-Reports."""

import pytest
import respx
import httpx

from zimzim_django.client import AsyncZimZimClient, ZimZimClient


@pytest.mark.asyncio
async def test_places_and_categories_sync_and_async() -> None:
    places_payload = {
        "current_page": 1,
        "data": [
            {
                "id": 5224,
                "organization_id": 1936,
                "name": "ТЕРАССА",
                "tip": 10,
                "sort": 1,
                "status": 1,
            }
        ],
        "total": 1,
    }

    categories_payload = {
        "current_page": 1,
        "data": [
            {
                "id": 25521,
                "organization_id": 1936,
                "name": "Фаст Фуд БУРГЕР",
                "type": 5,
                "status": 1,
            }
        ],
        "total": 1,
    }

    kitcheners_payload = {
        "current_page": 1,
        "data": [
            {
                "id": 42549,
                "name": "ПОВАР",
                "phone": "998770707070",
                "type": 1,
                "status": 10,
            }
        ],
        "total": 1,
    }

    html_slip = "<html><body><div>Z-Report</div></body></html>"

    with respx.mock(base_url="https://api-kafe.zim-zim.uz") as mock:
        mock.get("api/v1/app/places").respond(200, json=places_payload)
        mock.get("api/v1/app/categories").respond(200, json=categories_payload)
        mock.get("api/v1/app/user/all").respond(200, json=kitcheners_payload)
        mock.get("api/v1/app/reports/z-report").respond(
            200,
            headers={"Content-Type": "text/html; charset=UTF-8"},
            text=html_slip,
        )

        client = ZimZimClient(
            base_url="https://api-kafe.zim-zim.uz",
            token="dummy_token",
        )

        # 1. Sync Places
        places = client.places.get_places()
        assert len(places.data) == 1
        assert places.data[0].id == 5224
        assert places.data[0].name == "ТЕРАССА"

        # 2. Sync Categories
        cats = client.categories.get_menu_categories()
        assert len(cats.data) == 1
        assert cats.data[0].name == "Фаст Фуд БУРГЕР"

        # 3. Sync Kitcheners & Waiters
        chefs = client.users.get_kitcheners()
        assert len(chefs.data) == 1
        assert chefs.data[0].name == "ПОВАР"

        waiters = client.users.get_all_waiters(page=2)
        assert len(waiters.data) == 1

        # 4. Sync Z-Report
        z_rep = client.reports.get_z_report_by_cashier(
            cashier_ids=42129,
            start_at=1791676800,
            end_at=1791763199,
        )
        assert z_rep.by == "cashier"
        assert "Z-Report" in z_rep.html

        client.close()

    # Async tests
    async with respx.mock(base_url="https://api-kafe.zim-zim.uz") as mock:
        mock.get("api/v1/app/places").respond(200, json=places_payload)
        mock.get("api/v1/app/categories").respond(200, json=categories_payload)
        mock.get("api/v1/app/user/all").respond(200, json=kitcheners_payload)
        mock.get("api/v1/app/reports/z-report").respond(
            200,
            headers={"Content-Type": "text/html; charset=UTF-8"},
            text=html_slip,
        )

        async with AsyncZimZimClient(
            base_url="https://api-kafe.zim-zim.uz",
            token="dummy_token",
        ) as async_client:
            places = await async_client.places.get_places()
            assert len(places.data) == 1
            assert places.data[0].name == "ТЕРАССА"

            cats = await async_client.categories.get_menu_categories()
            assert len(cats.data) == 1
            assert cats.data[0].name == "Фаст Фуд БУРГЕР"

            chefs = await async_client.users.get_kitcheners()
            assert len(chefs.data) == 1
            assert chefs.data[0].name == "ПОВАР"

            z_rep = await async_client.reports.get_z_report_by_place(
                place_ids=5224,
                start_at=1791676800,
                end_at=1791763199,
            )
            assert z_rep.by == "place"
            assert "Z-Report" in z_rep.html
