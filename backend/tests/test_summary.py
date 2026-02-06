"""Tests for summary endpoint."""

import pytest


def test_summary_requires_start_and_end(client):
    """Test that summary endpoint requires start and end dates."""
    response = client.get("/summary")
    assert response.status_code == 422


def test_summary_with_valid_dates(client):
    """Test summary with valid date range."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05")
    assert response.status_code == 200


def test_summary_response_structure(client):
    """Test that summary response has expected fields."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05")
    data = response.json()

    assert data["from"] == "EUR"
    assert data["to"] == "USD"
    assert "start" in data
    assert "end" in data
    assert "start_rate" in data
    assert "end_rate" in data
    assert "mean_rate" in data


def test_summary_no_days_by_default(client):
    """Test that days is None by default."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05")
    data = response.json()
    assert data["days"] is None


def test_summary_with_daily_breakdown(client):
    """Test summary with daily breakdown."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05&breakdown=day")
    data = response.json()

    assert data["days"] is not None
    assert isinstance(data["days"], list)


def test_summary_days_has_daily_rates(client):
    """Test that days contains daily rate data."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05&breakdown=day")
    data = response.json()

    if data["days"]:
        first_day = data["days"][0]
        assert "date" in first_day
        assert "rate" in first_day
        assert "pct_change" in first_day


def test_summary_flat_totals_structure(client):
    """Test that totals fields are at top level (flat structure)."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05")
    data = response.json()

    assert "start_rate" in data
    assert "end_rate" in data
    assert "total_pct_change" in data
    assert "mean_rate" in data


def test_summary_breakdown_none_returns_no_days(client):
    """Test that breakdown=none explicitly returns no days."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05&breakdown=none")
    data = response.json()
    assert data["days"] is None


def test_summary_breakdown_invalid_value_rejected(client):
    """Test that invalid breakdown value is rejected."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05&breakdown=invalid")
    assert response.status_code == 422


def test_summary_days_includes_pct_change(client):
    """Test that daily breakdown includes percentage change calculations."""
    response = client.get("/summary?start=2024-01-02&end=2024-01-05&breakdown=day")
    data = response.json()

    assert data["days"] is not None
    # First day should have None pct_change (no previous day to compare)
    if len(data["days"]) > 0:
        assert data["days"][0]["pct_change"] is None
    # Subsequent days should have pct_change calculated
    if len(data["days"]) > 1:
        assert data["days"][1]["pct_change"] is not None