from fastapi import APIRouter, Depends
from uuid import UUID
from src.schema.community_user import LeaveCommunityRequest
from src.utils.utilty import verify_role
from src.utils.constants import ResponseMessage
from src.utils.provider import get_community_user_service
from src.auth.jwt_auth import get_current_user

router = APIRouter(tags=["community_user"])

@router.post("/{community_id}/join", response_model=dict)
def join_community(community_id: UUID,
                   current_user: str = Depends(get_current_user),
                   service = Depends(get_community_user_service)):
    
    try:
        service.join_community(community_id, current_user["id"])
        return {"message": ResponseMessage.JOINED_COMMUNITY}     
    except Exception as e:
            raise e

@router.patch("/{community_id}/leave", response_model=dict)
def leave_community(leave_reauest: LeaveCommunityRequest,
                    current_user: str = Depends(get_current_user),
                    service = Depends(get_community_user_service)):
    try:
        service.leave_community(leave_reauest, current_user["id"])
        return{"message": ResponseMessage.LEAVE_COMMUNITY}
    except Exception as e:
            raise e