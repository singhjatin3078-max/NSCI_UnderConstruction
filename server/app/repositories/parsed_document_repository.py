# pyrefly: ignore [missing-import]
from bson import ObjectId
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, Dict, Any

class ParsedDocumentRepository:
    """
    Repository class interacting with the 'parsed_documents' MongoDB collection.
    """
    def __init__(self, database: AsyncIOMotorDatabase):
        self.collection = database["parsed_documents"]

    async def create_parsed_document(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inserts a new parsed document metadata record.
        """
        result = await self.collection.insert_one(parsed_data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return doc

    async def get_parsed_document_by_doc_id(self, document_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves the parsed financial data associated with a specific uploaded document.
        """
        return await self.collection.find_one({"document_id": document_id})

    async def delete_parsed_document_by_doc_id(self, document_id: str) -> bool:
        """
        Deletes the parsed document data.
        """
        result = await self.collection.delete_one({"document_id": document_id})
        return result.deleted_count > 0
