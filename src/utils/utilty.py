from passlib.context import CryptContext
from fastapi import Depends, HTTPException
from src.auth.jwt_auth import get_current_user

pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_hash_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def verify_role(allowed_roles: list):
    def role_dependency(payload: dict = Depends(get_current_user)):
        user_role = payload.get("role")
        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="You are not authorized for this task"
            )
        return payload 
    return role_dependency
