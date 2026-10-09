"""Base service definition for ZimZim API modules."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Union

from zimzim_django.conf import settings
from zimzim_django.transport.async_transport import AsyncTransport
from zimzim_django.transport.sync_transport import SyncTransport


class BaseService:
    """Base synchronous service."""

    def __init__(self, transport: SyncTransport) -> None:
        self.transport = transport

    @staticmethod
    def to_timestamp(val: Union[int, float, datetime, date]) -> int:
        """Convert datetime, date or number to unix timestamp integer."""
        if isinstance(val, (int, float)):
            return int(val)
        if isinstance(val, datetime):
            return int(val.timestamp())
        if isinstance(val, date):
            dt = datetime.combine(val, datetime.min.time())
            return int(dt.timestamp())
        raise ValueError(f"Unsupported timestamp value: {val}")


class BaseAsyncService:
    """Base asynchronous service."""

    def __init__(self, transport: AsyncTransport) -> None:
        self.transport = transport

    @staticmethod
    def to_timestamp(val: Union[int, float, datetime, date]) -> int:
        """Convert datetime, date or number to unix timestamp integer."""
        return BaseService.to_timestamp(val)
