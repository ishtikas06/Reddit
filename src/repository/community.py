from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.models.community import Community
from uuid import UUID
from datetime import datetime
from src.schema.community_user import CommunityUser

from src.schema.community import CommunityCreate, CommunityUpdate

class CommunityRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Community).all()

    def add(self, community: CommunityCreate):
        db_community = Community(
            title = community.title,
            description = community.description,
            created_at = datetime.now(),
            updated_at = datetime.now())
        self.db.add(db_community)
        self.db.commit()
        self.db.refresh(db_community)
        return db_community 

    def update(self, id: UUID, community: CommunityUpdate):
        db_community = self.db.query(Community).filter(Community.id == id).first()

        if community.title is not None:
            db_community.title = community.title
        if community.description is not None:
            db_community.description = community.description
        
        db_community.updated_at = datetime.now()

        self.db.commit()
        self.db.refresh(db_community)
        return db_community
    
    def delete_by_id(self, id: UUID):
        db_community = self.db.query(Community).filter(Community.id == id).first()

        self.db.delete(db_community)
        self.db.commit()

    def add_moderator(self, user: CommunityUser):
        user.is_moderator = True
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def remove_moderator(self, user: CommunityUser):
        user.is_moderator = False
        self.db.commit()
        self.db.refresh(user)
        return user