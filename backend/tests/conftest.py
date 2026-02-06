"""Pytest configuration and fixtures."""

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def sample_rates():
    """Sample FX rate data for testing."""
    return {
        "2024-01-02": {"USD": 1.0956},
        "2024-01-03": {"USD": 1.0919},
        "2024-01-04": {"USD": 1.0945},
        "2024-01-05": {"USD": 1.0921},
    }
