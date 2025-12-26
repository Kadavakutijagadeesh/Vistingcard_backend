from sqlalchemy import Column, Integer, String
from fastapi_app.db.base import Base

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    role_code = Column(String(20), unique=True, nullable=False)
    role_name = Column(String(100), nullable=False)
