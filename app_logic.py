from exceptions import InvalidEmailError, InvalidDiscountError

def calculate_discount(price, discount):
    if not isinstance(price, (int, float)) or not isinstance(discount, (int, float)):
        raise TypeError("Price and discount must be numeric")
    if discount < 0 or discount > 100:
        raise InvalidDiscountError(discount)
    return price - (price * discount / 100.0)


def validate_email(email, strict=False):
    import re
    if not isinstance(email, str):
        raise TypeError("Email must be a string")
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern, email):
        return True
    if strict:
        raise InvalidEmailError(email)
    return False


def process_order(order_id, quantity):
    if not isinstance(order_id, str):
        raise TypeError("Order ID must be a string")
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    return f"Order {order_id} processed with quantity {quantity}"