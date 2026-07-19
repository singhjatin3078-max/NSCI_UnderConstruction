from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from datetime import datetime
from typing import Optional, Annotated

# Custom type to convert MongoDB ObjectId to string during validation
PyObjectId = Annotated[str, BeforeValidator(str)]

class DocumentMetadataResponse(BaseModel):
    """
    Response schema returning uploaded document metadata.
    """
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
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
    upload_status: str
    extracted_text: Optional[str] = None
    extraction_status: str
    document_category: str
    uploaded_at: datetime

class DocumentUploadResponse(BaseModel):
    """
    Response schema returning upload status message and document metadata.
    """
    success: bool
    message: str
    document: DocumentMetadataResponse

class DocumentUpdateResponse(BaseModel):
    """
    Response schema returning updated document details.
    """
    success: bool
    message: str
    document: DocumentMetadataResponse
