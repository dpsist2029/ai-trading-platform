from app.scheduler.celery_app import celery_app


@celery_app.task(name="market.refresh")
def refresh_market_data() -> dict[str, str]:
    return {"status": "queued"}


@celery_app.task(name="models.retrain")
def retrain_models() -> dict[str, str]:
    return {"status": "queued"}
