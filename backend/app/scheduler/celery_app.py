from celery import Celery

from app.core import get_settings

settings = get_settings()
celery_app = Celery(
    "ai_trading_platform",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["app.scheduler.tasks"],
)
celery_app.conf.timezone = "UTC"
