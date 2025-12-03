from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from datetime import datetime
from src.db.database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid4)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.now)
    updated_at = Column(DateTime(timezone=True), default=datetime.now)
    total_votes = Column(Integer, nullable=False, default=0)
    posted_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    community_id = Column(UUID(as_uuid=True), ForeignKey("communities.id"), nullable=False)
    reported = Column(Integer, nullable=False, default=0)

    author = relationship("User", back_populates="posts")
    community = relationship("Community", back_populates="posts")
    comments = relationship("Comments", back_populates="post")
    votes = relationship("Vote", back_populates="post")
