"""
Tests para la aplicación FastAPI.
Ejecutar con: pytest tests/ -v
"""

import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    """Cliente de test para la API"""
    return TestClient(app)


class TestHealthCheck:
    """Tests para health check"""
    
    def test_health_check(self, client):
        """Verifica el endpoint /health"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_health_response_structure(self, client):
        """Verifica la estructura de respuesta"""
        response = client.get("/health")
        data = response.json()
        assert "status" in data
        assert "app" in data
        assert "version" in data


class TestRootEndpoint:
    """Tests para el endpoint raíz"""
    
    def test_root_endpoint(self, client):
        """Verifica el endpoint /"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "app" in data
        assert "version" in data
        assert "environment" in data
        assert "features" in data
    
    def test_features_enabled(self, client):
        """Verifica que las características estén habilitadas"""
        response = client.get("/")
        features = response.json()["features"]
        assert isinstance(features, dict)


class TestDatabaseCheck:
    """Tests para la verificación de BD"""
    
    def test_db_check_endpoint(self, client):
        """Verifica el endpoint /db-check"""
        response = client.get("/db-check")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "database" in data


class TestOpenAPI:
    """Tests para documentación OpenAPI"""
    
    def test_swagger_docs(self, client):
        """Verifica que Swagger esté disponible"""
        response = client.get("/docs")
        assert response.status_code == 200
    
    def test_redoc(self, client):
        """Verifica que ReDoc esté disponible"""
        response = client.get("/redoc")
        assert response.status_code == 200
    
    def test_openapi_schema(self, client):
        """Verifica el esquema OpenAPI"""
        response = client.get("/openapi.json")
        assert response.status_code == 200
        schema = response.json()
        assert "openapi" in schema
        assert "info" in schema
        assert "paths" in schema


# ===== Tests de Ejemplo =====

def test_example_simple(client):
    """Ejemplo de test simple"""
    response = client.get("/health")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_example_async():
    """Ejemplo de test asincrónico"""
    assert True  # Reemplaza con tu lógica


class TestExamples:
    """Clase con tests de ejemplo"""
    
    def test_example_in_class(self):
        """Test dentro de una clase"""
        assert 1 + 1 == 2
    
    def test_with_fixture(self, client):
        """Test usando fixture"""
        assert client is not None
