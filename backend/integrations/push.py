import os
import logging
import httpx
from backend.config import settings
from backend.integrations import outbox

logger = logging.getLogger(__name__)

def send_upcoming_class_push_reminder(trainer_id: int):
    if settings.ENVIRONMENT == "test":
        outbox.record("push", str(trainer_id), "send_upcoming_class_push_reminder")
        return

    push_url = os.getenv("PUSH_SERVICE_URL")
    push_key = os.getenv("PUSH_SERVICE_KEY")
    
    try:
        outbox.require_config("push", "PUSH_SERVICE_URL")
        outbox.require_config("push", "PUSH_SERVICE_KEY")
    except outbox.IntegrationNotConfiguredError as e:
        logger.error(f"Push integration not configured: {e}")
        return

    try:
        response = httpx.post(
            push_url,
            json={
                "to": str(trainer_id),
                "message": "send_upcoming_class_push_reminder"
            },
            headers={"Authorization": f"Bearer {push_key}"},
            timeout=5.0
        )
        response.raise_for_status()
    except Exception as e:
        logger.error(f"Failed to send push notification to trainer {trainer_id}: {e}")
