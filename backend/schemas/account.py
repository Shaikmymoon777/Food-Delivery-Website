from datetime import datetime
from backend.schemas.base import CamelModel

class AccountRegister(CamelModel):
    email: str
    password: str

class AccountTrainer(CamelModel):
    email: str
    password: str

class AccountUpdate(CamelModel):
    email: str | None = None

class PasswordResetRequest(CamelModel):
    email: str

class PasswordResetResponse(CamelModel):
    message: str

class ChangePasswordRequest(CamelModel):
    current_password: str
    new_password: str

class ChangePasswordResponse(CamelModel):
    id: int
    message: str

class AccountOut(CamelModel):
    id: int
    email: str
    role: str
    status: str
    created_at: datetime

class AccountReactivateRequest(CamelModel):
    email: str
    password: str

class AccountStatusResponse(CamelModel):
    id: int
    status: str
    message: str
