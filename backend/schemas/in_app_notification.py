from datetime import datetime
from backend.schemas.base import CamelModel

class InAppNotificationOut(CamelModel):
    id: int
    title: str
    content: str
    created_at: datetime
