# pyrefly: ignore [missing-import]
from fastapi import Depends
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.database import get_database
from app.repositories.loan_repository import LoanRepository
from app.services.loan_service import LoanService

def get_loan_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> LoanRepository:
    """
    FastAPI dependency that returns a LoanRepository instance initialized with the active database.
    """
    return LoanRepository(db)

def get_loan_service(repository: LoanRepository = Depends(get_loan_repository)) -> LoanService:
    """
    FastAPI dependency that returns a LoanService instance initialized with the LoanRepository.
    """
    return LoanService(repository)
