from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime, timezone
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class CustomerModel(BaseModel):
    """
    Customer database model representing a business entity (Company) applying for a commercial loan.
    """
    model_config = ConfigDict(
        populate_by_name=True,
        json_encoders={datetime: lambda dt: dt.isoformat()}
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    company_name: str
    email: str
    hashed_password: str
    phone: str
    cin: str
    gst: str
    pan: str
    registered_address: str
    industry_type: str
    role: str = "CUSTOMER"
    is_active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
