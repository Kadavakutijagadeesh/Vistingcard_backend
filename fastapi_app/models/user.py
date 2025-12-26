from sqlalchemy import Column, Integer, String, Text, DECIMAL
from fastapi_app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100))
    role_code = Column(String(20))
    company_name = Column(String(100))

    phone_number = Column(String(20))
    email_address = Column(String(100))

    profile_image_url = Column(Text)
    company_logo_url = Column(Text)

    latitude = Column(DECIMAL(9, 6))
    longitude = Column(DECIMAL(9, 6))
    office_address = Column(Text)

    website_url = Column(Text)
    linkedin_url = Column(Text)
