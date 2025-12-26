from pydantic import BaseModel
from fastapi_app.schemas.user import UserResponse
from fastapi_app.schemas.role_card_theme import RoleCardThemeResponse

class DigitalCardResponse(BaseModel):
    user: UserResponse
    theme: RoleCardThemeResponse
