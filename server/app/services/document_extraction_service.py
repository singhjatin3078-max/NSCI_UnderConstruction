# pyrefly: ignore [missing-import]
import fitz
import asyncio
import re
from app.core.logger import logger

class DocumentExtractionService:
    """
    Service for extracting and cleaning text from digital PDF documents.
    """
    @staticmethod
    def clean_extracted_text(text: str) -> str:
        """
        Cleans extracted text by normalizing line breaks and removing consecutive duplicate whitespaces.
        """
        lines = [line.strip() for line in text.splitlines()]
        cleaned_lines = []
        consecutive_empty = 0
        
        for line in lines:
            if not line:
                consecutive_empty += 1
                if consecutive_empty <= 1:
                    cleaned_lines.append("")
            else:
                consecutive_empty = 0
                # Replace multiple spaces/tabs with a single space
                line = re.sub(r'[ \t]+', ' ', line)
                cleaned_lines.append(line)
                
        return "\n".join(cleaned_lines).strip()

    async def extract_text_from_pdf(self, file_bytes: bytes) -> str:
        """
        Extracts cleaned text from PDF file bytes.
        """
        logger.info("Document Extraction Started")
        
        def _extract():
            try:
                doc = fitz.open(stream=file_bytes, filetype="pdf")
                text_list = []
                for page in doc:
                    text_list.append(page.get_text())
                raw_text = "\n".join(text_list)
                return self.clean_extracted_text(raw_text)
            except Exception as e:
                logger.error(f"PyMuPDF extraction failed: {e}", exc_info=True)
                raise e
                
        try:
            loop = asyncio.get_running_loop()
            cleaned_text = await loop.run_in_executor(None, _extract)
            logger.info("Document Extraction Successful")
            return cleaned_text
        except Exception as e:
            logger.error("Document Extraction Failed")
            raise e
