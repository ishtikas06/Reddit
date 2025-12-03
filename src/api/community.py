from fastapi import APIRouter, Depends
from uuid import UUID
from typing import List

from src.schema.community import CommunityCreate, CommunityResponse, CommunityUpdate
from src.schema.community_user import CommunityUser

from src.utils.utilty import verify_role
from src.utils.constants import UserRole, ResponseMessage
from src.utils.provider import get_community_service

router = APIRouter(
    prefix="/communities",
    tags=["communities"],
    dependencies=[Depends(verify_role([UserRole.ADMIN]))]
)

@router.get("/", response_model=List[CommunityResponse])
def get_communities(service = Depends(get_community_service),
                    current_user= Depends(verify_role([UserRole.ADMIN, 
                                                       UserRole.MODERATOR, 
                                                       UserRole.USER]))):
    return service.get_communities()

@router.post("/", response_model=CommunityResponse)
def add_community(community: CommunityCreate, 
            service = Depends(get_community_service)):

    db_community = service.add_community(community)
    return db_community

@router.patch("/", response_model=CommunityResponse)
def update_community(id: UUID, 
           community: CommunityUpdate,
           service = Depends(get_community_service)):
    
    db_community = service.update_community(id, community)
    return db_community

@router.delete("/{id}", response_model=dict)
def delete_community(id: UUID, 
               service = Depends(get_community_service)):

    service.delete_community(id)
    return {"message": ResponseMessage.DELETE_COMMUNITY}

@router.post("/{community_id}/moderator/{user_id}", response_model=CommunityUser)
def add_moderator(community_id: UUID,
                  user_id: UUID,
                  service = Depends(get_community_service)):
    
    moderator = service.add_moderator(community_id, user_id)
    return moderator

@router.delete("/{comminity_id}/removemoderator/{user_id}")
def remove_moderator(community_id: UUID,
                  user_id: UUID,
                  service = Depends(get_community_service)):
    
    service.add_moderator(community_id, user_id)
    return {"message": ResponseMessage.REMOVE_MODERATOR}