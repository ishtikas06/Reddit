from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from src.models.user import User
from src.schema.user import UserCreate, UserUpdate, UserResponse, UserInCommunity
from src.models.community_user import CommunityUser

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, user: UserCreate):
        db_user = User(name = user.name,
                        email = user.email,
                        username = user.username,
                        password = user.password,
                        role_id = user.role_id,
                        is_active = True
                        )
    
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def get_all(self):
        db_users = self.db.query(User).all()
        return db_users
    
    def get_user_by_id(self, id: UUID) -> UserInCommunity:
        return self.db.query(User).filter(User.id == id).first()
    
    def get_user_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()
    
    def get_user_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()
    
    def update(self, user: UserUpdate, db_user: UserResponse):
        if user.name is not None:
            db_user.name = user.name
        if user.email is not None:
            db_user.email = user.email
        if user.username is not None:
            db_user.username = user.username
        if user.password is not None:
            db_user.password = user.password
        if user.is_active is not None:
            db_user.is_active = user.is_active

        self.db.commit()
        self.db.refresh(db_user)
        return db_user  

    def delete(self, id: UUID):
        db_user = self.db.query(User).filter(User.id == id).first()
        self.db.delete(db_user)
        self.db.commit()

    def get_user_community_links(self, user_id: UUID) -> List[CommunityUser]:
        return (self.db.query(CommunityUser)
            .filter(CommunityUser.user_id == user_id).all())