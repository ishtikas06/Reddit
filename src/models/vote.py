from sqlalchemy import Column, Integer, ForeignKey, UUID
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from src.db.database import Base


class Vote(Base):
    __tablename__ = "votes"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.id"), nullable=True)
    voted_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    value = Column(Integer, nullable=False)

    post = relationship("Post", back_populates="votes")
    voter = relationship("User", back_populates="votes")
