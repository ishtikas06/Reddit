from sqlalchemy.orm import Session
from fastapi import HTTPException
from uuid import UUID
from src.repository.user import UserRepository
from src.schema.user import UserCreate, UserUpdate, UserCommunityLink, UserInCommunity
from src.schema.community import CommunityBase
from src.utils.utilty import hash_password

class UserService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(self.db)

    def register(self, user: UserCreate):
        db_user = self.repo.get_user_by_email(user.email)
        if db_user:
            raise HTTPException(status_code=401, detail= "user already exist")
        else:
            user.password = hash_password(user.password)
            db_user = self.repo.add(user)
            return db_user
    
    def get_all_users(self):
        db_users = self.repo.get_all()
        return db_users
    
    def get_by_id(self, id: UUID):
        db_user = self.repo.get_user_by_id(id)
        if not db_user:
            raise HTTPException(status_code=404, detail="User doesn't exist")

        all_links = self.repo.get_user_community_links(db_user.id)

        current = [
            UserCommunityLink(
                community=CommunityBase.model_validate(link.community),
                is_member=link.is_member,
                reason_to_leave=link.reason_to_leave
            )
            for link in all_links if link.is_member
        ]

        previous = [
            UserCommunityLink(
                community=CommunityBase.model_validate(link.community),
                is_member=link.is_member,
                reason_to_leave=link.reason_to_leave
            )
            for link in all_links if not link.is_member
        ]

        db_user.current_communities = current
        db_user.previous_communities = previous

        return db_user


 
    def update(self, id: UUID, user: UserUpdate):
        db_user = self.repo.get_user_by_id(id)
        if not db_user:
            raise HTTPException(status_code=404, detail= "user doesn't exist")
        else:
            if user.password is not None:
                user.password = hash_password(user.password)
            self.repo.update(user, db_user)
            return db_user

    def delete(self, id: UUID):
        self.repo.delete(id)