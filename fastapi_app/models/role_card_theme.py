from sqlalchemy import Column, Integer, String, Boolean
from fastapi_app.db.base import Base

class RoleCardTheme(Base):
    __tablename__ = "role_card_themes"

    id = Column(Integer, primary_key=True, index=True)
    role_code = Column(String(20), nullable=False)

    primary_color = Column(String(10))
    accent_color = Column(String(10))
    text_primary_color = Column(String(10))
    text_secondary_color = Column(String(10))

    font_family = Column(String(50))
    font_weight_name = Column(Integer)
    font_weight_body = Column(Integer)
    name_font_size = Column(Integer)
    role_font_size = Column(Integer)
    company_font_size = Column(Integer)

    card_width = Column(Integer)
    card_height = Column(Integer)
    border_radius = Column(Integer)
    shadow_depth = Column(Integer)

    animation_type = Column(String(20))
    flip_direction = Column(String(10))
    animation_duration_ms = Column(Integer)

    show_logo = Column(Boolean)
    show_profile_image = Column(Boolean)
    map_display_type = Column(String(20))
