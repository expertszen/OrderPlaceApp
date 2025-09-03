"""
PyTest Test Suite for OrderPlaceApp
Covers: Unit tests, exception handling, parameterization, edge cases,
markers, coverage, and test class refactoring.
"""

import pytest
from app_logic import calculate_discount, validate_email, process_order
from exceptions import InvalidEmailError, InvalidDiscountError


# ------------------------------
# User Story 1: Functional Tests
# ------------------------------
@pytest.mark.functional
def test_calculate_discount_basic():
    assert calculate_discount(100, 10) == 90.0
    assert calculate_discount(200, 20) == 160.0

@pytest.mark.functional
def test_validate_email_basic():
    assert validate_email("user@example.com") is True
    assert validate_email("invalid-email") is False

@pytest.mark.functional
def test_process_order_basic():
    result = process_order("ORD123", 2)
    assert "ORD123" in result
    assert "processed" in result.lower()


# ------------------------------
# User Story 2: Exceptional Scenarios
# ------------------------------
@pytest.mark.exceptional
def test_calculate_discount_invalid_type():
    with pytest.raises(TypeError):
        calculate_discount("100", 10)

@pytest.mark.exceptional
def test_process_order_invalid_quantity():
    with pytest.raises(ValueError):
        process_order("ORD123", -1)

@pytest.mark.exceptional
def test_process_order_invalid_orderid():
    with pytest.raises(TypeError):
        process_order(123, 1)


# ------------------------------
# User Story 3: Custom Exceptions
# ------------------------------
@pytest.mark.exceptional
def test_validate_email_custom_exception():
    with pytest.raises(InvalidEmailError):
        validate_email("bad-email@", strict=True)

@pytest.mark.exceptional
def test_calculate_discount_custom_exception():
    with pytest.raises(InvalidDiscountError):
        calculate_discount(100, 150)  # invalid >100% discount


# ------------------------------
# User Story 4: Parameterized Tests
# ------------------------------
@pytest.mark.functional
@pytest.mark.parametrize("price, discount, expected", [
    (100, 10, 90.0),
    (50, 20, 40.0),
    (200, 0, 200.0),
])
def test_calculate_discount_param(price, discount, expected):
    assert calculate_discount(price, discount) == expected

@pytest.mark.functional
@pytest.mark.parametrize("email, expected", [
    ("valid@example.com", True),
    ("noatsymbol.com", False),
    ("", False),
])
def test_validate_email_param(email, expected):
    assert validate_email(email) == expected


# ------------------------------
# User Story 5: Edge/Boundary Cases
# ------------------------------
@pytest.mark.exceptional
def test_calculate_discount_edge_zero_price():
    # 0 price should always return 0.0
    assert calculate_discount(0, 10) == 0.0

@pytest.mark.functional
def test_calculate_discount_edge_zero_discount():
    # Discount 0% means original price
    assert calculate_discount(100, 0) == 100.0

@pytest.mark.functional
def test_process_order_minimum_valid():
    result = process_order("ORD001", 1)
    assert "ORD001" in result


# ------------------------------
# User Story 6: Markers
# Run selectively:
#   pytest -v -m functional
#   pytest -v -m exceptional
# ------------------------------


# ------------------------------
# User Story 8: Refactor Tests into Classes
# ------------------------------
class TestDiscountCalculations:
    """Tests related to calculate_discount function."""

    def test_valid_discount(self):
        assert calculate_discount(500, 10) == 450.0

    def test_invalid_discount_custom(self):
        with pytest.raises(InvalidDiscountError):
            calculate_discount(100, 200)


class TestEmailValidation:
    """Tests related to validate_email function."""

    def test_valid_email(self):
        assert validate_email("hello@test.com")

    def test_invalid_email(self):
        assert validate_email("not-an-email") is False


class TestOrderProcessing:
    """Tests related to process_order function."""

    def test_valid_order(self):
        result = process_order("ORD789", 3)
        assert "ORD789" in result

    def test_negative_quantity(self):
        with pytest.raises(ValueError):
            process_order("ORD789", -2)