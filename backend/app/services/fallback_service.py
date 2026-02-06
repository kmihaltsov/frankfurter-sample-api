"""Local JSON fallback service for FX rates."""

import json
from datetime import date
from pathlib import Path

from app.config import settings
from app.models import FrankfurterResponse


class FallbackService:
    """Service for reading fallback FX data from local JSON file."""

    def __init__(self, data_path: str = settings.FALLBACK_DATA_PATH):
        self._data_path = Path(data_path)
        self._data: dict | None = None

    def _load_data(self) -> dict:
        """Load data from JSON file."""
        if self._data is None:
            with open(self._data_path) as f:
                self._data = json.load(f)
        return self._data

    def is_available(self) -> bool:
        """Check if fallback data file exists and is readable."""
        try:
            return self._data_path.exists() and self._data_path.is_file()
        except Exception:
            return False

    def get_rates(self, start_date: date, end_date: date) -> FrankfurterResponse:
        """Get rates from fallback data filtered by date range."""
        data = self._load_data()

        # Filter rates within date range
        filtered_rates = {}
        for date_str, rates in data.get("rates", {}).items():
            rate_date = date.fromisoformat(date_str)
            if start_date <= rate_date <= end_date:
                filtered_rates[date_str] = rates

        return FrankfurterResponse(
            amount=data.get("amount", 1.0),
            base=data.get("base", "EUR"),
            start_date=start_date,
            end_date=end_date,
            rates=filtered_rates,
        )


# Global fallback service instance
fallback_service = FallbackService()
