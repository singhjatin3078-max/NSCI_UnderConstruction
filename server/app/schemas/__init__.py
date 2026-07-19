from .customer import CustomerCreate, CustomerLogin, CustomerResponse, CustomerLoginResponse
from .user import UserCreate, UserLogin, UserResponse
from .loan_application import LoanApplicationCreate, LoanApplicationUpdate, LoanApplicationResponse
from .uploaded_document import DocumentMetadataResponse, DocumentUploadResponse, DocumentUpdateResponse

__all__ = [
    "CustomerCreate",
    "CustomerLogin",
    "CustomerResponse",
    "CustomerLoginResponse",
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "LoanApplicationCreate",
    "LoanApplicationUpdate",
    "LoanApplicationResponse",
    "DocumentMetadataResponse",
    "DocumentUploadResponse",
    "DocumentUpdateResponse"
]
