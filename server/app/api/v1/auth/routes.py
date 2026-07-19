# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerLogin, CustomerLoginResponse
from app.services.customer_service import (
    CustomerService,
    DuplicateCustomerError,
    CustomerNotFoundError,
    CustomerServiceException
)
from app.dependencies import get_customer_service
from app.core.logger import logger

router = APIRouter()


@router.post("/register", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
async def register(
    customer_create: CustomerCreate,
    service: CustomerService = Depends(get_customer_service)
):
    """
    Registers a new company Customer profile.
    """
    logger.info("Registration Request Received")
    try:
        response = await service.register_customer(customer_create)
        logger.info("Registration Successful")
        return response
    except DuplicateCustomerError as e:
        logger.warning(f"Registration Failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except CustomerNotFoundError as e:
        logger.warning(f"Registration Failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except CustomerServiceException as e:
        logger.error(f"Registration Failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Registration Failed: Unexpected error: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected internal server error occurred."
        )

@router.post("/customer/login", response_model=CustomerLoginResponse)
async def customer_login(
    login_data: CustomerLogin,
    service: CustomerService = Depends(get_customer_service)
):
    """
    Authenticates a company Customer account using email and password.
    """
    logger.info("Customer Login Request")
    response = await service.login_customer(login_data)
    logger.info("Customer Login Success")
    return response

