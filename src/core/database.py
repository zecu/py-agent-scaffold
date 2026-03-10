"""
Base de datos centralizada (src/core/database.py)
SQLAlchemy ORM setup, sesiones y base declarativa
"""

from typing import Generator
from sqlalchemy import create_engine, Engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
from src.core.config import get_settings
from src.core.logging import get_logger

logger = get_logger(__name__)

# Configuración
settings = get_settings()

# Crear engine con pool de conexiones optimizado
engine: Engine = create_engine(
    settings.DATABASE_URL,
    poolclass=QueuePool,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=settings.DATABASE_MAX_OVERFLOW,
    pool_timeout=settings.DATABASE_POOL_TIMEOUT,
    pool_recycle=settings.DATABASE_POOL_RECYCLE,
    echo=settings.DEBUG,  # Log SQL si está en DEBUG
)

# SessionLocal para crear sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base declarativa para los modelos
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    Dependencia para FastAPI: abre conexión al inicio de la petición
    y la cierra al terminar.
    
    Uso en endpoints:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    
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
    Con Alembic, esto puede no ser necesario.
    """
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Base de datos inicializada correctamente")
    except Exception as e:
        logger.error(f"❌ Error inicializando base de datos: {e}")
        raise


def close_db() -> None:
    """
    Cierra la conexión a la base de datos.
    Llamar esto en el shutdown de la app.
    """
    try:
        engine.dispose()
        logger.info("✅ Conexión a base de datos cerrada")
    except Exception as e:
        logger.error(f"❌ Error cerrando base de datos: {e}")


@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    """
    Configura SQLite para foreign keys (si se usa SQLite)
    """
    if "sqlite" in str(dbapi_conn):
        cursor = dbapi_conn.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
