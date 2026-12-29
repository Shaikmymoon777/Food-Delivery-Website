import smtplib
from email.message import EmailMessage
from backend.config import settings
from backend.integrations import outbox
import logging

logger = logging.getLogger(__name__)

def _send_email(to_email: str, subject: str, content: str):
    try:
        outbox.require_config("email", "SMTP_HOST")
        msg = EmailMessage()
        msg.set_content(content)
        msg["Subject"] = subject
        msg["From"] = settings.MAIL_FROM
        msg["To"] = to_email

        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.send_message(msg)
    except outbox.IntegrationNotConfiguredError as e:
        logger.warning(str(e))
    except Exception as e:
        logger.error(f"Failed to send email to {to_email}: {e}")

def send_trainer_invitation_notification(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "trainer_invitation_notification")
        return
    _send_email(email, "Trainer Invitation", "You have been invited as a trainer.")

def send_password_reset_link(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "password_reset_link")
        return
    _send_email(email, "Password Reset", "Here is your password reset link.")

def send_password_changed_notification(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "password_changed_notification")
        return
    _send_email(email, "Password Changed", "Your password has been changed successfully.")

def send_account_deactivated_notification(email: str):
    if settings.ENVIRONMENT == "test":
        outbox.record("email", email, "account_deactivated_notification")
        return
    _send_email(email, "Account Deactivated", "Your account has been deactivated.")
