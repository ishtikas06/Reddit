from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.db.database import get_db
from src.service.auth import AuthService
from src.auth.jwt_auth import get_current_user
from src.schema.user import UserLogin

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    try:
        service = AuthService(db)
        token = service.login(user)
        return {"token": token}
    except Exception as e:
            raise e

@router.get("/get_user")
def get_user(current_user: str = Depends(get_current_user)):
    try:
         return current_user
    except Exception as e:
            raise e