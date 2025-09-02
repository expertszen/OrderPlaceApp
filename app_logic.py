def calculate_discount(price, discount):
    if not isinstance(price, (int, float)) or not isinstance(discount, (int, float)):
        raise InvalidDiscountError("Price and discount must be numeric")
    if price < 0 or discount < 0:
        raise InvalidDiscountError("Price/discount cannot be negative")
    return price - (price * discount / 100)


def validate_email(email):
    if not isinstance(email, str):
        raise InvalidEmailError("Email must be a string")
    if "@" not in email or "." not in email:
        return False
    return True


def process_order(order_id, quantity):
    if not isinstance(order_id, str):
        raise TypeError("Order ID must be a string")
    if not isinstance(quantity, int):
        raise ValueError("Quantity must be an integer")
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")
    return {"order_id": order_id, "quantity": quantity, "status": "Processed"}