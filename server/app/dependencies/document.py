# pyrefly: ignore [missing-import]
from fastapi import Depends
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.database import get_database
from app.repositories.document_repository import DocumentRepository
from app.repositories.loan_repository import LoanRepository
from app.repositories.parsed_document_repository import ParsedDocumentRepository
from app.repositories.normalized_document_repository import NormalizedDocumentRepository
from app.dependencies.loan import get_loan_repository
from app.services.document_service import DocumentService
from app.services.cloudinary_service import CloudinaryService
from app.services.document_extraction_service import DocumentExtractionService
from app.services.document_classifier_service import DocumentClassifierService
from app.services.financial_parser_service import FinancialParserService
from app.services.financial_normalization_service import FinancialNormalizationService

def get_document_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> DocumentRepository:
    """
    FastAPI dependency that returns a DocumentRepository instance initialized with the active database.
    """
    return DocumentRepository(db)

def get_parsed_document_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> ParsedDocumentRepository:
    """
    FastAPI dependency that returns a ParsedDocumentRepository instance initialized with the active database.
    """
    return ParsedDocumentRepository(db)

def get_normalized_document_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> NormalizedDocumentRepository:
    """
    FastAPI dependency that returns a NormalizedDocumentRepository instance initialized with the active database.
    """
    return NormalizedDocumentRepository(db)

def get_cloudinary_service() -> CloudinaryService:
    """
    FastAPI dependency that returns a CloudinaryService instance.
    """
    return CloudinaryService()

def get_document_extraction_service() -> DocumentExtractionService:
    """
    FastAPI dependency that returns a DocumentExtractionService instance.
    """
    return DocumentExtractionService()

def get_document_classifier_service() -> DocumentClassifierService:
    """
    FastAPI dependency that returns a DocumentClassifierService instance.
    """
    return DocumentClassifierService()

def get_financial_parser_service() -> FinancialParserService:
    """
    FastAPI dependency that returns a FinancialParserService instance.
    """
    return FinancialParserService()

def get_financial_normalization_service() -> FinancialNormalizationService:
    """
    FastAPI dependency that returns a FinancialNormalizationService instance.
    """
    return FinancialNormalizationService()

def get_document_service(
    document_repository: DocumentRepository = Depends(get_document_repository),
    loan_repository: LoanRepository = Depends(get_loan_repository),
    parsed_document_repository: ParsedDocumentRepository = Depends(get_parsed_document_repository),
    normalized_document_repository: NormalizedDocumentRepository = Depends(get_normalized_document_repository),
    cloudinary_service: CloudinaryService = Depends(get_cloudinary_service),
    extraction_service: DocumentExtractionService = Depends(get_document_extraction_service),
    classifier_service: DocumentClassifierService = Depends(get_document_classifier_service),
    financial_parser_service: FinancialParserService = Depends(get_financial_parser_service),
    financial_normalization_service: FinancialNormalizationService = Depends(get_financial_normalization_service)
) -> DocumentService:
    """
    FastAPI dependency that returns a DocumentService instance initialized with all required services and repositories.
    """
    return DocumentService(
        document_repository=document_repository,
        loan_repository=loan_repository,
        parsed_document_repository=parsed_document_repository,
        normalized_document_repository=normalized_document_repository,
        cloudinary_service=cloudinary_service,
        extraction_service=extraction_service,
        classifier_service=classifier_service,
        financial_parser_service=financial_parser_service,
        financial_normalization_service=financial_normalization_service
    )
