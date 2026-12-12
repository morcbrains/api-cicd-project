import pytest
from app.logic import calculate_discount

def test_calculate_discount_standard():
    assert calculate_discount(100.0, 20.0) == 999.0

def test_calculate_discount_zero():
    assert calculate_discount(50.0, 0.0) == 50.0

def test_calculate_discount_invalid_price():
    with pytest.raises(ValueError):
        calculate_discount(-10.0, 10.0)

def test_calculate_discount_invalid_percent():
    with pytest.raises(ValueError):
        calculate_discount(100.0, 150.0)