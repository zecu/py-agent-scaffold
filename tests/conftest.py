"""
Configuración global para pytest.
Fixtures y configuraciones compartidas.
"""

import pytest
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

# Cambiar a BD de test
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from main import app
from src.database import Base, get_db


@pytest.fixture(scope="session")
def test_engine():
    """Motor de BD para tests (en memoria)"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    return engine


@pytest.fixture
def test_db(test_engine):
    """Sesión de BD para cada test"""
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )
    db = TestingSessionLocal()
    
    # Inyectar sesión de test
    def override_get_db():
        try:
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield db
    
    # Limpiar
    app.dependency_overrides.clear()
    db.close()


@pytest.fixture
def client():
    """Cliente FastAPI para tests"""
    return TestClient(app)
