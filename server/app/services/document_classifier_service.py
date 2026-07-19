import re
from app.core.logger import logger

class DocumentClassifierService:
    """
    Service for classifying document text into specific commercial loan document categories.
    """
    KEYWORDS = {
        "MASTER_COMPANY_PROFILE": [
            "company profile", "about company", "business overview", 
            "company information", "organization profile"
        ],
        "COMMERCIAL_LOAN_APPLICATION": [
            "commercial loan application", "loan amount", "loan purpose", 
            "working capital", "term loan", "applicant information"
        ],
        "BALANCE_SHEET": [
            "balance sheet", "assets", "liabilities", "equity", 
            "total assets", "current assets"
        ],
        "PROFIT_AND_LOSS_STATEMENT": [
            "profit and loss", "statement of profit", "revenue", 
            "gross profit", "net profit", "operating expenses"
        ],
        "CASH_FLOW_STATEMENT": [
            "cash flow", "operating activities", "investing activities", 
            "financing activities", "net cash flow"
        ],
        "ACCOUNT_STATEMENT": [
            "bank statement", "account statement", "opening balance", 
            "closing balance", "debit", "credit", "ifsc", "transaction"
        ],
        "KYC_PACK": [
            "pan", "gst", "cin", "mca", "aadhaar", 
            "certificate of incorporation", "gst registration", 
            "permanent account number", "goods and services tax"
        ]
    }

    def classify_document(self, extracted_text: str) -> str:
        """
        Classifies the document based on extracted text using case-insensitive keyword scores.
        """
        logger.info("Document Classification Started")
        
        if not extracted_text:
            logger.info("Detected Category: UNKNOWN")
            logger.info("Document Classified Successfully")
            return "UNKNOWN"
            
        try:
            text_lower = extracted_text.lower()
            scores = {}
            
            for category, keywords in self.KEYWORDS.items():
                score = 0
                for kw in keywords:
                    # Count all occurrences of keyword
                    score += len(re.findall(re.escape(kw), text_lower))
                scores[category] = score
                
            # Find category with highest score
            max_category = None
            max_score = 0
            
            for category, score in scores.items():
                if score > max_score:
                    max_score = score
                    max_category = category
                    
            if max_score > 0 and max_category:
                logger.info(f"Detected Category: {max_category}")
                logger.info("Document Classified Successfully")
                return max_category
            else:
                logger.info("Detected Category: UNKNOWN")
                logger.info("Document Classified Successfully")
                return "UNKNOWN"
        except Exception as e:
            logger.error("Classification Failed", exc_info=True)
            return "UNKNOWN"
