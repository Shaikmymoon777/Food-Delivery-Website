from backend.schemas.base import CamelModel

class UserProfileCreate(CamelModel):
    full_name: str
    phone_number: str | None = None

class UserProfileUpdate(CamelModel):
    full_name: str | None = None
    phone_number: str | None = None

class UserProfileOut(CamelModel):
    id: int
    account_id: int
    full_name: str
    phone_number: str | None = None

class UserProfileWithRoleOut(CamelModel):
    id: int
    account_id: int
    full_name: str
    email: str
    phone_number: str | None = None
    role: str
