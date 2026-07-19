# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.schemas.loan_application import LoanApplicationCreate, LoanApplicationUpdate, LoanApplicationResponse
from app.schemas.customer import CustomerResponse
from app.dependencies import require_customer, get_loan_service
from app.services.loan_service import LoanService, LoanApplicationNotFoundError
from app.core.exceptions import ForbiddenError
from app.core.logger import logger

router = APIRouter()

@router.post("/create", response_model=LoanApplicationResponse, status_code=status.HTTP_201_CREATED)
async def create_application(
    create_data: LoanApplicationCreate,
    current_customer: CustomerResponse = Depends(require_customer),
    service: LoanService = Depends(get_loan_service)
):
    """
    Creates a new loan application. Restricts creation to authenticated customers only.
    """
    try:
        response = await service.create_loan_application(
            customer_id=str(current_customer.id),
            company_name=current_customer.company_name,
            create_data=create_data
        )
        return response
    except Exception as e:
        logger.error(f"Failed to create application: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while creating the application."
        )

@router.get("/my-applications", response_model=List[LoanApplicationResponse])
async def get_my_applications(
    current_customer: CustomerResponse = Depends(require_customer),
    service: LoanService = Depends(get_loan_service)
):
    """
    Retrieves all loan applications associated with the logged-in customer.
    """
    try:
        return await service.get_customer_applications(customer_id=str(current_customer.id))
    except Exception as e:
        logger.error(f"Failed to fetch customer applications: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while fetching your applications."
        )

@router.get("/{application_id}", response_model=LoanApplicationResponse)
async def get_application(
    application_id: str,
    current_customer: CustomerResponse = Depends(require_customer),
    service: LoanService = Depends(get_loan_service)
):
    """
    Retrieves details of a single loan application. Restricts access to owner only.
    """
    try:
        return await service.get_loan_application(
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
        logger.error(f"Failed to fetch application: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )

@router.put("/{application_id}", response_model=LoanApplicationResponse)
async def update_application(
    application_id: str,
    update_data: LoanApplicationUpdate,
    current_customer: CustomerResponse = Depends(require_customer),
    service: LoanService = Depends(get_loan_service)
):
    """
    Updates details of a pending loan application. Restricts access to owner and PENDING status.
    """
    try:
        return await service.update_loan_application(
            application_id=application_id,
            customer_id=str(current_customer.id),
            update_data=update_data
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
        logger.error(f"Failed to update application: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )

@router.delete("/{application_id}")
async def delete_application(
    application_id: str,
    current_customer: CustomerResponse = Depends(require_customer),
    service: LoanService = Depends(get_loan_service)
):
    """
    Deletes a pending loan application. Restricts access to owner and PENDING status.
    """
    try:
        success = await service.delete_loan_application(
            application_id=application_id,
            customer_id=str(current_customer.id)
        )
        return {"success": success, "message": "Application deleted successfully"}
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
        logger.error(f"Failed to delete application: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred."
        )
