from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi_app.db.session import SessionLocal
from fastapi_app.crud.user import get_user_by_id
from fastapi_app.crud.role_card_theme import get_theme_by_role
from fastapi_app.schemas.card_response import DigitalCardResponse

router = APIRouter(prefix="/api/v1/cards", tags=["Digital Cards"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{user_id}", response_model=DigitalCardResponse)
def get_digital_card(user_id: int, db: Session = Depends(get_db)):
    user = get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    theme = get_theme_by_role(db, user.role_code)
    if not theme:
        raise HTTPException(status_code=404, detail="Theme not found")

    return {
        "user": user,
        "theme": theme
    }
