import logging
import sys

# Configure standard console logging with timestamp, level, and message formats
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

logger = logging.getLogger("loanai_backend")
