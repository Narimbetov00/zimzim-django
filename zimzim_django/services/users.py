"""User management service implementations."""

from __future__ import annotations

from typing import Any, Dict, Optional, Union

from zimzim_django.schemas.users import User, UserAllListResponse, UserListResponse
from zimzim_django.services.base import BaseAsyncService, BaseService


class UserService(BaseService):
    """Synchronous user and staff service."""

    ENDPOINT = "api/v1/app/user"
    ALL_ENDPOINT = "api/v1/app/user/all"

    def get_users(
        self,
        include: str = "file,role,organizations,storages",
        per_page: int = 50,
        sort: str = "id",
        role: Optional[str] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_filters: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> UserListResponse:
        """Retrieve list of users with optional filtering by role."""
        params: Dict[str, Any] = {
            "include": include,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if role:
            params["filter[role.role]"] = role

        if extra_filters:
            params.update(extra_filters)

        data = self.transport.request(
            method="GET",
            path=self.ENDPOINT,
            params=params,
        )

        if raw:
            return data  # type: ignore

        if isinstance(data, list):
            return UserListResponse(data=[User.model_validate(u) for u in data])
        elif isinstance(data, dict):
            if "data" in data and isinstance(data["data"], list):
                return UserListResponse(
                    data=[User.model_validate(u) for u in data["data"]],
                    total=data.get("total") or len(data["data"]),
                )
            return UserListResponse.model_validate(data)

        return UserListResponse()

    def get_all_users(
        self,
        role: Optional[str] = None,
        user_type: Optional[int] = 1,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_filters: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve paginated users from user/all with role and type filters."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "_l": lang,
            "_f": format_type,
        }
        if role:
            params["filter[role.role]"] = role
        if user_type is not None:
            params["filter[type]"] = user_type
        if sort:
            params["sort"] = sort
        if extra_filters:
            params.update(extra_filters)

        data = self.transport.request(
            method="GET",
            path=self.ALL_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return UserAllListResponse.model_validate(data)
        elif isinstance(data, list):
            return UserAllListResponse(data=[User.model_validate(u) for u in data])
        return UserAllListResponse()

    def get_cashiers(self, **kwargs: Any) -> UserListResponse:
        """Retrieve all users with role 'cashier'."""
        return self.get_users(role="cashier", **kwargs)

    def get_couriers(self, **kwargs: Any) -> UserListResponse:
        """Retrieve all users with role 'courier'."""
        return self.get_users(role="courier", **kwargs)

    def get_waiters(self, **kwargs: Any) -> UserListResponse:
        """Retrieve all users with role 'waiter'."""
        return self.get_users(role="waiter", **kwargs)

    def get_kitcheners(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all kitcheners/chefs via user/all endpoint."""
        return self.get_all_users(role="kitchener", page=page, per_page=per_page, sort=sort, **kwargs)

    def get_all_cashiers(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all cashiers with full permissions and roles via user/all endpoint."""
        return self.get_all_users(role="cashier", page=page, per_page=per_page, sort=sort, **kwargs)

    def get_all_waiters(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all waiters with full permissions and roles via user/all endpoint."""
        return self.get_all_users(role="waiter", page=page, per_page=per_page, sort=sort, **kwargs)

    def get_all_couriers(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all couriers with full permissions and roles via user/all endpoint."""
        return self.get_all_users(role="courier", page=page, per_page=per_page, sort=sort, **kwargs)

    def get_user_by_id(self, user_id: int, **kwargs: Any) -> Optional[User]:
        """Fetch a specific user by identifier."""
        data = self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{user_id}",
            params={"include": "file,role,organizations,storages", "_f": "json", "_l": "en"},
        )
        if isinstance(data, dict):
            user_data = data.get("data") or data
            return User.model_validate(user_data)
        return None


class AsyncUserService(BaseAsyncService):
    """Asynchronous user and staff service."""

    ENDPOINT = "api/v1/app/user"
    ALL_ENDPOINT = "api/v1/app/user/all"

    async def get_users(
        self,
        include: str = "file,role,organizations,storages",
        per_page: int = 50,
        sort: str = "id",
        role: Optional[str] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_filters: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> UserListResponse:
        """Retrieve list of users asynchronously."""
        params: Dict[str, Any] = {
            "include": include,
            "per_page": per_page,
            "sort": sort,
            "_l": lang,
            "_f": format_type,
        }
        if role:
            params["filter[role.role]"] = role

        if extra_filters:
            params.update(extra_filters)

        data = await self.transport.request(
            method="GET",
            path=self.ENDPOINT,
            params=params,
        )

        if raw:
            return data  # type: ignore

        if isinstance(data, list):
            return UserListResponse(data=[User.model_validate(u) for u in data])
        elif isinstance(data, dict):
            if "data" in data and isinstance(data["data"], list):
                return UserListResponse(
                    data=[User.model_validate(u) for u in data["data"]],
                    total=data.get("total") or len(data["data"]),
                )
            return UserListResponse.model_validate(data)

        return UserListResponse()

    async def get_all_users(
        self,
        role: Optional[str] = None,
        user_type: Optional[int] = 1,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        lang: str = "en",
        format_type: str = "json",
        extra_filters: Optional[Dict[str, Any]] = None,
        raw: bool = False,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve paginated users from user/all asynchronously."""
        params: Dict[str, Any] = {
            "page": page,
            "per_page": per_page,
            "_l": lang,
            "_f": format_type,
        }
        if role:
            params["filter[role.role]"] = role
        if user_type is not None:
            params["filter[type]"] = user_type
        if sort:
            params["sort"] = sort
        if extra_filters:
            params.update(extra_filters)

        data = await self.transport.request(
            method="GET",
            path=self.ALL_ENDPOINT,
            params=params,
        )
        if raw:
            return data
        if isinstance(data, dict):
            return UserAllListResponse.model_validate(data)
        elif isinstance(data, list):
            return UserAllListResponse(data=[User.model_validate(u) for u in data])
        return UserAllListResponse()

    async def get_cashiers(self, **kwargs: Any) -> UserListResponse:
        """Retrieve all users with role 'cashier' asynchronously."""
        return await self.get_users(role="cashier", **kwargs)

    async def get_couriers(self, **kwargs: Any) -> UserListResponse:
        """Retrieve all users with role 'courier' asynchronously."""
        return await self.get_users(role="courier", **kwargs)

    async def get_waiters(self, **kwargs: Any) -> UserListResponse:
        """Retrieve all users with role 'waiter' asynchronously."""
        return await self.get_users(role="waiter", **kwargs)

    async def get_kitcheners(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all kitcheners/chefs via user/all endpoint asynchronously."""
        return await self.get_all_users(role="kitchener", page=page, per_page=per_page, sort=sort, **kwargs)

    async def get_all_cashiers(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all cashiers with full permissions and roles via user/all endpoint asynchronously."""
        return await self.get_all_users(role="cashier", page=page, per_page=per_page, sort=sort, **kwargs)

    async def get_all_waiters(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all waiters with full permissions and roles via user/all endpoint asynchronously."""
        return await self.get_all_users(role="waiter", page=page, per_page=per_page, sort=sort, **kwargs)

    async def get_all_couriers(
        self,
        page: int = 1,
        per_page: int = 15,
        sort: Optional[str] = None,
        **kwargs: Any,
    ) -> Union[UserAllListResponse, Dict[str, Any]]:
        """Retrieve all couriers with full permissions and roles via user/all endpoint asynchronously."""
        return await self.get_all_users(role="courier", page=page, per_page=per_page, sort=sort, **kwargs)

    async def get_user_by_id(self, user_id: int, **kwargs: Any) -> Optional[User]:
        """Fetch a specific user by identifier asynchronously."""
        data = await self.transport.request(
            method="GET",
            path=f"{self.ENDPOINT}/{user_id}",
            params={"include": "file,role,organizations,storages", "_f": "json", "_l": "en"},
        )
        if isinstance(data, dict):
            user_data = data.get("data") or data
            return User.model_validate(user_data)
        return None

