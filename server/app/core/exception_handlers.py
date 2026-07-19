from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from app.core.logger import logger
from app.core.exceptions import (
    CustomerAlreadyExistsError,
    CustomerNotFoundError,
    DuplicateCINError,
    DuplicateGSTError,
    DuplicatePANError,
    InvalidCredentialsError,
    UnauthorizedError,
    ForbiddenError
)

def register_exception_handlers(app: FastAPI) -> None:
    """
    Registers custom exception handlers on the FastAPI application instance.
    """
    @app.exception_handler(CustomerAlreadyExistsError)
    async def customer_exists_handler(request: Request, exc: CustomerAlreadyExistsError):
        logger.warning(f"CustomerAlreadyExistsError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "success": False,
                "message": exc.message,
                "error": "CustomerAlreadyExistsError"
            }
        )

    @app.exception_handler(CustomerNotFoundError)
    async def customer_not_found_handler(request: Request, exc: CustomerNotFoundError):
        logger.warning(f"CustomerNotFoundError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={
                "success": False,
                "message": exc.message,
                "error": "CustomerNotFoundError"
            }
        )

    @app.exception_handler(DuplicateCINError)
    async def duplicate_cin_handler(request: Request, exc: DuplicateCINError):
        logger.warning(f"DuplicateCINError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "success": False,
                "message": exc.message,
                "error": "DuplicateCINError"
            }
        )

    @app.exception_handler(DuplicateGSTError)
    async def duplicate_gst_handler(request: Request, exc: DuplicateGSTError):
        logger.warning(f"DuplicateGSTError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "success": False,
                "message": exc.message,
                "error": "DuplicateGSTError"
            }
        )

    @app.exception_handler(DuplicatePANError)
    async def duplicate_pan_handler(request: Request, exc: DuplicatePANError):
        logger.warning(f"DuplicatePANError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "success": False,
                "message": exc.message,
                "error": "DuplicatePANError"
            }
        )

    @app.exception_handler(InvalidCredentialsError)
    async def invalid_credentials_handler(request: Request, exc: InvalidCredentialsError):
        logger.warning(f"InvalidCredentialsError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={
                "success": False,
                "message": exc.message,
                "error": "InvalidCredentialsError"
            }
        )

    @app.exception_handler(UnauthorizedError)
    async def unauthorized_handler(request: Request, exc: UnauthorizedError):
        logger.warning(f"UnauthorizedError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={
                "success": False,
                "message": exc.message,
                "error": "UnauthorizedError"
            }
        )

    @app.exception_handler(ForbiddenError)
    async def forbidden_handler(request: Request, exc: ForbiddenError):
        logger.warning(f"ForbiddenError: {exc.message}")
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={
                "success": False,
                "message": exc.message,
                "error": "ForbiddenError"
            }
        )

    @app.exception_handler(Exception)
    async def unexpected_exception_handler(request: Request, exc: Exception):
        logger.error(f"Unexpected Exception occurred: {exc}", exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "success": False,
                "message": "An unexpected internal server error occurred.",
                "error": "InternalServerError"
            }
        )
