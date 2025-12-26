from sqlalchemy.orm import Session
from fastapi_app.models.role_card_theme import RoleCardTheme

def get_theme_by_role(db: Session, role_code: str):
    return (
        db.query(RoleCardTheme)
        .filter(RoleCardTheme.role_code == role_code)
        .first()
    )
