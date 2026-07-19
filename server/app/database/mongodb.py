from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings
from app.core.logger import logger
from typing import Optional

class Database:
    client: Optional[AsyncIOMotorClient] = None

db = Database()

async def connect_to_database() -> None:
    """
    Initializes the Motor AsyncIOMotorClient connection to MongoDB.
    Verifies connection by executing a ping command.
    """
    logger.info("Connecting to MongoDB database...")
    try:
        # Create client
        db.client = AsyncIOMotorClient(settings.MONGODB_URI)
        
        # Ping the admin database to verify connection
        await db.client.admin.command("ping")
        logger.info("MongoDB Connected Successfully")
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        # Clean up client on connection failure
        db.client = None
        raise e

async def disconnect_from_database() -> None:
    """
    Closes the active MongoDB connection.
    """
    if db.client:
        db.client.close()
        db.client = None
        logger.info("MongoDB Connection Closed")
    else:
        logger.warning("disconnect_from_database called but no active connection exists.")

def get_database():
    """
    Returns the configured database instance.
    """
    if db.client is None:
        logger.error("get_database called but database client is not initialized.")
        raise RuntimeError("Database connection has not been initialized.")
    return db.client[settings.DATABASE_NAME]
