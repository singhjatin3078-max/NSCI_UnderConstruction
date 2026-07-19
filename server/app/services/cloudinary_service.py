# pyrefly: ignore [missing-import]
import asyncio
# pyrefly: ignore [missing-import]
import cloudinary
# pyrefly: ignore [missing-import]
import cloudinary.uploader
from app.core.config import settings
from app.core.logger import logger

cloudinary.config(
    cloud_name=settings.CLOUDINARY_CLOUD_NAME,
    api_key=settings.CLOUDINARY_API_KEY,
    api_secret=settings.CLOUDINARY_API_SECRET,
    secure=True
)

class CloudinaryService:
    """
    Service wrapper around Cloudinary SDK for asynchronous uploading and deletion.
    """
    async def upload_file(self, file_content: bytes, folder: str, filename: str) -> dict:
        """
        Uploads file content to Cloudinary inside the specified folder path.
        """
        def _upload():
            return cloudinary.uploader.upload(
                file_content,
                folder=folder,
                public_id=filename,
                resource_type="auto"
            )
        
        try:
            loop = asyncio.get_running_loop()
            response = await loop.run_in_executor(None, _upload)
            return {
                "secure_url": response.get("secure_url"),
                "public_id": response.get("public_id")
            }
        except Exception as e:
            logger.error(f"Cloudinary upload failed: {e}", exc_info=True)
            raise e

    async def delete_file(self, public_id: str) -> bool:
        """
        Deletes a file from Cloudinary using its public ID.
        """
        def _delete():
            return cloudinary.uploader.destroy(public_id)
            
        try:
            loop = asyncio.get_running_loop()
            response = await loop.run_in_executor(None, _delete)
            return response.get("result") == "ok"
        except Exception as e:
            logger.error(f"Cloudinary delete failed: {e}", exc_info=True)
            return False
