from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.models.community_user import CommunityUser
from src.models.role import Role
from src.repository.posts import PostRepository
from src.schema.post import PostCreate
from src.utils.constants import UserRole
from uuid import UUID

class PostService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = PostRepository(self.db)

    def create_post(self, post: PostCreate, current_user: dict):
        try:
            return self.repo.add(post, current_user["id"])
        except Exception as e:
            raise e
    
    def delete_post(self, post_id: UUID, current_user: dict):
        try:
            post = self.repo.get_by_id(post_id)
            if not post:
                raise HTTPException(status_code=404, detail="no post found")
            else:
                is_author = True if (str(post.posted_by) == current_user["id"]) else False
                role = self.db.query(Role).filter(Role.id == current_user["role_id"]).first()
                is_admin = True if (role.name == UserRole.ADMIN.value) else False
                is_moderator = (
                self.db.query(CommunityUser).filter(
                    CommunityUser.user_id == current_user["id"],
                    CommunityUser.community_id == post.community_id,
                    CommunityUser.is_moderator == True).first() is not None)
                
                if not (is_author or is_moderator or is_admin):
                    raise HTTPException(status_code=403,
                                        detail="You don't have permission to delete this post")
                self.repo.delete(post)
        except Exception as e:
            raise e