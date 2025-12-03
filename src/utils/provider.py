from fastapi import Depends
from sqlalchemy.orm import Session
from src.service.community import CommunityService
from src.service.user import UserService
from src.service.community_user import CommunityUserSrvice
from src.service.posts import PostService
from src.db.database import get_db

def get_community_service(db: Session = Depends(get_db)) -> CommunityService:
    return CommunityService(db)

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

def get_community_user_service(db: Session = Depends(get_db)) -> CommunityUserSrvice:
    return CommunityUserSrvice(db)

def get_post_service(db: Session = Depends(get_db)) -> PostService:
    return PostService(db)
