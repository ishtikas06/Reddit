from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, CheckConstraint, DateTime, event
from sqlalchemy.orm import relationship, validates
from src.db.database import Base
from utils.constants import UserRole
from uuid import UUID
import uuid
from datetime import datetime


class Role(Base):
    __tablename__ = "roles"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    email = Column(String, index=True, nullable=False)
    username = Column(String, index=True, unique=True)
    password = Column(String, nullable=False)
    role_id = Column(UUID(as_uuid=True), ForeignKey("roles.id"), nullable=False, default=uuid.uuid4)
    is_active = Column(Boolean, default=True)

    role = relationship("Role")
    community_links = relationship("CommunityUser", back_populates="user")
    posts = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    comments = relationship("Comments", back_populates="author", cascade="all, delete-orphan")
    votes = relationship("Vote", back_populates="voter", cascade="all, delete-orphan")


class Community(Base):
    __tablename__ = "communities"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow)


    member_links = relationship("CommunityUser", back_populates="community", cascade="all, delete-orphan")
    posts = relationship("Post", back_populates="community", cascade="all, delete-orphan")


class CommunityUser(Base):
    __tablename__ = "community_user"
    __table_args__ = (
        CheckConstraint("is_moderator IN (0, 1)", name="check_is_moderator"),
    )

    user_id = Column(ForeignKey("users.id"), primary_key=True)
    community_id = Column(ForeignKey("communities.id"), primary_key=True)
    is_moderator = Column(Boolean, default=False, nullable=False)

    user = relationship("User", back_populates="community_links")
    community = relationship("Community", back_populates="member_links")


    @validates("is_moderator")
    def validate_is_moderator(self, key, value):
        if value and self.user and self.user.role:
            allowed_roles = {"moderator"}
            if self.user.role.name not in allowed_roles:
                raise ValueError(f"User is not a moderator")
        return value


class Post(Base):
    __tablename__ = "posts"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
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
    comments = relationship("Comments", back_populates="post", cascade="all, delete-orphan")
    votes = relationship("Vote", back_populates="post", cascade="all, delete-orphan")


class Comments(Base):
    __tablename__ = "comments"
    __table_args__ = (
        CheckConstraint(
            "(post_id IS NOT NULL AND comment_id IS NULL) OR "
            "(post_id IS NULL AND comment_id IS NOT NULL)",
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


class Vote(Base):
    __tablename__ = "votes"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.id"), nullable=True)
    voted_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    value = Column(Integer, nullable=False)

    post = relationship("Post", back_populates="votes")
    voter = relationship("User", back_populates="votes")


class Report(Base):
    __tablename__ = "reports"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.id"), nullable=True)
    reporter_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    reason = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.now)

    post = relationship("Post")
    reporter = relationship("User")
