from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime, timezone
from typing import Optional, Annotated, Dict, Any

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class NormalizedDocumentModel(BaseModel):
    """
    Database model representing the normalized structured metrics of an uploaded document.
    """
    model_config = ConfigDict(
        populate_by_name=True,
        json_encoders={datetime: lambda dt: dt.isoformat()}
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    document_id: str
    document_category: str
    normalized_data: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
