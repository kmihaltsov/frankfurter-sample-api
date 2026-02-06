"""TTL cache layer for FX rate data."""

from cachetools import TTLCache

from app.config import settings


class CacheService:
    """In-memory TTL cache for FX rate data."""

    def __init__(
        self,
        maxsize: int = settings.CACHE_MAX_SIZE,
        ttl: int = settings.CACHE_TTL_SECONDS,
    ):
        self._cache: TTLCache = TTLCache(maxsize=maxsize, ttl=ttl)

    def get(self, key: str) -> dict | None:
        """Get value from cache."""
        return self._cache.get(key)

    def set(self, key: str, value: dict) -> None:
        """Set value in cache."""
        self._cache[key] = value

    def clear(self) -> None:
        """Clear all cache entries."""
        self._cache.clear()

    @property
    def size(self) -> int:
        """Current number of entries in cache."""
        return len(self._cache)

    @property
    def max_size(self) -> int:
        """Maximum cache size."""
        return self._cache.maxsize


# Global cache instance
cache_service = CacheService()
