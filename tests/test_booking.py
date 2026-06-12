import pytest
from booking import (
    calculate_total_price,
    apply_seasonal_discount,
    calculate_tax,
    get_price_category,
    format_booking_summary,
)


def test_calculate_total_price_returns_correct_value():
    """100 USD/night * 5 nights * 2 guests = 1000.0"""
    result = calculate_total_price(base_price=100.0, nights=5, guests=2)
    assert result == 1000.0


def test_apply_seasonal_discount_applies_january_discount():
    """January has 15% off — 1000 * 0.85 = 850.0"""
    result = apply_seasonal_discount(price=1000.0, month=1)
    assert result == 850.0


def test_apply_seasonal_discount_applies_no_discount_in_peak_month():
    """July has 0% discount — price should be unchanged"""
    result = apply_seasonal_discount(price=1000.0, month=7)
    assert result == 1000.0


def test_calculate_tax_returns_correct_amount_for_france():
    """France tax rate is 20% — tax on 500 = 100.0"""
    result = calculate_tax(price=500.0, country="france")
    assert result == 100.0


def test_calculate_tax_returns_correct_amount_for_japan():
    """Japan tax rate is 10% — tax on 200 = 20.0"""
    result = calculate_tax(price=200.0, country="japan")
    assert result == 20.0


def test_get_price_category_returns_budget_for_low_price():
    """Prices under 500 should be categorised as 'budget'"""
    result = get_price_category(total_price=299.99)
    assert result == "budget"


def test_get_price_category_returns_mid_range_for_moderate_price():
    """Prices between 500 and 2000 inclusive should be 'mid-range'"""
    result = get_price_category(total_price=1200.0)
    assert result == "mid-range"


def test_get_price_category_returns_luxury_for_high_price():
    """Prices above 2000 should be categorised as 'luxury'"""
    result = get_price_category(total_price=3500.0)
    assert result == "luxury"


def test_format_booking_summary_returns_correctly_formatted_string():
    """Summary should include trip name, destination, total price, guests, and per-person price"""
    result = format_booking_summary(
        trip_name="Paris Escape",
        destination="France",
        total_price=1200.0,
        guests=2,
    )
    assert "Paris Escape" in result
    assert "France" in result
    assert "$1200.00" in result
    assert "2" in result
    assert "$600.00" in result


def test_calculate_total_price_raises_for_zero_nights():
    """nights=0 is not a valid booking and must raise ValueError"""
    with pytest.raises(ValueError):
        calculate_total_price(base_price=100.0, nights=0, guests=2)


def test_calculate_total_price_raises_for_zero_guests():
    """guests=0 is not a valid booking and must raise ValueError"""
    with pytest.raises(ValueError):
        calculate_total_price(base_price=100.0, nights=5, guests=0)


def test_apply_seasonal_discount_raises_for_month_zero():
    """month=0 is out of range and must raise ValueError"""
    with pytest.raises(ValueError):
        apply_seasonal_discount(price=1000.0, month=0)


def test_apply_seasonal_discount_raises_for_month_thirteen():
    """month=13 is out of range and must raise ValueError"""
    with pytest.raises(ValueError):
        apply_seasonal_discount(price=1000.0, month=13)


def test_get_price_category_raises_for_negative_price():
    """A negative total price is invalid and must raise ValueError"""
    with pytest.raises(ValueError):
        get_price_category(total_price=-50.0)


def test_calculate_tax_raises_for_unknown_country():
    """An unrecognised country should raise ValueError, not silently return 0"""
    with pytest.raises(ValueError):
        calculate_tax(price=500.0, country="mars")
