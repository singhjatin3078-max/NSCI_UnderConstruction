# pyrefly: ignore [missing-import]
from bson import ObjectId
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, List, Dict, Any

class DocumentRepository:
    """
    Repository class interacting with the 'uploaded_documents' MongoDB collection.
    """
    def __init__(self, database: AsyncIOMotorDatabase):
        self.collection = database["uploaded_documents"]

    async def create_document(self, document_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inserts a new uploaded document metadata record.
        """
        result = await self.collection.insert_one(document_data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return doc

    async def get_document_by_id(self, document_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves an uploaded document metadata record by its ID.
        """
        try:
            obj_id = ObjectId(document_id)
        except Exception:
            return None
        return await self.collection.find_one({"_id": obj_id})

    async def get_documents_by_application(self, application_id: str) -> List[Dict[str, Any]]:
        """
        Retrieves all uploaded document metadata records associated with a specific loan application.
        """
        cursor = self.collection.find({"application_id": application_id})
        return await cursor.to_list(length=None)

    async def update_document(self, document_id: str, update_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Updates fields of an uploaded document metadata record.
        """
        try:
            obj_id = ObjectId(document_id)
        except Exception:
            return None
            
        result = await self.collection.update_one(
            {"_id": obj_id},
            {"$set": update_data}
        )
        if result.matched_count == 0:
            return None
        return await self.collection.find_one({"_id": obj_id})

    async def delete_document(self, document_id: str) -> bool:
        """
        Deletes an uploaded document metadata record.
        """
        try:
            obj_id = ObjectId(document_id)
        except Exception:
            return False
            
        result = await self.collection.delete_one({"_id": obj_id})
        return result.deleted_count > 0
