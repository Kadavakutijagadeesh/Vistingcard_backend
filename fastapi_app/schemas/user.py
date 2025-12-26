from pydantic import BaseModel
from typing import Optional

class UserResponse(BaseModel):
    id: int
    full_name: str
    role_code: str
    company_name: Optional[str]

    phone_number: Optional[str]
    email_address: Optional[str]

    profile_image_url: Optional[str]
    company_logo_url: Optional[str]

    latitude: Optional[float]
    longitude: Optional[float]
    office_address: Optional[str]

    website_url: Optional[str]
    linkedin_url: Optional[str]

    class Config:
        from_attributes = True
