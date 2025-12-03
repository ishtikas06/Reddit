from pydantic import BaseModel
from typing import Optional
from src.schema.community import CommunityBase
from uuid import UUID

class CommunityUser(BaseModel):
    id: UUID
    user_id: UUID
    community_id: UUID
    is_moderator: bool

class LeaveCommunityRequest(BaseModel):
    community_id: UUID
    reason_to_leave: str

class UserCommunityLink(BaseModel):
    community: CommunityBase
    is_member: bool
    reason_to_leave: Optional[str] = None

    class Config:
        from_attributes = True 