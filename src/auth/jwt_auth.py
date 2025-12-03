import jwt
from uuid import uuid4
from datetime import datetime, timezone, timedelta
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from src.core.config import settings
from src.models.user import User

security = HTTPBearer()

def create_access_token(user: User):
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTE)
    jti = str(uuid4())

    try:
        payload: dict = {
                "iss": settings.ISSUER,
                "sub": user.username,
                "id" : str(user.id),
                "role_id": str(user.role_id),
                "aud": settings.AUDIENCE,
                "exp": expire,
                "iat": now,
                "jti": jti
            }

        token = jwt.encode(payload, settings.SECRET_KEY, settings.ALGORITHM)
        return token

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
        
    except jwt.InvalidSignatureError:
        raise HTTPException(status_code=404, detail="Invalid Token")

def get_current_user(token: HTTPAuthorizationCredentials = Depends(security)):
    
    user = verify_token(token.credentials)
    return user

def verify_token(token):
    try:
        payload: dict = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
            issuer=settings.ISSUER,
            audience=settings.AUDIENCE
        )

        return payload
    
    except jwt.ImmatureSignatureError:
        raise HTTPException(status_code=404, detail="Invalid Token")
