from datetime import datetime
from backend.schemas.base import CamelModel

class JobRunRequest(CamelModel):
    now: datetime | None = None

class JobRunResponse(CamelModel):
    job: str
    processed: int
    sent: int
    failed: int
