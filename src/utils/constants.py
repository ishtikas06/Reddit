from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"

class ResponseMessage: 
    DELETE_COMMUNITY = "Community deleted successfully"
    DELETE_POST = "Post deleted successfully"
    DELETE_USER = "User deleted successfully"
    JOINED_COMMUNITY = "Joined communty successfully"
    LEAVE_COMMUNITY = "Left community successfully"
    REMOVE_MODERATOR = "Removed moderator"
    DELETE_POST = "Post deleted successfully"

# class ReasonToLeaveCommunity:
