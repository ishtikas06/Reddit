from fastapi import APIRouter, Depends
from uuid import UUID
from src.schema.post import PostCreate, PostResponse
from src.auth.jwt_auth import get_current_user
from src.utils.constants import UserRole, ResponseMessage
from src.utils.provider import get_post_service

router = APIRouter(
    prefix="/posts",
    tags=["posts"],
)

@router.post("/create", response_model=PostResponse)
def create_post(post_data: PostCreate,
                current_user: str = Depends(get_current_user),
                service = Depends(get_post_service)):
    
    post = service.create_post(post_data, current_user)
    return post


@router.delete("/", response_model=dict)
def delete_post(post_id: UUID,
                current_user: str = Depends(get_current_user),
                service = Depends(get_post_service)):
    
    service.delete_post(post_id, current_user)
    return {"message": ResponseMessage.DELETE_POST}
