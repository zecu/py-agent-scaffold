# Arquitectura de Proyecto

Proyecto FastAPI profesional con arquitectura modular y separación de responsabilidades.

## Estructura de Directorios

```
.
├── main.py                      # Punto de entrada de la aplicación
├── pyproject.toml              # Configuración del proyecto
├── Dockerfile                  # Contenedor Docker
├── docker-compose.yml          # Orquestación de contenedores
├── .env.example                # Variables de entorno
├── .gitignore
├── README.md
├── ARCHITECTURE.md             # Este archivo
│
├── src/                        # Código fuente principal
│   ├── models.py              # Modelos SQLAlchemy (ORM)
│   │
│   ├── core/                  # Infraestructura y configuración
│   │   ├── __init__.py
│   │   ├── config.py          # Configuración con Pydantic Settings
│   │   ├── database.py        # SQLAlchemy setup y sesiones
│   │   ├── logging.py         # Sistema de logging con JSON
│   │   └── monitoring.py      # OpenTelemetry + Jaeger
│   │
│   ├── api/                   # Endpoints HTTP (versionados)
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── endpoints/
│   │           ├── __init__.py
│   │           ├── agents.py  # CRUD endpoints para agentes
│   │           ├── tasks.py   # CRUD endpoints para tareas
│   │           └── health.py  # Health checks y readiness probes
│   │
│   ├── schemas/               # Validación de datos (Pydantic)
│   │   ├── __init__.py
│   │   ├── agent.py           # AgentCreate, AgentUpdate, AgentResponse
│   │   └── task.py            # TaskCreate, TaskUpdate, TaskResponse
│   │
│   ├── crud/                  # Acceso a datos (Data Access Layer)
│   │   ├── __init__.py
│   │   ├── base.py            # CRUDBase genérico
│   │   ├── agent.py           # Operaciones específicas de Agent
│   │   └── task.py            # Operaciones específicas de Task
│   │
│   └── services/              # Lógica de negocio
│       ├── __init__.py
│       ├── agent_service.py   # Lógica de agentes
│       └── task_service.py    # Lógica de tareas
│
├── alembic/                   # Migraciones de base de datos
│   ├── alembic.ini
│   ├── env.py
│   ├── script.py.mako
│   ├── versions/              # Archivos de migración
│   └── ...
│
└── tests/                     # Pruebas unitarias (futuro)
    ├── __init__.py
    └── test_api.py
```

## Capas de Arquitectura

### 1. **Core (src/core/)**
Infraestructura y servicios transversales:

- **config.py**: Configuración centralizada con validación de Pydantic
  - Variables de entorno
  - Propiedades computed (ej: `is_production`, `sqlalchemy_database_url`)
  - Singleton con `@lru_cache`

- **database.py**: Gestión de base de datos
  - SQLAlchemy engine con connection pooling optimizado
  - SessionLocal para inyección de dependencias
  - Base declarativo para modelos
  - `get_db()` como dependencia de FastAPI
  - Funciones de ciclo de vida: `init_db()`, `close_db()`

- **logging.py**: Sistema de logging profesional
  - Formato JSON o texto configurable
  - Logging estructurado con campos adicionales
  - Timestamps con timezone
  - `setup_logging()` y `get_logger()` helpers

- **monitoring.py**: Observabilidad con OpenTelemetry
  - Integración con Jaeger para tracing distribuido
  - Auto-instrumentación de FastAPI
  - Auto-instrumentación de SQLAlchemy
  - Auto-instrumentación de requests HTTP

### 2. **Models (src/models.py)**
Definición de modelos SQLAlchemy (ORM):

```
BaseModel (clase abstracta)
├── Agent
├── AgentLog
└── Task
```

Cada modelo incluye:
- Timestamps con timezone (`created_at`, `updated_at`)
- Índices optimizados
- Métodos `__repr__` descriptivos
- Docstrings detallados

### 3. **Schemas (src/schemas/)**
Validación de datos con Pydantic v2:

Patrón para cada recurso:
- `*Base`: Campo comunes
- `*Create`: Datos para crear
- `*Update`: Datos para actualizar (campos opcionales)
- `*Response`: Datos para respuestas (incluye ID y timestamps)

Ejemplo:
```python
class AgentCreate(AgentBase): pass
class AgentUpdate(BaseModel): ...
class AgentResponse(AgentBase): id, created_at, updated_at
```

### 4. **CRUD (src/crud/)**
Acceso a datos (Data Access Layer):

- **base.py**: `CRUDBase[Model, Create, Update]`
  - Genérico, reutilizable
  - Métodos: `create()`, `get()`, `get_multi()`, `update()`, `delete()`

- **agent.py**: `CRUDAgent` específico
  - `get_by_name()`
  - `get_active()`
  - `get_by_status()`

- **task.py**: `CRUDTask` específico
  - `get_by_agent()`
  - `get_by_status()`
  - `get_by_agent_and_status()`
  - `get_by_priority()`

### 5. **Services (src/services/)**
Lógica de negocio:

- **agent_service.py**: `AgentService`
  - `create_agent()`, `get_agent()`, `list_agents()`
  - `update_agent()`, `delete_agent()`
  - `update_agent_config()`
  - `activate_agent()`, `deactivate_agent()`

- **task_service.py**: `TaskService`
  - `create_task()`, `get_task()`, `list_tasks()`
  - `get_agent_tasks()`, `get_pending_tasks()`, `get_running_tasks()`
  - `mark_as_running()`, `mark_as_completed()`, `mark_as_failed()`
  - `get_high_priority_tasks()`

### 6. **API/Endpoints (src/api/v1/endpoints/)**
HTTP endpoints versionados:

- **agents.py**: Rutas CRUD para agentes
  - `POST /agents` - Crear
  - `GET /agents/{id}` - Obtener por ID
  - `GET /agents` - Listar con paginación
  - `GET /agents/by-name/{name}` - Obtener por nombre
  - `GET /agents/status/{status}` - Filtrar por estado
  - `GET /agents/active` - Solo agentes activos
  - `PUT /agents/{id}` - Actualizar
  - `DELETE /agents/{id}` - Eliminar

- **tasks.py**: Rutas CRUD para tareas
  - `POST /tasks` - Crear
  - `GET /tasks/{id}` - Obtener
  - `GET /tasks` - Listar
  - `GET /tasks/agent/{agent_id}` - Tareas de un agente
  - `GET /tasks/status/{status}` - Filtrar por estado
  - `GET /tasks/priority/{priority}` - Filtrar por prioridad
  - `PUT /tasks/{id}` - Actualizar
  - `DELETE /tasks/{id}` - Eliminar

- **health.py**: Health checks y readiness probes
  - `GET /health/status` - Estado básico
  - `GET /health/ready` - Readiness (verifica DB)
  - `GET /health/live` - Liveness
  - `GET /health/info` - Información de la app

## Flujo de Datos

```
HTTP Request
    ↓
API Endpoint (src/api/v1/endpoints/*.py)
    ↓
Services (src/services/*.py)  [Lógica de negocio]
    ↓
CRUD (src/crud/*.py)  [Acceso a datos]
    ↓
Models (src/models.py)  [ORM SQLAlchemy]
    ↓
Database (src/core/database.py)
    ↓
MySQL/PostgreSQL/SQLite
```

## Inyección de Dependencias

FastAPI utiliza inyección de dependencias:

```python
@router.get("/agents/{agent_id}")
async def get_agent(
    agent_id: int,
    db: Session = Depends(get_db),  # Inyecta sesión de DB
):
    # get_db() es un generator que maneja transacciones
    pass
```

## Configuración

Jerarquía de configuración (último gana):
1. Valores por defecto en `src/core/config.py`
2. Variables de entorno en `.env`
3. Variables de entorno del sistema

```python
from src.core.config import get_settings
settings = get_settings()  # Singleton con @lru_cache
```

## Base de Datos

### Inicialización
```python
# En main.py lifespan startup
from src.core.database import init_db
init_db()  # Crea tablas si no existen
```

### Migraciones con Alembic
```bash
# Crear migración
alembic revision --autogenerate -m "Descripción"

# Aplicar migraciones
alembic upgrade head
```

## Logging

Logging estructurado con contexto:

```python
from src.core.logging import get_logger
logger = get_logger(__name__)

logger.info("Agente creado", extra={"agent_id": 123})
# Salida JSON: {"timestamp": "...", "level": "INFO", "agent_id": 123, ...}
```

## Observabilidad

OpenTelemetry + Jaeger:

```python
from src.core.monitoring import get_tracer

tracer = get_tracer(__name__)
with tracer.start_as_current_span("operation_name"):
    # Código a trazar
    pass
```

Accede a Jaeger UI en `http://localhost:16686`

## Testing

Estructura básica en `tests/`:
- `conftest.py` - Fixtures y configuración
- `test_api.py` - Pruebas de endpoints

```bash
pytest tests/ -v
```

## Deployment

### Docker
```bash
docker build -t py-agent-scaffold .
docker run -p 8000:8000 py-agent-scaffold
```

### Docker Compose
```bash
docker-compose up -d
```

Accede a:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Jaeger UI: http://localhost:16686

## Checklist de Desarrollo

- [ ] Implementar modelos SQLAlchemy en `src/models.py`
- [ ] Crear Pydantic schemas en `src/schemas/`
- [ ] Crear CRUD operations en `src/crud/`
- [ ] Implementar lógica de negocio en `src/services/`
- [ ] Crear endpoints en `src/api/v1/endpoints/`
- [ ] Escribir tests en `tests/`
- [ ] Configurar Alembic migrations
- [ ] Documentar endpoints con OpenAPI

## Standards y Convenciones

### Naming
- Archivos y directorios: `snake_case`
- Clases: `PascalCase`
- Funciones y variables: `snake_case`
- Constantes: `UPPER_SNAKE_CASE`

### Docstrings
- Módulos: Descripción + Ejemplos
- Funciones: Google-style con Args, Returns, Raises
- Clases: Google-style con atributos y métodos

### Type Hints
- Usar type hints en todas las funciones
- Importar tipos de `typing` o `typing_extensions`
- Compatible con Python 3.12+

### Imports
- Agrupar: stdlib, third-party, local
- Usar `from X import Y` (no star imports)
- Mantener orden alfabético dentro de grupos

## Próximos Pasos

1. Configurar Alembic completamente
2. Crear migraciones iniciales desde modelos existentes
3. Implementar más operaciones específicas en CRUD
4. Añadir validaciones más complejas en schemas
5. Implementar autenticación (JWT)
6. Añadir rate limiting y caché
7. Escribir test suite completo
8. Documentación de API mejorada
