# pyrefly: ignore [missing-import]
from bson import ObjectId
# pyrefly: ignore [missing-import]
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, List, Dict, Any

class LoanRepository:
    """
    Repository class interacting with the 'loan_applications' MongoDB collection.
    """
    def __init__(self, database: AsyncIOMotorDatabase):
        self.collection = database["loan_applications"]

    async def create_application(self, application_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inserts a new loan application document.
        """
        result = await self.collection.insert_one(application_data)
        doc = await self.collection.find_one({"_id": result.inserted_id})
        return doc

    async def get_application_by_id(self, application_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieves a loan application document by its ID.
        """
        try:
            obj_id = ObjectId(application_id)
        except Exception:
            return None
        return await self.collection.find_one({"_id": obj_id})

    async def get_all_customer_applications(self, customer_id: str) -> List[Dict[str, Any]]:
        """
        Retrieves all loan applications associated with a specific customer.
        """
        cursor = self.collection.find({"customer_id": customer_id})
        return await cursor.to_list(length=None)

    async def update_application(self, application_id: str, update_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Updates fields of a loan application document.
        """
        try:
            obj_id = ObjectId(application_id)
        except Exception:
            return None
        
        result = await self.collection.update_one(
            {"_id": obj_id},
            {"$set": update_data}
        )
        if result.matched_count == 0:
            return None
        return await self.collection.find_one({"_id": obj_id})

    async def delete_application(self, application_id: str) -> bool:
        """
        Deletes a loan application document.
        """
        try:
            obj_id = ObjectId(application_id)
        except Exception:
            return False
            
        result = await self.collection.delete_one({"_id": obj_id})
        return result.deleted_count > 0
