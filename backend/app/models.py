"""Pydantic models for request/response validation."""

from datetime import date
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class BreakdownType(str, Enum):
    """Breakdown type for summary endpoint."""

    DAY = "day"
    NONE = "none"


class DailyRate(BaseModel):
    """Daily exchange rate with percentage change."""

    date: date
    rate: float
    pct_change: float | None = None


class SummaryResponse(BaseModel):
    """Response model for /summary endpoint."""

    start: date
    end: date
    from_: str = Field(default="EUR", alias="from")
    to: str = "USD"
    start_rate: float
    end_rate: float
    total_pct_change: float | None = None
    mean_rate: float
    days: list[DailyRate] | None = None

    model_config = ConfigDict(populate_by_name=True)


class HealthResponse(BaseModel):
    """Response model for /health endpoint."""

    status: str = "ok"
    api_available: bool
    fallback_available: bool
    cache_entries: int
    cache_max_size: int


class FrankfurterResponse(BaseModel):
    """Model for Frankfurter API response."""

    amount: float = 1.0
    base: str
    start_date: date
    end_date: date
    rates: dict[str, dict[str, float]] = Field(default_factory=dict)
