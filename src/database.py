"""
Configuración de la base de datos usando SQLAlchemy.
ORM, sesiones y base declarativa para los modelos.
"""

from sqlalchemy import create_engine, Engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
from src.config import get_settings
from src.logger import get_logger

logger = get_logger(__name__)

# Cargamos la configuración
settings = get_settings()

# Crear engine con pool de conexiones
engine: Engine = create_engine(
    settings.DATABASE_URL,
    poolclass=QueuePool,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=settings.DATABASE_MAX_OVERFLOW,
    pool_timeout=settings.DATABASE_POOL_TIMEOUT,
    echo=settings.DEBUG,  # Log SQL si está en DEBUG
)

# Cada instancia de SessionLocal será una sesión de base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para que nuestros modelos (tablas) hereden de ella
Base = declarative_base()


def get_db() -> Session:
    """
    Dependencia para FastAPI: abre conexión al inicio de la petición
    y la cierra al terminar.
    
    Yields:
        Sesión de base de datos
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Error en sesión de base de datos: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def init_db() -> None:
    """
    Inicializa la base de datos creando todas las tablas.
    Llamar esto una sola vez al startup de la app.
    """
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Base de datos inicializada correctamente")
    except Exception as e:
        logger.error(f"Error inicializando base de datos: {e}")
        raise


def close_db() -> None:
    """
    Cierra la conexión a la base de datos.
    Llamar esto en el shutdown de la app.
    """
    try:
        engine.dispose()
        logger.info("Conexión a base de datos cerrada")
    except Exception as e:
        logger.error(f"Error cerrando base de datos: {e}")
