"""
Custom exception classes for OrderPlaceApp.
These provide more meaningful error handling than generic TypeError/ValueError.
"""

class InvalidEmailError(Exception):
    """Raised when an email validation fails."""
    def __init__(self, email, message="Invalid email address"):
        self.email = email
        self.message = message
        super().__init__(f"{message}: {email}")


class InvalidDiscountError(Exception):
    """Raised when a discount value is invalid (e.g., negative or > 100%)."""
    def __init__(self, discount, message="Invalid discount percentage"):
        self.discount = discount
        self.message = message
        super().__init__(f"{message}: {discount}")