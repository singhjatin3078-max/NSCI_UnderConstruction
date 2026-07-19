from .customer import (
    get_customer_repository,
    get_customer_service,
    get_current_customer,
    require_customer
)
from .loan import get_loan_repository, get_loan_service
from .document import (
    get_document_repository,
    get_document_service,
    get_document_extraction_service,
    get_document_classifier_service,
    get_parsed_document_repository,
    get_financial_parser_service,
    get_normalized_document_repository,
    get_financial_normalization_service
)

__all__ = [
    "get_customer_repository",
    "get_customer_service",
    "get_current_customer",
    "require_customer",
    "get_loan_repository",
    "get_loan_service",
    "get_document_repository",
    "get_document_service",
    "get_document_extraction_service",
    "get_document_classifier_service",
    "get_parsed_document_repository",
    "get_financial_parser_service",
    "get_normalized_document_repository",
    "get_financial_normalization_service"
]
