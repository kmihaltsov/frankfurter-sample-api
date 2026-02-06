"""Frankfurter API client with retry logic and caching."""

from datetime import date

import httpx
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from app.config import settings
from app.models import FrankfurterResponse
from app.services.cache_service import cache_service


class FrankfurterClient:
    """Client for interacting with the Frankfurter API."""

    def __init__(self):
        self._base_url = settings.FRANKFURTER_BASE_URL
        self._timeout = settings.FRANKFURTER_TIMEOUT

    def _build_cache_key(self, start_date: date, end_date: date) -> str:
        """Build cache key for a date range."""
        return f"fx:{start_date}:{end_date}"

    @retry(
        stop=stop_after_attempt(settings.RETRY_ATTEMPTS),
        wait=wait_exponential(
            multiplier=settings.RETRY_WAIT_SECONDS,
            max=settings.RETRY_MAX_WAIT_SECONDS,
        ),
        retry=retry_if_exception_type((httpx.HTTPError, httpx.TimeoutException)),
        reraise=True,
    )
    async def _fetch_rates(self, start_date: date, end_date: date) -> dict:
        """Fetch rates from Frankfurter API with retry logic."""
        url = f"{self._base_url}/v1/{start_date}..{end_date}"
        params = {"base": "EUR", "symbols": "USD"}

        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()

    async def get_rates(
        self, start_date: date, end_date: date
    ) -> tuple[FrankfurterResponse, bool]:
        """Get exchange rates for a date range.

        Returns:
            Tuple of (FrankfurterResponse, api_available)
            api_available is True if data came from API, False if from cache
        """
        cache_key = self._build_cache_key(start_date, end_date)

        # Check cache first
        cached = cache_service.get(cache_key)
        if cached is not None:
            return FrankfurterResponse(**cached), True

        # Fetch from API
        data = await self._fetch_rates(start_date, end_date)

        # Store in cache
        cache_service.set(cache_key, data)

        return FrankfurterResponse(**data), True

    async def check_availability(self) -> bool:
        """Check if Frankfurter API is available."""
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{self._base_url}/v1/latest")
                return response.status_code == 200
        except (httpx.HTTPError, httpx.TimeoutException):
            return False


# Global client instance
frankfurter_client = FrankfurterClient()
