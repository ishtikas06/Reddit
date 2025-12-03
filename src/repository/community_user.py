from sqlalchemy.orm import Session
from src.models.community_user import CommunityUser
from uuid import UUID

class CommunityUserRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, community_id: UUID, user_id: UUID):
        membership = CommunityUser(user_id=user_id, community_id=community_id)
        self.db.add(membership)
        self.db.commit()

    def user_in_community(self, community_id: UUID, user_id):
        existing = self.db.query(CommunityUser).filter_by(
        user_id=user_id, community_id=community_id).first()
        return existing
    
    def delete(self, user: CommunityUser, reason: str):
        user.reason_to_leave = reason
        user.is_member = False
        self.db.commit()