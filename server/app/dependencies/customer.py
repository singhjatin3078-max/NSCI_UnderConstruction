# pyrefly: ignore [missing-import]
from fastapi import Depends
# pyrefly: ignore [missing-import]
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
from jose import JWTError

from app.database import get_database
from app.repositories import CustomerRepository
from app.services import CustomerService
from app.schemas.customer import CustomerResponse
from app.core.security import decode_access_token
from app.core.exceptions import UnauthorizedError, ForbiddenError, CustomerNotFoundError
from app.core.logger import logger

security_scheme = HTTPBearer()

def get_customer_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> CustomerRepository:
    """
    FastAPI dependency that returns a CustomerRepository instance initialized with the active database.
    """
    return CustomerRepository(db)

def get_customer_service(repository: CustomerRepository = Depends(get_customer_repository)) -> CustomerService:
    """
    FastAPI dependency that returns a CustomerService instance initialized with the CustomerRepository.
    """
    return CustomerService(repository)

async def get_current_customer(
    token: HTTPAuthorizationCredentials = Depends(security_scheme),
    repository: CustomerRepository = Depends(get_customer_repository)
) -> CustomerResponse:
    """
    Loads, decodes, and validates the current customer using the bearer token.
    Raises exception if invalid, expired, inactive, or not found.
    """
    try:
        payload = decode_access_token(token.credentials)
    except JWTError:
        logger.warning("Token Validation Failed")
        raise UnauthorizedError("Invalid or expired token")
        
    customer_id = payload.get("customer_id")
    if not customer_id:
        logger.warning("Token Validation Failed")
        raise UnauthorizedError("Invalid token payload")
        
    customer_doc = await repository.get_by_id(customer_id)
    if not customer_doc:
        logger.warning("Token Validation Failed")
        raise CustomerNotFoundError("Customer not found")
        
    if not customer_doc.get("is_active", True):
        logger.warning("Token Validation Failed")
        raise ForbiddenError("Account is inactive")
        
    return CustomerResponse.model_validate(customer_doc)

def require_customer(current_customer: CustomerResponse = Depends(get_current_customer)) -> CustomerResponse:
    """
    Ensures that the authenticated user's role is CUSTOMER.
    """
    if current_customer.role != "CUSTOMER":
        logger.warning("Token Validation Failed")
        raise ForbiddenError("Access restricted to customers only")
    return current_customer
