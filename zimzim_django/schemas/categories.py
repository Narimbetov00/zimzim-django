"""Category and menu classification schemas for ZimZim API."""

from __future__ import annotations

from typing import Optional, Union
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema, PaginatedResponse


class Category(BaseSchema):
    """Menu category item."""

    id: int
    organization_id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    unit_id: Optional[int] = None
    parent_id: Optional[int] = None
    sort: Optional[int] = None
    type: Optional[int] = None
    status: Optional[int] = None
    created_at: Optional[Union[str, int]] = None
    updated_at: Optional[Union[str, int]] = None
    use_tip_price: Optional[Union[int, bool]] = None
    linking_code: Optional[str] = None
    file_id: Optional[int] = None
    online_menu_show: Optional[Union[int, bool]] = None
    is_service: Optional[Union[bool, int]] = None
    old_organization_id: Optional[int] = None
    deleted_at: Optional[str] = None


class CategoryListResponse(PaginatedResponse[Category]):
    """Paginated list of menu categories."""
    pass
