import re
from typing import Dict, Any, Optional
from datetime import datetime
from app.core.logger import logger

class FinancialNormalizationService:
    """
    Service for normalizing parsed financial and metadata values into a consistent machine-readable format.
    """
    
    def normalize_parsed_data(self, document_category: str, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Normalizes all parsed financial values into a consistent machine-readable format.
        """
        logger.info("Normalization Started")
        if not parsed_data:
            logger.info("Normalization Completed")
            return {}
            
        normalized = {}
        try:
            for key, val in parsed_data.items():
                if val is None:
                    continue
                    
                # 1. Monetary/Numeric Values
                monetary_fields = {
                    "total_assets", "current_assets", "fixed_assets", 
                    "total_liabilities", "current_liabilities", "equity",
                    "revenue", "gross_profit", "operating_profit", "net_profit", "expenses",
                    "operating_cash_flow", "investing_cash_flow", "financing_cash_flow", "net_cash_flow",
                    "opening_balance", "closing_balance", "loan_amount"
                }
                
                if key in monetary_fields:
                    norm_val = self.normalize_monetary_value(val)
                    currency = self.detect_currency(val)
                    unit = self.detect_units(val)
                    
                    normalized[key] = norm_val
                    normalized[f"{key}_currency"] = currency
                    normalized[f"{key}_unit"] = unit
                    logger.info(f"Field Normalized: {key}")
                    
                # 2. Percentage
                elif "percent" in key.lower() or key == "interest_rate":
                    normalized[key] = self.normalize_percentage(val)
                    logger.info(f"Field Normalized: {key}")
                    
                # 3. Financial Years / Dates
                elif key == "year_established" or key == "financial_year":
                    normalized[key] = self.normalize_financial_year(val)
                    logger.info(f"Field Normalized: {key}")
                elif "date" in key.lower() or key == "statement_period":
                    normalized[key] = self.normalize_date(val)
                    logger.info(f"Field Normalized: {key}")
                    
                # 4. Special Identifiers
                elif key == "account_number":
                    normalized[key] = self.normalize_account_number(val)
                    logger.info(f"Field Normalized: {key}")
                elif key == "PAN":
                    normalized[key] = self.normalize_pan(val)
                    logger.info(f"Field Normalized: {key}")
                elif key == "GST":
                    normalized[key] = self.normalize_gst(val)
                    logger.info(f"Field Normalized: {key}")
                elif key == "CIN":
                    normalized[key] = self.normalize_cin(val)
                    logger.info(f"Field Normalized: {key}")
                elif "phone" in key.lower() or key == "contact":
                    normalized[key] = self.normalize_phone_number(val)
                    logger.info(f"Field Normalized: {key}")
                else:
                    # Pass-through other string fields (e.g. company_name, industry)
                    if isinstance(val, str):
                        normalized[key] = val.strip()
                    else:
                        normalized[key] = val
                        
            logger.info("Normalization Completed")
            return normalized
        except Exception as e:
            logger.error("Normalization Failed", exc_info=True)
            return {}

    def normalize_monetary_value(self, val: Any) -> Optional[int]:
        """Converts monetary representations to integer amounts."""
        if isinstance(val, (int, float)):
            return int(val)
            
        val_str = str(val).strip()
        
        # Check scale multipliers using boundaries for short forms
        multiplier = 1
        val_lower = val_str.lower()
        if "crore" in val_lower or re.search(r"\bcr\b", val_lower):
            multiplier = 10_000_000
        elif "billion" in val_lower or re.search(r"\bb\b", val_lower):
            multiplier = 1_000_000_000
        elif "million" in val_lower or re.search(r"\bm\b", val_lower):
            multiplier = 1_000_000
        elif "lakh" in val_lower or re.search(r"\bl\b", val_lower):
            multiplier = 100_000
        elif "thousand" in val_lower or re.search(r"\bk\b", val_lower):
            multiplier = 1_000

        # Remove currency symbols and scale names, keeping digits, dots and negative signs
        cleaned = re.sub(r"[^\d.-]", "", val_str)
        if not cleaned:
            return None
            
        try:
            num = float(cleaned)
            return int(num * multiplier)
        except ValueError:
            return None

    def detect_currency(self, val: Any) -> str:
        """Detects currency format from the value (INR, USD, EUR, UNKNOWN)."""
        val_str = str(val).upper()
        if "₹" in val_str or "INR" in val_str or "RUPEE" in val_str or "·" in val_str:
            return "INR"
        elif "$" in val_str or "USD" in val_str or "DOLLAR" in val_str:
            return "USD"
        elif "€" in val_str or "EUR" in val_str or "EURO" in val_str:
            return "EUR"
        return "UNKNOWN"

    def detect_units(self, val: Any) -> str:
        """Detects financial unit multiplier (NUMBER, LAKH, CRORE, MILLION, etc.)."""
        val_str = str(val).lower()
        if "crore" in val_str or re.search(r"\bcr\b", val_str):
            return "CRORE"
        elif "billion" in val_str or re.search(r"\bb\b", val_str):
            return "BILLION"
        elif "million" in val_str or re.search(r"\bm\b", val_str):
            return "MILLION"
        elif "lakh" in val_str or re.search(r"\bl\b", val_str):
            return "LAKH"
        elif "thousand" in val_str or re.search(r"\bk\b", val_str):
            return "THOUSAND"
        return "NUMBER"

    def normalize_percentage(self, val: Any) -> Optional[float]:
        """Converts percentage string to float value."""
        if isinstance(val, (int, float)):
            return float(val)
        val_str = str(val).replace("%", "").strip()
        try:
            return float(val_str)
        except ValueError:
            return None

    def normalize_financial_year(self, val: Any) -> Optional[int]:
        """Normalizes various financial year formats (e.g., FY24, FY2023-24, 2024-25) to ending year integer."""
        if isinstance(val, int):
            return val
            
        val_str = str(val).upper().strip()
        
        # FY2023-24 or 2023-24 or 2024-25
        match_range = re.search(r"(\d{4})-(\d{2,4})", val_str)
        if match_range:
            end_part = match_range.group(2)
            if len(end_part) == 2:
                prefix = match_range.group(1)[:2]
                return int(prefix + end_part)
            return int(end_part)
            
        # FY24
        match_fy_short = re.search(r"FY\s*(\d{2})", val_str)
        if match_fy_short:
            return 2000 + int(match_fy_short.group(1))
            
        # FY2024
        match_fy_long = re.search(r"FY\s*(\d{4})", val_str)
        if match_fy_long:
            return int(match_fy_long.group(1))
            
        # Fallback to single 4-digit number
        match_year = re.search(r"\b(\d{4})\b", val_str)
        if match_year:
            return int(match_year.group(1))
            
        return None

    def normalize_date(self, val: Any) -> Optional[str]:
        """Normalizes diverse date strings to YYYY-MM-DD ISO format."""
        val_str = str(val).strip()
        formats = [
            "%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y",
            "%Y/%m/%d", "%d %b %Y", "%d %B %Y", "%b %d, %Y"
        ]
        for fmt in formats:
            try:
                dt = datetime.strptime(val_str, fmt)
                return dt.date().isoformat()
            except ValueError:
                continue
        return val_str  # return as-is if no formats match

    def normalize_account_number(self, val: Any) -> Optional[str]:
        """Masks account numbers to XXXXXXXX1234 format."""
        val_str = str(val).replace("*", "").replace("X", "").replace("x", "").strip()
        if not val_str:
            return None
        if len(val_str) > 4:
            return "XXXXXXXX" + val_str[-4:]
        return "XXXXXXXX" + val_str

    def normalize_pan(self, val: Any) -> Optional[str]:
        """Converts PAN to uppercase without spaces."""
        return str(val).upper().replace(" ", "").strip()

    def normalize_gst(self, val: Any) -> Optional[str]:
        """Converts GST to uppercase without spaces."""
        return str(val).upper().replace(" ", "").strip()

    def normalize_cin(self, val: Any) -> Optional[str]:
        """Converts CIN to uppercase without spaces."""
        return str(val).upper().replace(" ", "").strip()

    def normalize_phone_number(self, val: Any) -> Optional[str]:
        """Converts phone number to a standard 10 digit string."""
        digits = re.sub(r"\D", "", str(val))
        if len(digits) == 12 and digits.startswith("91"):
            return digits[2:]
        elif len(digits) > 10:
            return digits[-10:]
        return digits
