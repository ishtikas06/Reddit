from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.repository.user import UserRepository
from src.schema.user import UserLogin
from src.utils.utilty import verify_hash_password
from src.auth.jwt_auth import create_access_token

class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(self.db)

    def login(self, user: UserLogin):
        db_user = self.repo.get_user_by_username(user.username)
        if not db_user:
            raise HTTPException(status_code=404, detail= "user doesn't exist")
        else:
            if not (verify_hash_password(user.password, db_user.password)):
                raise HTTPException(status_code=401, detail="Invalid credentials")
            token = create_access_token(db_user)
        return token