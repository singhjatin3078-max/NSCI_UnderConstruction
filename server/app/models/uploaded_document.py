from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime, timezone
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class UploadedDocumentModel(BaseModel):
    """
    Database model representing an uploaded document's metadata, extracted content, and classified category.
    """
    model_config = ConfigDict(
        populate_by_name=True,
        json_encoders={datetime: lambda dt: dt.isoformat()}
    )

    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    application_id: str
    customer_id: str
    document_type: str
    original_filename: str
    mime_type: str
    file_size: int
    cloudinary_url: str
    cloudinary_public_id: str
    upload_status: str = "UPLOADED"
    extracted_text: Optional[str] = None
    extraction_status: str = "PENDING"
    document_category: str = "UNKNOWN"
    uploaded_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
