from fastapi import APIRouter, Depends
from uuid import UUID
from typing import List
from src.schema.user import UserCreate, UserResponse, UserUpdate, UserInCommunity
from src.utils.provider import get_user_service
from src.utils.constants import ResponseMessage

router = APIRouter(
    prefix="/user",
    tags=["user"]
)

@router.post("/", response_model=UserResponse)
def register(user: UserCreate, 
                  service = Depends(get_user_service)):
    
    db_user = service.register(user)
    return db_user

@router.get("/", response_model=List[UserResponse])
def get_all_users(service = Depends(get_user_service)):
    return service.get_all_users()

@router.get("/{id}", response_model=UserInCommunity)
def get_user_by_id(user_id: UUID,
                   service = Depends(get_user_service)):

    db_user = service.get_by_id(user_id)
    return db_user

@router.patch("/{id}", response_model=UserResponse)
def update(id: UUID, user: UserUpdate, 
            service = Depends(get_user_service)):

    db_user = service.update(id, user)
    return db_user


@router.delete("/{id}", response_model=dict)
def delete(id: UUID, 
            service = Depends(get_user_service)):

    service.delete(id)
    return {"message": ResponseMessage.DELETE_USER}