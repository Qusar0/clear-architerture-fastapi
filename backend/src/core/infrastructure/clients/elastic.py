from functools import lru_cache
from elasticsearch import AsyncElasticsearch

from src.core.config import settings


@lru_cache
def get_elastic_client() -> AsyncElasticsearch:
    """Создаёт кешируемый Elastic клиент.

    Returns:
        AsyncElasticsearch: кешируемый Elastic клиент
    """
    return AsyncElasticsearch(settings.ELASTICSEARCH_HOSTS)