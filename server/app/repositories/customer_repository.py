# pyrefly: ignore [missing-import]
from bson import ObjectId
# pyrefly: ignore [missing-import]
from bson.errors import InvalidId
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
# pyrefly: ignore [missing-import]
from pymongo import ReturnDocument
from typing import Optional, Dict, Any
from app.core.logger import logger

class CustomerRepository:
    """
    Repository class responsible for MongoDB database interactions for the Customer entity.
    """
    def __init__(self, database: AsyncIOMotorDatabase):
        self.db = database
        self.collection = database["customers"]

    async def create(self, customer_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inserts a new customer document into the database.
        Returns the created document.
        """
        try:
            data = dict(customer_data)
            result = await self.collection.insert_one(data)
            inserted_doc = await self.collection.find_one({"_id": result.inserted_id})
            if inserted_doc is None:
                raise RuntimeError("Failed to retrieve created customer document.")
            return inserted_doc
        except Exception as e:
            logger.error(f"Error creating customer document: {e}")
            raise RuntimeError(f"Database error during customer creation: {e}")

    async def get_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves a customer document by their email address.
        """
        try:
            return await self.collection.find_one({"email": email})
        except Exception as e:
            logger.error(f"Error retrieving customer by email ({email}): {e}")
            raise RuntimeError(f"Database error retrieving customer by email: {e}")

    async def get_by_cin(self, cin: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves a customer document by their Corporate Identification Number (CIN).
        """
        try:
            return await self.collection.find_one({"cin": cin})
        except Exception as e:
            logger.error(f"Error retrieving customer by CIN ({cin}): {e}")
            raise RuntimeError(f"Database error retrieving customer by CIN: {e}")

    async def get_by_gst(self, gst: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves a customer document by their GST number.
        """
        try:
            return await self.collection.find_one({"gst": gst})
        except Exception as e:
            logger.error(f"Error retrieving customer by GST ({gst}): {e}")
            raise RuntimeError(f"Database error retrieving customer by GST: {e}")

    async def get_by_pan(self, pan: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves a customer document by their PAN number.
        """
        try:
            return await self.collection.find_one({"pan": pan})
        except Exception as e:
            logger.error(f"Error retrieving customer by PAN ({pan}): {e}")
            raise RuntimeError(f"Database error retrieving customer by PAN: {e}")

    async def get_by_id(self, customer_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves a customer document by their MongoDB ObjectId.
        If the ID format is invalid, returns None.
        """
        try:
            obj_id = ObjectId(customer_id)
        except (InvalidId, TypeError):
            logger.warning(f"Invalid ObjectId format provided: {customer_id}")
            return None

        try:
            return await self.collection.find_one({"_id": obj_id})
        except Exception as e:
            logger.error(f"Error retrieving customer by ID ({customer_id}): {e}")
            raise RuntimeError(f"Database error retrieving customer by ID: {e}")

    async def update(self, customer_id: str, update_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Updates a customer document by their MongoDB ObjectId.
        Returns the updated document.
        """
        try:
            obj_id = ObjectId(customer_id)
        except (InvalidId, TypeError):
            logger.warning(f"Invalid ObjectId format provided for update: {customer_id}")
            return None

        try:
            data = dict(update_data)
            data.pop("_id", None)  # Prevent modifier errors trying to overwrite ObjectId
            
            updated_doc = await self.collection.find_one_and_update(
                {"_id": obj_id},
                {"$set": data},
                return_document=ReturnDocument.AFTER
            )
            return updated_doc
        except Exception as e:
            logger.error(f"Error updating customer ID ({customer_id}): {e}")
            raise RuntimeError(f"Database error during customer update: {e}")

    async def delete(self, customer_id: str) -> bool:
        """
        Deletes a customer document by their MongoDB ObjectId.
        Returns True if deleted, False otherwise.
        """
        try:
            obj_id = ObjectId(customer_id)
        except (InvalidId, TypeError):
            logger.warning(f"Invalid ObjectId format provided for deletion: {customer_id}")
            return False

        try:
            result = await self.collection.delete_one({"_id": obj_id})
            return result.deleted_count > 0
        except Exception as e:
            logger.error(f"Error deleting customer ID ({customer_id}): {e}")
            raise RuntimeError(f"Database error during customer deletion: {e}")
