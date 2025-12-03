from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class PostCreate(BaseModel):
    title: str
    description: str
    total_votes: int
    community_id: UUID
    reported: int

class PostResponse(BaseModel):
    id: UUID
    posted_by: UUID
    created_at: datetime
    updated_at: datetime