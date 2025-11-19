"""
Tests for main application endpoints
"""
import pytest
from fastapi.testclient import TestClient


def test_read_root(client: TestClient):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "Hello, DevOps World!" in data["message"]
    assert "timestamp" in data
    assert "hostname" in data


def test_hello_with_name(client: TestClient):
    """Test hello endpoint with name"""
    response = client.get("/hello/Alice")
    assert response.status_code == 200
    
    data = response.json()
    assert "Alice" in data["message"]
    assert "timestamp" in data
    assert "hostname" in data


def test_echo_endpoint(client: TestClient):
    """Test echo endpoint"""
    message = {"message": "Test echo"}
    response = client.post("/echo", json=message)
    
    assert response.status_code == 200
    data = response.json()
    assert data["echo"] == "Test echo"
    assert "timestamp" in data


def test_health_check(client: TestClient):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert "hostname" in data
    assert "version" in data


def test_readiness_check(client: TestClient):
    """Test readiness endpoint"""
    response = client.get("/ready")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "ready"


def test_liveness_check(client: TestClient):
    """Test liveness endpoint"""
    response = client.get("/live")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "alive"


def test_app_info(client: TestClient):
    """Test info endpoint"""
    response = client.get("/info")
    assert response.status_code == 200
    
    data = response.json()
    assert "app" in data
    assert "version" in data
    assert "environment" in data
    assert "hostname" in data


def test_error_endpoint(client: TestClient):
    """Test error handling"""
    response = client.get("/error")
    assert response.status_code == 500
    
    data = response.json()
    assert "error" in data


def test_metrics_endpoint(client: TestClient):
    """Test metrics endpoint"""
    response = client.get("/metrics")
    assert response.status_code == 200


def test_docs_endpoint(client: TestClient):
    """Test that OpenAPI docs are accessible"""
    response = client.get("/docs")
    assert response.status_code == 200


def test_openapi_json(client: TestClient):
    """Test OpenAPI JSON schema"""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    
    data = response.json()
    assert "info" in data
    assert "paths" in data
