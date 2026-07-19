from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class LoanApplicationCreate(BaseModel):
    """
    Schema for creating a new loan application.
    """
    loan_amount: float = Field(..., gt=0, description="The requested loan amount; must be positive")
    loan_type: str = Field(..., min_length=1, description="Type of loan requested (e.g. term loan, working capital)")
    purpose: str = Field(..., min_length=1, description="Detail explanation of the loan usage")
    repayment_tenure_months: int = Field(..., gt=0, description="Proposed repayment timeline in months; must be positive")

class LoanApplicationUpdate(BaseModel):
    """
    Schema for updating an existing pending loan application.
    """
    loan_amount: Optional[float] = Field(None, gt=0)
    loan_type: Optional[str] = Field(None, min_length=1)
    purpose: Optional[str] = Field(None, min_length=1)
    repayment_tenure_months: Optional[int] = Field(None, gt=0)

class LoanApplicationResponse(BaseModel):
    """
    Schema representing the formatted loan application details returned in API responses.
    """
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    customer_id: str
    company_name: str
    loan_amount: float
    loan_type: str
    purpose: str
    repayment_tenure_months: int
    application_status: str
    created_at: datetime
    updated_at: datetime
