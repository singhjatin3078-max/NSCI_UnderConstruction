class CustomerAlreadyExistsError(Exception):
    """Raised when a customer company email is already registered."""
    def __init__(self, message: str = "Customer email already exists"):
        self.message = message
        super().__init__(self.message)

class CustomerNotFoundError(Exception):
    """Raised when a customer cannot be found."""
    def __init__(self, message: str = "Customer not found"):
        self.message = message
        super().__init__(self.message)

class DuplicateCINError(Exception):
    """Raised when a company's CIN already exists in the database."""
    def __init__(self, message: str = "Corporate Identification Number (CIN) already exists"):
        self.message = message
        super().__init__(self.message)

class DuplicateGSTError(Exception):
    """Raised when a company's GST already exists in the database."""
    def __init__(self, message: str = "GST number already exists"):
        self.message = message
        super().__init__(self.message)

class DuplicatePANError(Exception):
    """Raised when a company's PAN already exists in the database."""
    def __init__(self, message: str = "PAN number already exists"):
        self.message = message
        super().__init__(self.message)

class InvalidCredentialsError(Exception):
    """Raised when authentication login credentials are invalid."""
    def __init__(self, message: str = "Invalid email or password"):
        self.message = message
        super().__init__(self.message)

class UnauthorizedError(Exception):
    """Raised when a user lacks authentication credentials."""
    def __init__(self, message: str = "Unauthorized access"):
        self.message = message
        super().__init__(self.message)

class ForbiddenError(Exception):
    """Raised when authenticated users try to access resources above their role authorization."""
    def __init__(self, message: str = "Access forbidden"):
        self.message = message
        super().__init__(self.message)
