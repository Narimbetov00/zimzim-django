"""User and staff schemas for ZimZim API."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Union
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema, PaginatedResponse


class UserRole(BaseSchema):
    """Role definition for a user."""

    id: Optional[int] = None
    name: Optional[str] = None
    role: Optional[str] = None
    title: Optional[str] = None
    user_id: Optional[int] = None


class RolePermission(BaseSchema):
    """Permission assigned to a role."""

    role: Optional[str] = None
    permissions: Optional[List[Union[str, int, Any]]] = Field(default_factory=list)


class Organization(BaseSchema):
    """Organization attached to user."""

    id: Optional[int] = None
    name: Optional[str] = None
    title: Optional[str] = None


class Storage(BaseSchema):
    """Storage or warehouse attached to user."""

    id: Optional[int] = None
    name: Optional[str] = None
    organization_id: Optional[int] = None


class UserFile(BaseSchema):
    """File attachment (avatar, photo) for user."""

    id: Optional[int] = None
    url: Optional[str] = None
    path: Optional[str] = None


class User(BaseSchema):
    """User entity in ZimZim."""

    id: int
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    login: Optional[str] = None
    address: Optional[str] = None
    company_name: Optional[str] = None
    lat: Optional[Union[float, str]] = None
    lon: Optional[Union[float, str]] = None
    file_id: Optional[int] = None
    type: Optional[int] = None
    status: Optional[Union[str, int]] = None
    role_id: Optional[int] = None
    role: Optional[Union[UserRole, Dict[str, Any]]] = None
    roles: Optional[List[Union[RolePermission, Dict[str, Any]]]] = Field(default_factory=list)
    file: Optional[Union[UserFile, Dict[str, Any]]] = None
    organizations: Optional[List[Organization]] = Field(default_factory=list)
    storages: Optional[List[Storage]] = Field(default_factory=list)
    organization_id: Optional[int] = None
    is_main_print: Optional[Union[int, bool]] = None
    printer_ip_address: Optional[str] = None
    device_id: Optional[str] = None
    is_visible_cashier: Optional[Union[int, bool]] = None
    telegram_chat_id: Optional[Union[str, int]] = None
    can_remove_dish: Optional[Union[int, bool]] = None
    percent: Optional[Union[str, float]] = None
    payment_type: Optional[str] = None
    guarantee: Optional[Union[str, float]] = None
    salary: Optional[Union[str, float]] = None
    working_days: Optional[int] = None
    working_hours: Optional[int] = None
    creator_id: Optional[int] = None
    can_close_account: Optional[Union[int, bool]] = None
    open_cash_drawer_after_payment: Optional[Union[int, bool]] = None
    can_make_takeaway_at_table: Optional[Union[int, bool]] = None
    can_view_closed_orders: Optional[Union[int, bool]] = None
    can_get_lead: Optional[Union[int, bool]] = None
    can_change_order_type: Optional[Union[int, bool]] = None
    can_change_marking_code: Optional[Union[int, str, bool]] = None
    participates_in_rating: Optional[Union[int, bool]] = None
    birth_date: Optional[str] = None
    external_user_uuid: Optional[str] = None
    department_id: Optional[int] = None
    c_id: Optional[Union[int, str]] = None
    rfid_id: Optional[Union[int, str]] = None
    lang: Optional[str] = None
    mobile_phone: Optional[str] = None
    print_socket: Optional[Union[int, bool]] = None
    print_cancel: Optional[Union[int, bool]] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    deleted_at: Optional[str] = None


class UserPaginationMeta(BaseSchema):
    """Pagination metadata if returned by ZimZim."""

    current_page: Optional[int] = None
    from_: Optional[int] = Field(default=None, alias="from")
    last_page: Optional[int] = None
    per_page: Optional[int] = None
    to: Optional[int] = None
    total: Optional[int] = None


class UserListResponse(BaseSchema):
    """Response payload for user list endpoint."""

    data: List[User] = Field(default_factory=list)
    meta: Optional[UserPaginationMeta] = None
    total: Optional[int] = None


class UserAllListResponse(PaginatedResponse[User]):
    """Response payload for user/all paginated endpoint."""
    pass

