# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from typing import List, Optional
import os

from app.schemas.uploaded_document import DocumentMetadataResponse, DocumentUploadResponse
from app.schemas.customer import CustomerResponse
from app.dependencies import require_customer, get_document_service
from app.services.document_service import DocumentService, DocumentNotFoundError
from app.services.loan_service import LoanApplicationNotFoundError
from app.core.exceptions import ForbiddenError
from app.core.logger import logger

router = APIRouter()

SUPPORTED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg"}
MAX_FILE_SIZE = 15 * 1024 * 1024  # 15 MB

@router.post("/upload", response_model=DocumentUploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    application_id: str = Form(...),
    document_type: str = Form("KYC_PACK"),
    file: UploadFile = File(...),
    current_customer: CustomerResponse = Depends(require_customer),
    service: DocumentService = Depends(get_document_service)
):
    """
    Validates file extension and size, then registers document metadata.
    """
    logger.info("Document Upload Started")
    
    # 1. Validate file extension
    filename = file.filename or "uploaded_file"
    _, ext = os.path.splitext(filename.lower())
    if ext not in SUPPORTED_EXTENSIONS:
        logger.warning("Invalid File Type")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported file format. Supported formats: {', '.join(SUPPORTED_EXTENSIONS)}"
        )
        
    # 2. Validate file size
    content = await file.read()
    file_size = len(content)
    await file.seek(0)
    
    if file_size > MAX_FILE_SIZE:
        logger.warning("File Too Large")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File size exceeds the maximum limit of 15 MB"
        )
        
    # 3. Save metadata
    mime_type = file.content_type or "application/octet-stream"
    
    try:
        metadata = await service.create_document_metadata(
            customer_id=str(current_customer.id),
            application_id=application_id,
            document_type=document_type,
            original_filename=filename,
            file_size=file_size,
            mime_type=mime_type,
            file_content=content
        )
        return DocumentUploadResponse(
            success=True,
            message="Document metadata registered successfully",
            document=metadata
        )
    except LoanApplicationNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ForbiddenError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Failed to process document upload: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred during upload."
        )

@router.get("/application/{application_id}", response_model=List[DocumentMetadataResponse])
async def get_application_documents(
    application_id: str,
    current_customer: CustomerResponse = Depends(require_customer),
    service: DocumentService = Depends(get_document_service)
):
    """
    Retrieves all uploaded documents associated with a specific loan application. Restricts access to owner.
    """
    try:
        return await service.get_documents_by_application(
            application_id=application_id,
            customer_id=str(current_customer.id)
        )
    except LoanApplicationNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ForbiddenError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Failed to fetch application documents: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )

@router.get("/{document_id}", response_model=DocumentMetadataResponse)
async def get_document(
    document_id: str,
    current_customer: CustomerResponse = Depends(require_customer),
    service: DocumentService = Depends(get_document_service)
):
    """
    Retrieves metadata of a single uploaded document. Restricts access to owner.
    """
    try:
        return await service.get_document_metadata(
            document_id=document_id,
            customer_id=str(current_customer.id)
        )
    except DocumentNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ForbiddenError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Failed to fetch document metadata: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )

@router.delete("/{document_id}")
async def delete_document(
    document_id: str,
    current_customer: CustomerResponse = Depends(require_customer),
    service: DocumentService = Depends(get_document_service)
):
    """
    Deletes metadata of a single uploaded document. Restricts access to owner.
    """
    try:
        success = await service.delete_document_metadata(
            document_id=document_id,
            customer_id=str(current_customer.id)
        )
        return {"success": success, "message": "Document deleted successfully"}
    except DocumentNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ForbiddenError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Failed to delete document metadata: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )
