from backend.config import settings
from backend.integrations import outbox
import logging

logger = logging.getLogger(__name__)

def send_trainer_invitation_notification(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "trainer_invitation_notification")
        return
    try:
        outbox.require_config("email", "SMTP_HOST")
    except outbox.IntegrationNotConfiguredError as e:
        logger.warning(str(e))

def send_password_reset_link(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "password_reset_link")
        return
    try:
        outbox.require_config("email", "SMTP_HOST")
    except outbox.IntegrationNotConfiguredError as e:
        logger.warning(str(e))

def send_password_changed_notification(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "password_changed_notification")
        return
    try:
        outbox.require_config("email", "SMTP_HOST")
    except outbox.IntegrationNotConfiguredError as e:
        logger.warning(str(e))

def send_account_deactivated_notification(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "account_deactivated_notification")
        return
    try:
        outbox.require_config("email", "SMTP_HOST")
    except outbox.IntegrationNotConfiguredError as e:
        logger.warning(str(e))
