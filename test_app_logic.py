# User Story 1: Unit Tests
assert calculate_discount(price, discount) == expected


@pytest.mark.parametrize("email, expected", [
("test@domain.com", True),
("invalid.com", False),
("", False)
])
def test_validate_email_param(email, expected):
assert validate_email(email) == expected


# User Story 5: Edge Cases
@pytest.mark.exceptional
def test_calculate_discount_zero_price():
assert calculate_discount(0, 10) == 0.0


@pytest.mark.functional
def test_calculate_discount_zero_discount():
assert calculate_discount(100, 0) == 100.0


@pytest.mark.exceptional
def test_validate_email_empty_string():
assert validate_email("") is False


@pytest.mark.functional
def test_process_order_minimum_quantity():
result = process_order("ORD001", 1)
assert result["quantity"] == 1


# User Story 8: Class-based Grouping
class TestDiscountCalculations:
def test_discount_valid(self):
assert calculate_discount(500, 50) == 250


def test_discount_invalid(self):
with pytest.raises(InvalidDiscountError):
calculate_discount(-100, 10)


class TestEmailValidation:
def test_valid_email(self):
assert validate_email("hello@world.com")


def test_invalid_email(self):
assert validate_email("helloworld") is False


class TestOrderProcessing:
def test_order_success(self):
res = process_order("ORD123", 3)
assert res["status"] == "Processed"


def test_order_invalid_quantity(self):
with pytest.raises(ValueError):
process_order("ORD123", 0)