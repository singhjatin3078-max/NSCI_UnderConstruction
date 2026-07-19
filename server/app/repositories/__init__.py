from .customer_repository import CustomerRepository
from .loan_repository import LoanRepository
from .document_repository import DocumentRepository
from .parsed_document_repository import ParsedDocumentRepository
from .normalized_document_repository import NormalizedDocumentRepository

__all__ = [
    "CustomerRepository",
    "LoanRepository",
    "DocumentRepository",
    "ParsedDocumentRepository",
    "NormalizedDocumentRepository"
]
