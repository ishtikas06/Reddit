from pydantic import BaseModel, EmailStr
from typing import Optional, List
from uuid import UUID
from src.schema.community_user import UserCommunityLink

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    username: str
    password: str
    role_id: UUID
    is_active: bool

class UserResponse(UserCreate):
    id: UUID

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    password: Optional[str] = None
    role_id: Optional[UUID] = None
    is_active : bool

class UserLogin(BaseModel):
    username: str
    password: str

class UserInCommunity(BaseModel):
    id: UUID
    name: str
    email: str
    username: str
    role_id: UUID
    is_active: bool
    current_communities: List[UserCommunityLink] = []
    previous_communities: List[UserCommunityLink] = []

    class Config:
        from_attributes = True