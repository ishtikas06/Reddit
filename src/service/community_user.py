from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.repository.community_user import CommunityUserRepository
from src.schema.community_user import LeaveCommunityRequest
from uuid import UUID

class CommunityUserSrvice:
    def __init__(self, db: Session):
        self.db = db
        self.repo = CommunityUserRepository(self.db)

    def join_community(self, community_id: UUID, user_id: UUID):
        existing = self.repo.user_in_community(community_id, user_id)
        if existing:
            raise HTTPException(status_code=401, detail="user is already a member")
        else:
            self.repo.add(community_id, user_id)
            return True
        
    def leave_community(self, leave_request: LeaveCommunityRequest, user_id: UUID):
        existing_user = self.repo.user_in_community(leave_request.community_id, user_id)
        if not existing_user:
            if not existing_user.is_member:
                raise HTTPException(status_code=404, detail="user is not a member")
        else:
            if not existing_user.is_member:
                raise HTTPException(status_code=404, detail="user is not a member")
            self.repo.delete(existing_user, leave_request.reason_to_leave)
            return True
