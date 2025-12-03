from sqlalchemy import Column, String, DateTime, ForeignKey, CheckConstraint, UUID
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime
from src.db.database import Base


class Comments(Base):
    __tablename__ = "comments"
    __table_args__ = (
        CheckConstraint(
            "(post_id IS NOT NULL AND previous_comment_id IS NULL) OR "
            "(post_id IS NULL AND previous_comment_id IS NOT NULL)",
            name="check_one_target_only",
        ),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.id"), nullable=False)
    previous_comment_id = Column(UUID(as_uuid=True), ForeignKey("comments.id"), nullable=True)
    description = Column(String, nullable=False)
    commented_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.now)
    updated_at = Column(DateTime(timezone=True), default=datetime.now)

    post = relationship("Post", back_populates="comments")
    author = relationship("User", back_populates="comments")
    replies = relationship("Comments", remote_side=[id])
