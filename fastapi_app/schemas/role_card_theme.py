from pydantic import BaseModel
from typing import Optional

class RoleCardThemeResponse(BaseModel):
    id: int
    role_code: str

    primary_color: str
    accent_color: str
    text_primary_color: str
    text_secondary_color: str

    font_family: str
    font_weight_name: int
    font_weight_body: int
    name_font_size: int
    role_font_size: int
    company_font_size: int

    card_width: int
    card_height: int
    border_radius: int
    shadow_depth: int

    animation_type: str
    flip_direction: Optional[str]
    animation_duration_ms: int

    show_logo: bool
    show_profile_image: bool
    map_display_type: str

    class Config:
        from_attributes = True
