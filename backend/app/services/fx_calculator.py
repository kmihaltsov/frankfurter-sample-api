"""FX rate calculations and transformations."""

from dataclasses import dataclass
from datetime import date

from app.models import DailyRate, FrankfurterResponse
from app.utils.safe_math import calculate_pct_change


@dataclass
class Totals:
    """Internal totals structure for calculations."""

    start_rate: float
    end_rate: float
    total_pct_change: float | None
    mean_rate: float


class FXCalculator:
    """Service for calculating FX rate statistics."""

    def calculate_daily_rates(self, response: FrankfurterResponse) -> list[DailyRate]:
        """Calculate daily rates with percentage changes.

        Args:
            response: Frankfurter API response with rates

        Returns:
            List of DailyRate objects sorted by date
        """
        if not response.rates:
            return []

        # Sort dates
        sorted_dates = sorted(response.rates.keys())

        # Build daily rates
        daily_rates: list[DailyRate] = []
        prev_rate: float | None = None

        for date_str in sorted_dates:
            rate_data = response.rates[date_str]
            rate = rate_data.get("USD", 0.0)
            rate_date = date.fromisoformat(date_str)

            pct_change = None
            if prev_rate is not None:
                pct_change = calculate_pct_change(prev_rate, rate)

            daily_rates.append(
                DailyRate(date=rate_date, rate=rate, pct_change=pct_change)
            )
            prev_rate = rate

        return daily_rates

    def calculate_totals_from_response(self, response: FrankfurterResponse) -> Totals:
        """Calculate summary totals directly from response."""
        if not response.rates:
            return Totals(
                start_rate=0.0,
                end_rate=0.0,
                total_pct_change=None,
                mean_rate=0.0,
            )

        sorted_dates = sorted(response.rates.keys())
        rates = [response.rates[d].get("USD", 0.0) for d in sorted_dates]

        start_rate = rates[0]
        end_rate = rates[-1]

        return Totals(
            start_rate=start_rate,
            end_rate=end_rate,
            total_pct_change=calculate_pct_change(start_rate, end_rate),
            mean_rate=sum(rates) / len(rates),
        )


# Global calculator instance
fx_calculator = FXCalculator()
