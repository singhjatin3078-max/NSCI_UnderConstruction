from datetime import datetime, timezone
from typing import List, Dict, Any, Optional
from app.repositories.document_repository import DocumentRepository
from app.repositories.loan_repository import LoanRepository
from app.repositories.parsed_document_repository import ParsedDocumentRepository
from app.repositories.normalized_document_repository import NormalizedDocumentRepository
from app.services.cloudinary_service import CloudinaryService
from app.services.document_extraction_service import DocumentExtractionService
from app.services.document_classifier_service import DocumentClassifierService
from app.services.financial_parser_service import FinancialParserService
from app.services.financial_normalization_service import FinancialNormalizationService
from app.schemas.uploaded_document import DocumentMetadataResponse
from app.core.exceptions import ForbiddenError, CustomerNotFoundError
from app.services.loan_service import LoanApplicationNotFoundError
from app.core.logger import logger

class DocumentServiceException(Exception):
    """Base exception for Document service errors."""
    pass

class DocumentNotFoundError(DocumentServiceException):
    """Raised when an uploaded document cannot be found."""
    pass

class DocumentService:
    """
    Service layer implementing document business validations, Cloudinary upload,
    text extraction from digital PDFs, keyword-based classification, financial parsing,
    financial normalization, and metadata management.
    """
    def __init__(
        self,
        document_repository: DocumentRepository,
        loan_repository: LoanRepository,
        parsed_document_repository: ParsedDocumentRepository,
        normalized_document_repository: NormalizedDocumentRepository,
        cloudinary_service: CloudinaryService,
        extraction_service: DocumentExtractionService,
        classifier_service: DocumentClassifierService,
        financial_parser_service: FinancialParserService,
        financial_normalization_service: FinancialNormalizationService
    ):
        self.document_repository = document_repository
        self.loan_repository = loan_repository
        self.parsed_document_repository = parsed_document_repository
        self.normalized_document_repository = normalized_document_repository
        self.cloudinary_service = cloudinary_service
        self.extraction_service = extraction_service
        self.classifier_service = classifier_service
        self.financial_parser_service = financial_parser_service
        self.financial_normalization_service = financial_normalization_service

    async def create_document_metadata(
        self,
        customer_id: str,
        application_id: str,
        document_type: str,
        original_filename: str,
        file_size: int,
        mime_type: str,
        file_content: bytes
    ) -> DocumentMetadataResponse:
        """
        Validates loan application context, uploads binary asset to Cloudinary,
        extracts text from digital PDFs, classifies the document type, parses structured values,
        normalizes financial values, and saves metadata to MongoDB with rollback.
        """
        logger.info("Upload Started")
        
        # 1. Validate loan application exists
        loan_app = await self.loan_repository.get_application_by_id(application_id)
        if not loan_app:
            logger.warning("Upload Failed: Loan application not found")
            raise LoanApplicationNotFoundError("Loan application not found")
            
        # 2. Validate customer owns the application
        if loan_app["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to upload documents for this loan application")
            
        # 3. Generate Cloudinary folder structure
        folder_path = f"LoanAI/customer_{customer_id}/application_{application_id}"
        
        # 4. Upload to Cloudinary
        try:
            cloudinary_result = await self.cloudinary_service.upload_file(
                file_content=file_content,
                folder=folder_path,
                filename=original_filename
            )
            logger.info("Upload Successful")
        except Exception as e:
            logger.error("Upload Failed")
            raise DocumentServiceException(f"Failed to upload asset to Cloudinary: {e}")
            
        # 5. Extract text if PDF, classify, parse, and normalize
        extracted_text = None
        extraction_status = "PENDING"
        document_category = "UNKNOWN"
        parsed_data = {}
        normalized_data = {}
        
        if mime_type == "application/pdf" or original_filename.lower().endswith(".pdf"):
            try:
                extracted_text = await self.extraction_service.extract_text_from_pdf(file_content)
                extraction_status = "SUCCESS"
                
                # Classify the extracted text
                try:
                    document_category = self.classifier_service.classify_document(extracted_text)
                    
                    # Parse the classified document text
                    try:
                        parsed_data = self.financial_parser_service.parse_document(document_category, extracted_text)
                        
                        # Normalize the parsed data
                        try:
                            normalized_data = self.financial_normalization_service.normalize_parsed_data(document_category, parsed_data)
                        except Exception as e:
                            logger.error("Normalization Failed", exc_info=True)
                            normalized_data = {}
                    except Exception as e:
                        logger.error("Parser Failed", exc_info=True)
                        parsed_data = {}
                        normalized_data = {}
                except Exception as e:
                    logger.error("Classification Failed", exc_info=True)
                    document_category = "UNKNOWN"
                    parsed_data = {}
                    normalized_data = {}
            except Exception as e:
                logger.error(f"Document Extraction Failed: {e}", exc_info=True)
                extraction_status = "FAILED"
                extracted_text = None
                document_category = "UNKNOWN"
                parsed_data = {}
                normalized_data = {}
                
        # 6. Save metadata into MongoDB
        doc_data = {
            "application_id": application_id,
            "customer_id": customer_id,
            "document_type": document_type,
            "original_filename": original_filename,
            "mime_type": mime_type,
            "file_size": file_size,
            "cloudinary_url": cloudinary_result["secure_url"],
            "cloudinary_public_id": cloudinary_result["public_id"],
            "upload_status": "UPLOADED",
            "extracted_text": extracted_text,
            "extraction_status": extraction_status,
            "document_category": document_category,
            "uploaded_at": datetime.now(timezone.utc)
        }
        
        try:
            created_doc = await self.document_repository.create_document(doc_data)
            logger.info("Metadata Saved")
            
            # Save parsed financial data record
            document_id_str = str(created_doc["_id"])
            parsed_doc_data = {
                "document_id": document_id_str,
                "document_category": document_category,
                "parsed_data": parsed_data,
                "created_at": datetime.now(timezone.utc),
                "updated_at": datetime.now(timezone.utc)
            }
            
            try:
                await self.parsed_document_repository.create_parsed_document(parsed_doc_data)
            except Exception as e:
                logger.error(f"Failed to save parsed document record: {e}", exc_info=True)
                
            # Save normalized financial data record
            normalized_doc_data = {
                "document_id": document_id_str,
                "document_category": document_category,
                "normalized_data": normalized_data,
                "created_at": datetime.now(timezone.utc),
                "updated_at": datetime.now(timezone.utc)
            }
            
            try:
                await self.normalized_document_repository.create_normalized_document(normalized_doc_data)
            except Exception as e:
                logger.error(f"Failed to save normalized document record: {e}", exc_info=True)
                
            return DocumentMetadataResponse.model_validate(created_doc)
        except Exception as e:
            logger.error("Metadata Save Failed")
            logger.info("Rollback Started")
            
            # Delete uploaded asset from Cloudinary to prevent orphans
            rollback_success = await self.cloudinary_service.delete_file(cloudinary_result["public_id"])
            if rollback_success:
                logger.info("Rollback Successful")
            else:
                logger.error("Rollback Failed: Orphan asset left in Cloudinary")
                
            raise DocumentServiceException(f"Failed to register document metadata in database: {e}")

    async def get_document_metadata(self, document_id: str, customer_id: str) -> DocumentMetadataResponse:
        """
        Retrieves document metadata after owner validation.
        """
        doc = await self.document_repository.get_document_by_id(document_id)
        if not doc:
            raise DocumentNotFoundError("Document not found")
            
        if doc["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to access this document")
            
        return DocumentMetadataResponse.model_validate(doc)

    async def get_documents_by_application(self, application_id: str, customer_id: str) -> List[DocumentMetadataResponse]:
        """
        Retrieves all documents belonging to a loan application after owner validation.
        """
        loan_app = await self.loan_repository.get_application_by_id(application_id)
        if not loan_app:
            raise LoanApplicationNotFoundError("Loan application not found")
            
        if loan_app["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to view documents for this loan application")
            
        docs = await self.document_repository.get_documents_by_application(application_id)
        return [DocumentMetadataResponse.model_validate(d) for d in docs]

    async def delete_document_metadata(self, document_id: str, customer_id: str) -> bool:
        """
        Deletes Cloudinary asset, parsed financial data, normalized financial data, and DB document metadata after owner validation.
        """
        doc = await self.document_repository.get_document_by_id(document_id)
        if not doc:
            raise DocumentNotFoundError("Document not found")
            
        if doc["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to delete this document")
            
        logger.info("Delete Started")
        try:
            # Delete Cloudinary asset
            await self.cloudinary_service.delete_file(doc["cloudinary_public_id"])
            
            # Delete parsed document data record
            await self.parsed_document_repository.delete_parsed_document_by_doc_id(document_id)
            
            # Delete normalized document data record
            await self.normalized_document_repository.delete_normalized_document_by_doc_id(document_id)
            
            # Delete DB metadata
            result = await self.document_repository.delete_document(document_id)
            if result:
                logger.info("Delete Successful")
                return True
            else:
                logger.error("Delete Failed")
                return False
        except Exception as e:
            logger.error("Delete Failed")
            raise DocumentServiceException(f"Failed to delete document: {e}")
