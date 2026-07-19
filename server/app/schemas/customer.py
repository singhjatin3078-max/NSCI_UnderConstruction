from pydantic import BaseModel, Field, EmailStr, ConfigDict, BeforeValidator
from datetime import datetime
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class CustomerCreate(BaseModel):
    """
    Validation schema for creating a new Customer company account.
    """
    company_name: str
    email: EmailStr
    password: str = Field(..., min_length=8)
    phone: str
    cin: str
    gst: str
    pan: str
    registered_address: str
    industry_type: str

class CustomerLogin(BaseModel):
    """
    Validation schema for Customer account login authentication.
    """
    email: EmailStr
    password: str

class CustomerResponse(BaseModel):
    """
    Serialization schema for returning Customer company profile data (never returns passwords).
    """
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    company_name: str
    email: EmailStr
    phone: str
    cin: str
    gst: str
    pan: str
    registered_address: str
    industry_type: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

class CustomerLoginResponse(BaseModel):
    """
    Response schema returning the JWT token and Customer company profile information.
    """
    access_token: str
    token_type: str = "bearer"
    customer: CustomerResponse

