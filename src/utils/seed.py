from sqlalchemy.orm import Session
from src.models.user import User
from src.models.role import Role
from .constants import UserRole
from src.db.database import SessionLocal
from .utilty import hash_password
import uuid

def seed_roles():
    db: Session = SessionLocal()

    existing_roles = {r.name for r in db.query(Role).all()}
    default_roles = ["admin", "moderator", "user"]

    new_roles = []
    for role_name in default_roles:
        if role_name not in existing_roles:
            new_roles.append(Role(id=uuid.uuid4(), name=role_name))

    if new_roles:
        db.add_all(new_roles)
        db.commit()

def seed_admin():
    db: Session = SessionLocal()

    admin_role = db.query(Role).filter(Role.name == UserRole.ADMIN).first()
    admin_id = admin_role.id

    existing = db.query(User).filter(User.role_id == admin_id).first()
    if existing:
        {"message": "Admin already exist"}
        return
    
    admin = User(
        name="Admin",
        email="admin@example.com",
        username="admin123",
        password=hash_password("admin"),
        role_id=admin_id,
        is_active=True
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)