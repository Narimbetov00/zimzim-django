"""Statistics schemas for ZimZim API."""

from __future__ import annotations

from typing import Any, Dict, Optional
from pydantic import Field

from zimzim_django.schemas.common import BaseSchema


class DebtorCreditorAmount(BaseSchema):
    """Debtor and creditor breakdown for a currency."""

    debtor: Optional[float] = 0
    creditor: Optional[float] = 0


class DebtorCreditor(BaseSchema):
    """Debtor / creditor balances across currencies."""

    uzs: Optional[DebtorCreditorAmount] = None


class StatisticsPeriodMetrics(BaseSchema):
    """Metrics for current or previous reporting period."""

    date: Optional[str] = None
    operating_profit: Optional[float] = 0
    social_profit: Optional[float] = 0
    orders: Optional[float] = 0
    sales: Optional[float] = 0
    cashboxes: Optional[float] = 0
    cashRegister: Optional[float] = Field(default=0, alias="cashRegister")
    inputTransactions: Optional[float] = Field(default=0, alias="inputTransactions")
    outputTransactions: Optional[float] = Field(default=0, alias="outputTransactions")
    inputProducts: Optional[float] = Field(default=0, alias="inputProducts")
    outputProducts: Optional[float] = Field(default=0, alias="outputProducts")
    storage: Optional[float] = 0
    commonTransactions: Optional[float] = Field(default=0, alias="commonTransactions")
    debtorCreditor: Optional[DebtorCreditor] = Field(default=None, alias="debtorCreditor")
    bank: Optional[float] = 0
    bankHistory: Optional[float] = Field(default=0, alias="bankHistory")


class StatisticsPercentage(BaseSchema):
    """Growth/change percentage metrics."""

    operating_profit: Optional[float] = 0
    social_profit: Optional[float] = 0
    orders: Optional[float] = 0
    sales: Optional[float] = 0
    cashboxes: Optional[float] = 0
    inputTransactions: Optional[float] = Field(default=0, alias="inputTransactions")
    outputTransactions: Optional[float] = Field(default=0, alias="outputTransactions")
    inputProducts: Optional[float] = Field(default=0, alias="inputProducts")
    outputProducts: Optional[float] = Field(default=0, alias="outputProducts")
    commonTransactions: Optional[float] = Field(default=0, alias="commonTransactions")
    bank: Optional[float] = 0
    bankHistory: Optional[float] = Field(default=0, alias="bankHistory")


class MainStatisticsResponse(BaseSchema):
    """Response structure for /api/v1/app/statistics/main."""

    current: Optional[StatisticsPeriodMetrics] = None
    previous: Optional[StatisticsPeriodMetrics] = None
    percentage: Optional[StatisticsPercentage] = None


class SalesDetailResponse(BaseSchema):
    """Response structure for /api/v1/app/statistics/detail?key=salesDetail."""

    cash: Optional[str] = Field(default=None, alias="НАК", description="Naqd pul to'lovlari")
    uzum: Optional[str] = Field(default=None, alias="UZUM")
    yandex: Optional[str] = Field(default=None, alias="YANDEX")
    uzcard: Optional[str] = Field(default=None, alias="UZCARD")
    humo: Optional[str] = Field(default=None, alias="HUMO")
    click: Optional[str] = Field(default=None, alias="CLICK")
    raw_details: Dict[str, Any] = Field(default_factory=dict, description="All raw key-values returned")
