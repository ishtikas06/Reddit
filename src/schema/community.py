from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID

class CommunityCreate(BaseModel):
    title: str
    description: str
    created_at: datetime
    updated_at: datetime

class CommunityResponse(CommunityCreate):
    id: UUID

class CommunityUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    updated_at: datetime

class CommunityBase(BaseModel):
    id: UUID
    title: str

    class Config:
        from_attributes = True
