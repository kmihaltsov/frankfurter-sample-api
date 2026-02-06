"""Summary endpoint for FX rate data."""

from datetime import date

from fastapi import APIRouter, Query

from app.models import BreakdownType, SummaryResponse
from app.services.fallback_service import fallback_service
from app.services.frankfurter_client import frankfurter_client
from app.services.fx_calculator import fx_calculator

router = APIRouter()


@router.get("/summary", response_model=SummaryResponse)
async def get_summary(
    start: date = Query(..., description="Start date (YYYY-MM-DD)"),
    end: date = Query(..., description="End date (YYYY-MM-DD)"),
    breakdown: BreakdownType = Query(
        BreakdownType.NONE, description="Breakdown type: 'day' or 'none'"
    ),
) -> SummaryResponse:
    """Get FX rate summary for a date range.

    Returns EUR→USD exchange rate data with optional daily breakdown.
    """
    # Try to fetch from API, fall back to local data
    try:
        fx_response, _ = await frankfurter_client.get_rates(start, end)
    except Exception:
        fx_response = fallback_service.get_rates(start, end)

    # Calculate daily rates only if needed
    days = None
    if breakdown == BreakdownType.DAY:
        days = fx_calculator.calculate_daily_rates(fx_response)

    totals = fx_calculator.calculate_totals_from_response(fx_response)

    return SummaryResponse(
        start=start,
        end=end,
        start_rate=totals.start_rate,
        end_rate=totals.end_rate,
        total_pct_change=totals.total_pct_change,
        mean_rate=totals.mean_rate,
        days=days,
    )
