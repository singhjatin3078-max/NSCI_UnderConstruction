from pydantic import BaseModel, Field, EmailStr, ConfigDict, BeforeValidator
from datetime import datetime
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class UserCreate(BaseModel):
    """
    Validation schema for creating a new User authentication record.
    """
    email: EmailStr
    password: str = Field(..., min_length=8)
    role: str = "CUSTOMER"

class UserLogin(BaseModel):
    """
    Validation schema for User authentication login credentials.
    """
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    """
    Serialization schema for returning User authentication record data.
    """
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
