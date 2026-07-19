# pyrefly: ignore [missing-import]
from contextlib import asynccontextmanager
# pyrefly: ignore [missing-import]
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from app.core.logger import logger
from app.database import connect_to_database, disconnect_from_database, get_database
from app.database.mongodb import db

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application Starting...")
    try:
        await connect_to_database()
    except Exception as e:
        logger.error(f"Failed to connect to database during startup: {e}")
        raise e
    yield
    await disconnect_from_database()
    logger.info("Application Shutdown")

app = FastAPI(
    title="AI Commercial Loan Underwriting System Backend",
    description="Clean architecture backend APIs built with FastAPI.",
    version="1.0.0",
    lifespan=lifespan
)

from app.core import register_exception_handlers
register_exception_handlers(app)

from app.api.v1.auth.routes import router as auth_router
app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])

from app.api.v1.application.routes import router as application_router
app.include_router(application_router, prefix="/api/v1/application", tags=["applications"])

from app.api.v1.documents.routes import router as documents_router
app.include_router(documents_router, prefix="/api/v1/documents", tags=["documents"])

@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "AI Commercial Loan Underwriting System Backend is running."
    }

@app.get("/api/v1/health")
async def health_check():
    database_connected = False
    try:
        if db.client is not None:
            await db.client.admin.command("ping")
            database_connected = True
    except Exception as e:
        logger.error(f"Health check database ping failed: {e}")

    if database_connected:
        return {
            "status": "healthy",
            "database": "connected"
        }
    else:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "status": "unhealthy",
                "database": "disconnected"
            }
        )
