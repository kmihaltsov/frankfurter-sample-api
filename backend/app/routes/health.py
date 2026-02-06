"""Health check endpoint."""

from fastapi import APIRouter

from app.models import HealthResponse
from app.services.cache_service import cache_service
from app.services.fallback_service import fallback_service
from app.services.frankfurter_client import frankfurter_client

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Check API health status.

    Returns availability of API and fallback, plus cache status.
    """
    api_available = await frankfurter_client.check_availability()
    fallback_available = fallback_service.is_available()

    return HealthResponse(
        status="ok",
        api_available=api_available,
        fallback_available=fallback_available,
        cache_entries=cache_service.size,
        cache_max_size=cache_service.max_size,
    )
