"""Tests for FX calculator service."""

from datetime import date

import pytest

from app.models import DailyRate, FrankfurterResponse
from app.services.fx_calculator import fx_calculator
from app.utils.safe_math import calculate_pct_change, safe_divide


class TestSafeMath:
    """Tests for safe math utilities."""

    def test_safe_divide_normal(self):
        """Test normal division."""
        assert safe_divide(10, 2) == 5.0

    def test_safe_divide_by_zero(self):
        """Test division by zero returns default."""
        assert safe_divide(10, 0) == 0.0

    def test_safe_divide_custom_default(self):
        """Test division by zero with custom default."""
        assert safe_divide(10, 0, default=-1.0) == -1.0

    def test_calculate_pct_change_positive(self):
        """Test positive percentage change."""
        result = calculate_pct_change(100, 110)
        assert result == pytest.approx(10.0)

    def test_calculate_pct_change_negative(self):
        """Test negative percentage change."""
        result = calculate_pct_change(100, 90)
        assert result == pytest.approx(-10.0)

    def test_calculate_pct_change_zero_old(self):
        """Test percentage change with zero old value."""
        result = calculate_pct_change(0, 100)
        assert result is None

    def test_calculate_pct_change_no_change(self):
        """Test percentage change with no change."""
        result = calculate_pct_change(100, 100)
        assert result == pytest.approx(0.0)


class TestFXCalculator:
    """Tests for FX calculator service."""

    def test_calculate_daily_rates_empty(self):
        """Test with empty rates."""
        response = FrankfurterResponse(
            base="EUR",
            start_date=date(2024, 1, 2),
            end_date=date(2024, 1, 5),
            rates={},
        )
        result = fx_calculator.calculate_daily_rates(response)
        assert result == []

    def test_calculate_daily_rates_single(self):
        """Test with single rate."""
        response = FrankfurterResponse(
            base="EUR",
            start_date=date(2024, 1, 2),
            end_date=date(2024, 1, 2),
            rates={"2024-01-02": {"USD": 1.0956}},
        )
        result = fx_calculator.calculate_daily_rates(response)

        assert len(result) == 1
        assert result[0].rate == 1.0956
        assert result[0].pct_change is None

    def test_calculate_daily_rates_multiple(self):
        """Test with multiple rates."""
        response = FrankfurterResponse(
            base="EUR",
            start_date=date(2024, 1, 2),
            end_date=date(2024, 1, 4),
            rates={
                "2024-01-02": {"USD": 1.0956},
                "2024-01-03": {"USD": 1.0919},
                "2024-01-04": {"USD": 1.0945},
            },
        )
        result = fx_calculator.calculate_daily_rates(response)

        assert len(result) == 3
        assert result[0].pct_change is None
        assert result[1].pct_change is not None
        assert result[2].pct_change is not None

    def test_calculate_daily_rates_sorted(self):
        """Test that results are sorted by date."""
        response = FrankfurterResponse(
            base="EUR",
            start_date=date(2024, 1, 2),
            end_date=date(2024, 1, 4),
            rates={
                "2024-01-04": {"USD": 1.0945},
                "2024-01-02": {"USD": 1.0956},
                "2024-01-03": {"USD": 1.0919},
            },
        )
        result = fx_calculator.calculate_daily_rates(response)

        assert result[0].date == date(2024, 1, 2)
        assert result[1].date == date(2024, 1, 3)
        assert result[2].date == date(2024, 1, 4)

    def test_calculate_totals_empty(self):
        """Test totals with empty rates."""
        result = fx_calculator.calculate_totals([])

        assert result.start_rate == 0.0
        assert result.end_rate == 0.0
        assert result.total_pct_change is None
        assert result.mean_rate == 0.0

    def test_calculate_totals(self):
        """Test totals calculation."""
        daily_rates = [
            DailyRate(date=date(2024, 1, 2), rate=1.0956, pct_change=None),
            DailyRate(date=date(2024, 1, 3), rate=1.0919, pct_change=-0.3377),
            DailyRate(date=date(2024, 1, 4), rate=1.0945, pct_change=0.2381),
            DailyRate(date=date(2024, 1, 5), rate=1.0921, pct_change=-0.2193),
        ]
        result = fx_calculator.calculate_totals(daily_rates)

        assert result.start_rate == 1.0956
        assert result.end_rate == 1.0921
        assert result.total_pct_change is not None
        expected_mean = (1.0956 + 1.0919 + 1.0945 + 1.0921) / 4
        assert result.mean_rate == pytest.approx(expected_mean)
