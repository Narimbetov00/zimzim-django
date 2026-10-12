"""Places and dining areas service implementations."""

from __future__ import annotations

from typing import Any, Dict, Optional, Union

from zimzim_django.schemas.places import Place, PlaceListResponse
from zimzim_django.services.base import BaseAsyncService, BaseService


class PlaceService(BaseService):
    """Synchronous places service."""

    ENDPOINT = "api/v1/app/places"

    def get_places(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[PlaceListResponse, Dict[str, Any]]:
        """Retrieve paginated list of restaurant places and tables."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "_l": lang,
            "_f": format_type,
        }
        if sort:
            params["sort"] = sort
        if extra_params:
            params.update(extra_params)

        data = self.transport.request(
            method="GET",
            path=self.ENDPOINT,
            params=params,
        )

        if raw:
            return data
        if isinstance(data, dict):
            return PlaceListResponse.model_validate(data)
        elif isinstance(data, list):
            return PlaceListResponse(data=[Place.model_validate(p) for p in data])
        return PlaceListResponse()

    def get_place_by_id(
        self,
        place_id: int,
        lang: str = "en",
        format_type: str = "json",
    ) -> Optional[Place]:
        """Fetch single place by identifier."""
        data = self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{place_id}",
            params={"_l": lang, "_f": format_type},
        )
        if isinstance(data, dict):
            place_data = data.get("data") or data
            return Place.model_validate(place_data)
        return None


class AsyncPlaceService(BaseAsyncService):
    """Asynchronous places service."""

    ENDPOINT = "api/v1/app/places"

    async def get_places(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_params: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[PlaceListResponse, Dict[str, Any]]:
        """Retrieve paginated list of restaurant places and tables asynchronously."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "_l": lang,
            "_f": format_type,
        }
        if sort:
            params["sort"] = sort
        if extra_params:
            params.update(extra_params)

        data = await self.transport.request(
            method="GET",
            path=self.ENDPOINT,
            params=params,
        )

        if raw:
            return data
        if isinstance(data, dict):
            return PlaceListResponse.model_validate(data)
        elif isinstance(data, list):
            return PlaceListResponse(data=[Place.model_validate(p) for p in data])
        return PlaceListResponse()

    async def get_place_by_id(
        self,
        place_id: int,
        lang: str = "en",
        format_type: str = "json",
    ) -> Optional[Place]:
        """Fetch single place by identifier asynchronously."""
        data = await self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{place_id}",
            params={"_l": lang, "_f": format_type},
        )
        if isinstance(data, dict):
            place_data = data.get("data") or data
            return Place.model_validate(place_data)
        return None
