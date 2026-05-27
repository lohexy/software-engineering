import pytest
from verified_discount_calculator import DiscountCalculator

def test_verified_senior():
    calc = DiscountCalculator()
    assert calc.calculate_discount(100, 65) == 15

def test_verified_negative():
    calc = DiscountCalculator()
    with pytest.raises(ValueError):
        calc.calculate_discount(-100, 25)