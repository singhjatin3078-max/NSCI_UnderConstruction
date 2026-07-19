import re
from typing import Dict, Any, Optional
from app.core.logger import logger

class FinancialParserService:
    """
    Service for parsing structured financial/business information from the extracted text based on the detected document category.
    """
    def parse_document(self, document_category: str, extracted_text: str) -> Dict[str, Any]:
        """
        Parses structured financial/business information from the extracted text based on the detected document category.
        """
        logger.info("Financial Parsing Started")
        if not extracted_text:
            logger.info("Parsed Fields: 0")
            logger.info("Financial Parsing Completed")
            return {}
            
        try:
            if document_category == "BALANCE_SHEET":
                parsed = self.parse_balance_sheet(extracted_text)
            elif document_category == "PROFIT_AND_LOSS_STATEMENT":
                parsed = self.parse_profit_loss(extracted_text)
            elif document_category == "CASH_FLOW_STATEMENT":
                parsed = self.parse_cash_flow(extracted_text)
            elif document_category == "ACCOUNT_STATEMENT":
                parsed = self.parse_bank_statement(extracted_text)
            elif document_category == "COMMERCIAL_LOAN_APPLICATION":
                parsed = self.parse_loan_application(extracted_text)
            elif document_category == "MASTER_COMPANY_PROFILE":
                parsed = self.parse_company_profile(extracted_text)
            elif document_category == "KYC_PACK":
                parsed = self.parse_kyc_pack(extracted_text)
            else:
                parsed = {}
                
            # Filter out None values to keep JSON clean
            parsed_cleaned = {k: v for k, v in parsed.items() if v is not None}
            logger.info(f"Parsed Fields: {list(parsed_cleaned.keys())}")
            logger.info("Financial Parsing Completed")
            return parsed_cleaned
        except Exception as e:
            logger.error("Parser Failed", exc_info=True)
            return {}

    def _extract_numeric(self, text: str, patterns: list) -> Optional[str]:
        """Helper to find numeric value string using a list of regex patterns."""
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None

    def _extract_string(self, text: str, patterns: list) -> Optional[str]:
        """Helper to find string value using a list of regex patterns."""
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None

    def parse_balance_sheet(self, text: str) -> Dict[str, Any]:
        """Extracts key Balance Sheet figures."""
        line_pattern = r":?\s*([^\n\r]+)"
        return {
            "total_assets": self._extract_numeric(text, [r"total\s+assets" + line_pattern]),
            "current_assets": self._extract_numeric(text, [r"current\s+assets" + line_pattern]),
            "fixed_assets": self._extract_numeric(text, [r"fixed\s+assets" + line_pattern]),
            "total_liabilities": self._extract_numeric(text, [r"total\s+liabilities" + line_pattern]),
            "current_liabilities": self._extract_numeric(text, [r"current\s+liabilities" + line_pattern]),
            "equity": self._extract_numeric(text, [r"equity" + line_pattern])
        }

    def parse_profit_loss(self, text: str) -> Dict[str, Any]:
        """Extracts Profit & Loss Statement metrics."""
        line_pattern = r":?\s*([^\n\r]+)"
        return {
            "revenue": self._extract_numeric(text, [r"revenue" + line_pattern]),
            "gross_profit": self._extract_numeric(text, [r"gross\s+profit" + line_pattern]),
            "operating_profit": self._extract_numeric(text, [r"operating\s+profit" + line_pattern]),
            "net_profit": self._extract_numeric(text, [r"net\s+profit" + line_pattern]),
            "expenses": self._extract_numeric(text, [r"expenses" + line_pattern])
        }

    def parse_cash_flow(self, text: str) -> Dict[str, Any]:
        """Extracts Cash Flow Statement sections."""
        line_pattern = r":?\s*([^\n\r]+)"
        return {
            "operating_cash_flow": self._extract_numeric(text, [r"operating\s+(?:activities|cash\s+flow)" + line_pattern]),
            "investing_cash_flow": self._extract_numeric(text, [r"investing\s+(?:activities|cash\s+flow)" + line_pattern]),
            "financing_cash_flow": self._extract_numeric(text, [r"financing\s+(?:activities|cash\s+flow)" + line_pattern]),
            "net_cash_flow": self._extract_numeric(text, [r"net\s+cash\s+flow" + line_pattern])
        }

    def parse_bank_statement(self, text: str) -> Dict[str, Any]:
        """Extracts Bank Account Statement details."""
        line_pattern = r":?\s*([^\n\r]+)"
        raw_acct = self._extract_string(text, [
            r"account\s+number:?\s*(\w+)"
        ])
        
        masked_acct = None
        if raw_acct:
            if len(raw_acct) > 4:
                masked_acct = "*" * (len(raw_acct) - 4) + raw_acct[-4:]
            else:
                masked_acct = raw_acct
                
        return {
            "bank_name": self._extract_string(text, [r"bank\s+name" + line_pattern]),
            "account_number": masked_acct,
            "statement_period": self._extract_string(text, [r"statement\s+period" + line_pattern]),
            "opening_balance": self._extract_numeric(text, [r"opening\s+balance" + line_pattern]),
            "closing_balance": self._extract_numeric(text, [r"closing\s+balance" + line_pattern])
        }

    def parse_loan_application(self, text: str) -> Dict[str, Any]:
        """Extracts Commercial Loan Application details."""
        line_pattern = r":?\s*([^\n\r]+)"
        return {
            "loan_amount": self._extract_numeric(text, [r"loan\s+amount" + line_pattern]),
            "loan_type": self._extract_string(text, [r"loan\s+type" + line_pattern]),
            "loan_purpose": self._extract_string(text, [r"loan\s+purpose" + line_pattern]),
            "requested_tenure": self._extract_string(text, [
                r"(?:requested\s+tenure|repayment\s+tenure|tenure)" + line_pattern
            ])
        }

    def parse_company_profile(self, text: str) -> Dict[str, Any]:
        """Extracts Company Profile description and info."""
        line_pattern = r":?\s*([^\n\r]+)"
        return {
            "company_name": self._extract_string(text, [r"company\s+name" + line_pattern]),
            "industry": self._extract_string(text, [r"industry" + line_pattern]),
            "business_description": self._extract_string(text, [r"business\s+description" + line_pattern]),
            "year_established": self._extract_string(text, [r"year\s+established" + line_pattern])
        }

    def parse_kyc_pack(self, text: str) -> Dict[str, Any]:
        """Extracts Indian business KYC documents information."""
        line_pattern = r":?\s*([^\n\r]+)"
        return {
            "company_name": self._extract_string(text, [r"company\s+name" + line_pattern]),
            "PAN": self._extract_string(text, [r"PAN" + line_pattern]),
            "GST": self._extract_string(text, [r"GST" + line_pattern]),
            "CIN": self._extract_string(text, [r"CIN" + line_pattern]),
            "registered_address": self._extract_string(text, [r"registered\s+address" + line_pattern])
        }
