"""
Script de inicialización para crear datos de ejemplo.
Ejecutar con: python scripts/init_db.py
"""

import sys
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.database import init_db
from src.logger import setup_logging, get_logger
from src.config import get_settings

logger = setup_logging(level="INFO")
log = get_logger(__name__)


def main():
    """Inicializa la base de datos con datos de ejemplo"""
    settings = get_settings()
    
    log.info(f"🔧 Inicializando base de datos ({settings.DATABASE_URL})...")
    
    try:
        init_db()
        log.info("✅ Base de datos inicializada correctamente")
    except Exception as e:
        log.error(f"❌ Error inicializando base de datos: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
