"""Tests for health endpoint."""


def test_health_endpoint_returns_ok(client):
    """Test that health endpoint returns 200 OK."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_response_structure(client):
    """Test that health response has expected fields."""
    response = client.get("/health")
    data = response.json()

    assert "status" in data
    assert "api_available" in data
    assert "fallback_available" in data
    assert "cache_entries" in data
    assert "cache_max_size" in data


def test_health_status_is_ok(client):
    """Test that health status is 'ok'."""
    response = client.get("/health")
    data = response.json()
    assert data["status"] == "ok"


def test_fallback_is_available(client):
    """Test that fallback data is available."""
    response = client.get("/health")
    data = response.json()
    assert data["fallback_available"] is True
