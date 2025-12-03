from sqlalchemy.orm import Session
from src.schema.post import PostCreate
from src.models.post import Post
from uuid import UUID

class PostRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, post_data: PostCreate, user_id: UUID):
        post = Post(title = post_data.title,
                    description = post_data.description,
                    total_votes = post_data.total_votes,
                    community_id = post_data.community_id,
                    posted_by = user_id,
                    reported = post_data.reported)
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        return post
    
    def get_by_id(self, post_id: UUID):
        post = self.db.query(Post).filter(Post.id == post_id).first()
        return post
    
    def delete(self, post: Post):
        self.db.delete(post)
        self.db.commit()