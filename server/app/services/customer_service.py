import bcrypt
from datetime import datetime, timezone
from typing import Optional, Dict, Any
from app.core.logger import logger
from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerLogin
from app.core.security import verify_password, create_access_token
from app.core.exceptions import InvalidCredentialsError, ForbiddenError

# Custom business exceptions
class CustomerServiceException(Exception):
    """Base exception for Customer domain errors."""
    pass

class DuplicateCustomerError(CustomerServiceException):
    """Base exception for duplicate customer fields violations."""
    pass

class EmailAlreadyExistsError(DuplicateCustomerError):
    """Raised when the email is already registered."""
    pass

class CINAlreadyExistsError(DuplicateCustomerError):
    """Raised when the CIN is already registered."""
    pass

class GSTAlreadyExistsError(DuplicateCustomerError):
    """Raised when the GST is already registered."""
    pass

class PANAlreadyExistsError(DuplicateCustomerError):
    """Raised when the PAN is already registered."""
    pass

class CustomerNotFoundError(CustomerServiceException):
    """Raised when a customer cannot be found."""
    pass


class CustomerService:
    """
    Service class responsible for enforcing customer business logic rules and operations.
    Communicates solely with the CustomerRepository.
    """
    def __init__(self, repository: CustomerRepository):
        self.repository = repository

    async def register_customer(self, customer_create: CustomerCreate) -> CustomerResponse:
        """
        Registers a new customer business entity.
        Validates duplicate constraint fields (email, cin, gst, pan), hashes password, and persists records.
        """
        logger.info("Customer Registration Started")
        
        # Check duplicate email
        existing_email = await self.repository.get_by_email(customer_create.email)
        if existing_email:
            logger.warning(f"Duplicate Customer Detected: Email {customer_create.email} already exists")
            raise EmailAlreadyExistsError(f"Customer with email {customer_create.email} already exists.")

        # Check duplicate CIN
        existing_cin = await self.repository.get_by_cin(customer_create.cin)
        if existing_cin:
            logger.warning(f"Duplicate Customer Detected: CIN {customer_create.cin} already exists")
            raise CINAlreadyExistsError(f"Customer with CIN {customer_create.cin} already exists.")

        # Check duplicate GST
        existing_gst = await self.repository.get_by_gst(customer_create.gst)
        if existing_gst:
            logger.warning(f"Duplicate Customer Detected: GST {customer_create.gst} already exists")
            raise GSTAlreadyExistsError(f"Customer with GST {customer_create.gst} already exists.")

        # Check duplicate PAN
        existing_pan = await self.repository.get_by_pan(customer_create.pan)
        if existing_pan:
            logger.warning(f"Duplicate Customer Detected: PAN {customer_create.pan} already exists")
            raise PANAlreadyExistsError(f"Customer with PAN {customer_create.pan} already exists.")

        # Hash password securely using bcrypt
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(customer_create.password.encode("utf-8"), salt).decode("utf-8")

        now = datetime.now(timezone.utc)
        
        # Build database document dictionary
        customer_doc = {
            "company_name": customer_create.company_name,
            "email": customer_create.email,
            "hashed_password": hashed,
            "phone": customer_create.phone,
            "cin": customer_create.cin,
            "gst": customer_create.gst,
            "pan": customer_create.pan,
            "registered_address": customer_create.registered_address,
            "industry_type": customer_create.industry_type,
            "role": "CUSTOMER",
            "is_active": True,
            "created_at": now,
            "updated_at": now
        }

        # Persist customer
        created_doc = await self.repository.create(customer_doc)
        logger.info("Customer Registered Successfully")

        return CustomerResponse.model_validate(created_doc)

    async def get_customer_by_email(self, email: str) -> Optional[CustomerResponse]:
        """
        Retrieves a customer entity response by email.
        """
        doc = await self.repository.get_by_email(email)
        if not doc:
            return None
        return CustomerResponse.model_validate(doc)

    async def get_customer_by_id(self, customer_id: str) -> Optional[CustomerResponse]:
        """
        Retrieves a customer entity response by MongoDB ObjectId string.
        """
        doc = await self.repository.get_by_id(customer_id)
        if not doc:
            return None
        return CustomerResponse.model_validate(doc)

    async def update_customer(self, customer_id: str, update_data: Dict[str, Any]) -> Optional[CustomerResponse]:
        """
        Updates a customer's business information profile and records updated_at timestamp.
        """
        data = dict(update_data)
        data["updated_at"] = datetime.now(timezone.utc)
        
        # Omit password modifications from standard profile updates
        data.pop("hashed_password", None)
        data.pop("password", None)

        updated_doc = await self.repository.update(customer_id, data)
        if not updated_doc:
            logger.warning(f"Customer update failed: ID {customer_id} not found")
            return None

        logger.info(f"Customer Updated: ID {customer_id}")
        return CustomerResponse.model_validate(updated_doc)

    async def delete_customer(self, customer_id: str) -> bool:
        """
        Deletes a customer from the database.
        """
        result = await self.repository.delete(customer_id)
        if result:
            logger.info(f"Customer Deleted: ID {customer_id}")
        else:
            logger.warning(f"Customer deletion failed: ID {customer_id} not found")
        return result

    async def login_customer(self, login_data: CustomerLogin) -> Dict[str, Any]:
        """
        Authenticates a customer by verifying email, password, and active state.
        Generates and returns a JWT access token.
        """
        logger.info("Customer Login Request")
        
        customer_doc = await self.repository.get_by_email(login_data.email)
        if not customer_doc:
            logger.warning(f"Invalid Login Attempt: Email {login_data.email} not found")
            raise InvalidCredentialsError("Invalid email or password")
            
        is_valid = verify_password(login_data.password, customer_doc["hashed_password"])
        if not is_valid:
            logger.warning(f"Invalid Login Attempt: Incorrect password for {login_data.email}")
            raise InvalidCredentialsError("Invalid email or password")
            
        if not customer_doc.get("is_active", True):
            logger.warning(f"Invalid Login Attempt: Inactive account {login_data.email}")
            raise ForbiddenError("Account is inactive. Please contact support.")
            
        token_payload = {
            "customer_id": str(customer_doc["_id"]),
            "role": customer_doc.get("role", "CUSTOMER")
        }
        access_token = create_access_token(token_payload)
        logger.info("JWT Generated")
        
        logger.info(f"Customer Login Success: ID {customer_doc['_id']}")
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "customer": CustomerResponse.model_validate(customer_doc)
        }
