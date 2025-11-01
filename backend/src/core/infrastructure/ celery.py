import os
from celery import Celery
from celery.signals import setup_logging


celery_app = Celery(
    'src.core.infrastructure',
    broker=os.getenv('CELERY_BROKER_URL'),
    backend=os.getenv('CELERY_RESULT_BACKEND')
)


@setup_logging.connect
def config_loggers(*args, **kwargs):
    """Настраивает кастомное логгирование."""
    from logging.config import dictConfig
    from src.core.infrastructure.logging_setup import LOGGING_CONFIG

    dictConfig(LOGGING_CONFIG)


celery_app.autodiscover_tasks(['src.vacancies.presentation.tasks'])