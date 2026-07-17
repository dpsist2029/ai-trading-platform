import structlog

logger = structlog.get_logger()


class NotificationService:
    async def send(self, channel: str, message: str, metadata: dict | None = None) -> None:
        logger.info("notification.sent", channel=channel, message=message, metadata=metadata or {})
