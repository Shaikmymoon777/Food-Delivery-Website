from datetime import datetime
from backend.schemas.base import CamelModel

class SessionCreate(CamelModel):
    email: str
    password: str

class SessionOut(CamelModel):
    id: int
    account_id: int
    token: str
    role: str
    created_at: datetime
    expires_at: datetime
