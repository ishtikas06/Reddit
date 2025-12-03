from sqlalchemy import Column, Boolean, ForeignKey, CheckConstraint, String
from sqlalchemy.orm import relationship, validates
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from src.db.database import Base


class CommunityUser(Base):
    __tablename__ = "community_user"
    __table_args__ = (
        CheckConstraint("is_moderator IN (TRUE, FALSE)", name="check_is_moderator"),
    )
    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid4)
    user_id = Column(ForeignKey("users.id"), primary_key=True)
    community_id = Column(ForeignKey("communities.id"), primary_key=True)
    is_moderator = Column(Boolean, default=False, nullable=False)
    is_member = Column(Boolean, default=True)
    reason_to_leave = Column(String, nullable=True)

    user = relationship("User", back_populates="community_links")
    community = relationship("Community", back_populates="member_links")

    @validates("is_moderator")
    def validate_is_moderator(self, key, value):
        if value and self.user and self.user.role:
            allowed_roles = {"moderator"}
            if self.user.role.name not in allowed_roles:
                raise ValueError(f"User is not a moderator")
        return value
