from datetime import datetime, timezone
from typing import List, Dict, Any, Optional
from app.repositories.loan_repository import LoanRepository
from app.schemas.loan_application import LoanApplicationCreate, LoanApplicationUpdate, LoanApplicationResponse
from app.core.exceptions import ForbiddenError, CustomerNotFoundError
from app.core.logger import logger

class LoanServiceException(Exception):
    """Base exception for Loan service errors."""
    pass

class LoanApplicationNotFoundError(LoanServiceException):
    """Raised when a loan application cannot be found."""
    pass

class LoanService:
    """
    Service layer containing business rules validation and operations for loan applications.
    """
    def __init__(self, repository: LoanRepository):
        self.repository = repository

    async def create_loan_application(
        self, customer_id: str, company_name: str, create_data: LoanApplicationCreate
    ) -> LoanApplicationResponse:
        """
        Validates customer, populates application metadata, and inserts a new loan application.
        """
        app_dict = create_data.model_dump()
        app_dict.update({
            "customer_id": customer_id,
            "company_name": company_name,
            "application_status": "PENDING",
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc)
        })
        
        doc = await self.repository.create_application(app_dict)
        logger.info("Application Created")
        return LoanApplicationResponse.model_validate(doc)

    async def get_loan_application(self, application_id: str, customer_id: str) -> LoanApplicationResponse:
        """
        Retrieves a loan application checking owner authentication.
        """
        doc = await self.repository.get_application_by_id(application_id)
        if not doc:
            raise LoanApplicationNotFoundError("Loan application not found")
            
        if doc["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to access this application")
            
        return LoanApplicationResponse.model_validate(doc)

    async def get_customer_applications(self, customer_id: str) -> List[LoanApplicationResponse]:
        """
        Retrieves all loan applications owned by the customer.
        """
        docs = await self.repository.get_all_customer_applications(customer_id)
        return [LoanApplicationResponse.model_validate(d) for d in docs]

    async def update_loan_application(
        self, application_id: str, customer_id: str, update_data: LoanApplicationUpdate
    ) -> LoanApplicationResponse:
        """
        Updates a loan application only if the status is PENDING and the customer is the owner.
        """
        doc = await self.repository.get_application_by_id(application_id)
        if not doc:
            raise LoanApplicationNotFoundError("Loan application not found")
            
        if doc["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to update this application")
            
        if doc["application_status"] != "PENDING":
            logger.warning(f"Failed to update application: current status is {doc['application_status']}")
            raise ForbiddenError("Applications cannot be edited once they are no longer pending")
            
        data = update_data.model_dump(exclude_unset=True)
        if not data:
            return LoanApplicationResponse.model_validate(doc)
            
        data["updated_at"] = datetime.now(timezone.utc)
        updated_doc = await self.repository.update_application(application_id, data)
        if not updated_doc:
            raise LoanApplicationNotFoundError("Loan application update failed")
            
        logger.info("Application Updated")
        return LoanApplicationResponse.model_validate(updated_doc)

    async def delete_loan_application(self, application_id: str, customer_id: str) -> bool:
        """
        Deletes a loan application only if the status is PENDING and the customer is the owner.
        """
        doc = await self.repository.get_application_by_id(application_id)
        if not doc:
            raise LoanApplicationNotFoundError("Loan application not found")
            
        if doc["customer_id"] != customer_id:
            logger.warning("Unauthorized Access")
            raise ForbiddenError("You do not have permission to delete this application")
            
        if doc["application_status"] != "PENDING":
            logger.warning(f"Failed to delete application: current status is {doc['application_status']}")
            raise ForbiddenError("Applications cannot be deleted once they are no longer pending")
            
        result = await self.repository.delete_application(application_id)
        if result:
            logger.info("Application Deleted")
        return result
