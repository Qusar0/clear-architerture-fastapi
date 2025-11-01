import redis.asyncio as redis
from functools import lru_cache

from src.core.config import settings


@lru_cache
def get_redis_client() -> redis.Redis:
    """Создаёт кешируемый Redis клиент.

    Returns:
        redis.Redis: кешируемый Redis клиент
    """
    return redis.from_url(
        url=settings.REDIS_URL,
        decode_responses=True,
        encoding='utf-8'
    )