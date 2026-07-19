from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime, timezone
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class LoanApplicationModel(BaseModel):
    """
    Database model representing a commercial loan application.
    """
    model_config = ConfigDict(
        populate_by_name=True,
        json_encoders={datetime: lambda dt: dt.isoformat()}
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    customer_id: str
    company_name: str
    loan_amount: float
    loan_type: str
    purpose: str
    repayment_tenure_months: int
    application_status: str = "PENDING"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
