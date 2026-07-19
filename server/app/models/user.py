from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime, timezone
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class UserModel(BaseModel):
    """
    Core User authentication database model.
    Stores only authentication-related attributes; business data is kept in separate collections.
    """
    model_config = ConfigDict(
        populate_by_name=True,
        json_encoders={datetime: lambda dt: dt.isoformat()}
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    email: str
    hashed_password: str
    role: str = "CUSTOMER"
    is_active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
