from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.repository.community import CommunityRepository
from src.schema.community import CommunityCreate, CommunityUpdate
from src.service.community_user import CommunityUserRepository
from uuid import UUID

class CommunityService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = CommunityRepository(self.db)

    def get_communities(self):
        return self.repo.get_all()

    def add_community(self, community: CommunityCreate):
        db_community = self.repo.add(community)
        return db_community
    
    def update_community(self, id: UUID, community: CommunityUpdate):
        db_community = self.repo.update(id, community)
        return db_community

    def delete_community(self, id: UUID):
        response = self.repo.delete_by_id(id)
        return response
    
    def add_moderator(self, community_id: UUID, user_id: UUID):
        member = CommunityUserRepository.user_in_community(community_id, user_id)
        if  not member:
            raise HTTPException(status_code=404, detail="user is not a member")
        else:
            return self.repo.add_moderator(member)

    def add_moderator(self, community_id: UUID, user_id: UUID):
        member = CommunityUserRepository.user_in_community(community_id, user_id)
        if  not member:
            raise HTTPException(status_code=404, detail="user is not a member")
        else:
            return self.repo.remove_moderator(member)