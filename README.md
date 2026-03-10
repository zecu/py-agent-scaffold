# Python Agent Scaffold

Professional and scalable scaffold for building AI agents with FastAPI, database migrations with Alembic, JWT authentication, and complete observability.

## ✨ Features

- **FastAPI** - Modern async web framework with auto-documentation
- **SQLAlchemy 2.0** - Powerful ORM with type hints
- **Alembic** - Database migrations with auto-generation
- **JWT Authentication** - Configurable token-based auth
- **Pydantic v2** - Data validation with type hints
- **OpenTelemetry + Jaeger** - Distributed tracing and observability
- **Docker & Docker Compose** - Containerized deployment
- **Structured Logging** - JSON and text formats
- **Professional Architecture** - Clean separation of concerns (Core, Schemas, CRUD, Services, API)

## 🚀 Quick Start

### Requirements

- Python 3.12+
- Docker & Docker Compose
- `uv` package manager ([install](https://docs.astral.sh/uv/getting-started/installation/))

### Local Development (5 minutes)

```bash
# Clone repository
git clone <your-repo>
cd py-agent-scaffold

# Setup environment
chmod +x scripts/setup_env.sh
./scripts/setup_env.sh

# Install dependencies
uv sync

# Apply migrations
chmod +x scripts/alembic_helper.sh
./scripts/alembic_helper.sh upgrade

# Start server
uvicorn main:app --reload
```

API available at `http://localhost:8000`

### With Docker

```bash
# Copy environment template
cp .env.example .env

# Start all services
docker-compose up -d

# Check status
docker-compose logs -f app
```

**Available URLs:**
- 🌐 **API**: http://localhost:8000
- 📚 **Swagger UI**: http://localhost:8000/docs
- 🔍 **Jaeger UI**: http://localhost:16686

## 🏗️ Architecture

```
src/
├── core/              # Infrastructure (config, database, logging, security)
├── api/v1/           # HTTP endpoints (versioned)
├── schemas/          # Data validation (Pydantic)
├── crud/             # Data access layer
├── services/         # Business logic
└── models.py         # SQLAlchemy ORM models
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed documentation.

## 🔐 JWT Authentication

### Development (No Authentication)

```env
JWT_ENABLED=False
```

All endpoints accessible without tokens.

### Production (With Authentication)

```env
JWT_ENABLED=True
JWT_SECRET_KEY=your-secret-key
JWT_EXPIRATION_HOURS=24
```

**Login and get token:**

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user","password":"pass"}'
```

**Use token:**

```bash
curl http://localhost:8000/api/v1/agents \
  -H "Authorization: Bearer <token>"
```

## 🗄️ Database Migrations

### Apply migrations

```bash
./scripts/alembic_helper.sh upgrade
```

### Create new migration

```bash
# Auto-generate from model changes
./scripts/alembic_helper.sh create "Add email to agents"

# Edit alembic/versions/XXX.py if needed
# Then apply
./scripts/alembic_helper.sh upgrade
```

### Revert

```bash
./scripts/alembic_helper.sh downgrade -1
```

## 📡 API Endpoints

### Authentication

```
POST   /api/v1/auth/login        - Get access + refresh tokens
POST   /api/v1/auth/refresh      - Refresh access token
GET    /api/v1/auth/verify       - Check JWT status
```

### Agents

```
POST   /api/v1/agents                    - Create agent
GET    /api/v1/agents                    - List all
GET    /api/v1/agents/{id}               - Get by ID
GET    /api/v1/agents/by-name/{name}     - Get by name
GET    /api/v1/agents/status/{status}    - Filter by status
GET    /api/v1/agents/active             - Get active only
PUT    /api/v1/agents/{id}               - Update
DELETE /api/v1/agents/{id}               - Delete
```

### Tasks

```
POST   /api/v1/tasks                         - Create task
GET    /api/v1/tasks                         - List all
GET    /api/v1/tasks/{id}                    - Get by ID
GET    /api/v1/tasks/agent/{agent_id}       - Get by agent
GET    /api/v1/tasks/status/{status}        - Filter by status
GET    /api/v1/tasks/priority/{priority}    - Filter by priority
PUT    /api/v1/tasks/{id}                   - Update
DELETE /api/v1/tasks/{id}                   - Delete
```

### Health

```
GET    /api/v1/health/status     - Server status
GET    /api/v1/health/ready      - Readiness probe
GET    /api/v1/health/live       - Liveness probe
GET    /api/v1/health/info       - Application info
```

## ⚙️ Configuration

All configuration via `.env` file. See `.env.example` for all options.

### Key Variables

```env
# Application
ENVIRONMENT=development
DEBUG=True

# Database
DATABASE_URL=sqlite:///./agent.db              # Development
DATABASE_URL=mysql://user:pass@db/agent_db    # Production

# JWT
JWT_ENABLED=False                              # Development
JWT_ENABLED=True                               # Production
JWT_SECRET_KEY=strong-random-key

# Logging
LOG_LEVEL=DEBUG                                # Development
LOG_LEVEL=INFO                                 # Production
LOG_FORMAT=json
```

## 🧪 Development

### Recommended Tools

- **Visual Studio Code** with Python extension
- **Postman** or **Insomnia** for API testing
- **MySQL Workbench** for database management

### Database

#### SQLite (Recommended for development)
```bash
# No setup needed, file-based
DATABASE_URL=sqlite:///./agent.db
```

#### MySQL

```bash
# Docker
docker run -d \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=agent_db \
  -p 3306:3306 \
  mysql:8.4

# Then
./scripts/alembic_helper.sh upgrade
```

### Adding Features

1. **Define model** in `src/models.py`
2. **Create schema** in `src/schemas/`
3. **Create CRUD** in `src/crud/`
4. **Add service** in `src/services/`
5. **Create endpoint** in `src/api/v1/endpoints/`
6. **Create migration** with `./scripts/alembic_helper.sh create "..."`

## 📚 Documentation

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Detailed architecture and structure
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines

## 🐳 Docker Deployment

### Production

```bash
# Build image
docker build -t agent-scaffold:latest .

# Run with MySQL
docker run -d \
  -p 8000:8000 \
  -e JWT_ENABLED=True \
  -e DATABASE_URL=mysql://user:pass@db:3306/agent_db \
  --name agent-app \
  agent-scaffold:latest
```

### Docker Compose

```bash
# Development
docker-compose -f docker-compose.yml up -d

# Production
docker-compose -f docker-compose.prod.yml up -d
```

## 🔍 Monitoring

### Jaeger Distributed Tracing

Jaeger UI available at http://localhost:16686

All HTTP requests and database queries are automatically traced.

### Logging

- **Development**: Text format to console
- **Production**: JSON format for log aggregation

```python
from src.core.logging import get_logger

logger = get_logger(__name__)
logger.info("Event", extra={"user_id": 123})
```

## 📊 Performance

### Connection Pooling

- Pool size: 10 base + 20 overflow
- Timeout: 30 seconds
- Recycle: 3600 seconds (prevent stale connections)

### Database Indexes

All tables have optimized indexes on frequently queried columns.

## 🛡️ Security

- JWT token-based authentication
- Bcrypt password hashing
- SQL injection prevention (SQLAlchemy parametrized queries)
- CORS configurable
- Pydantic data validation

## 🚀 Deployment Checklist

- [ ] Set `JWT_ENABLED=True` in production
- [ ] Set strong `JWT_SECRET_KEY`
- [ ] Set `DEBUG=False`
- [ ] Configure `DATABASE_URL` for production database
- [ ] Set `ENVIRONMENT=production`
- [ ] Enable HTTPS/TLS
- [ ] Configure backups for database
- [ ] Set up log aggregation
- [ ] Monitor with Jaeger
- [ ] Use strong database password

## 📝 License

MIT

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md)

### Opción 2: En Local (Sin Docker)

```bash
# 1. Crear entorno virtual con uv
uv venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# 2. Instalar dependencias
uv sync

# 3. Crear archivo .env
cp .env.example .env

# IMPORTANTE: Modificar .env para base de datos local
# DATABASE_URL=mysql://root:root@localhost:3306/agent_db
# JAEGER_HOST=localhost

# 4. Inicia MySQL (si lo tienes instalado localmente)
# O usa Docker solo para MySQL:
docker run -d \
  --name mysql \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=agent_db \
  -p 3306:3306 \
  mysql:8.4

# 5. Ejecutar la aplicación
python main.py

# La API estará en http://localhost:8000
```

## 📋 Estructura del Proyecto

```
py-agent-scaffold/
├── main.py                      # Punto de entrada de la aplicación
├── pyproject.toml              # Dependencias del proyecto
├── Dockerfile                  # Imagen Docker multi-stage
├── docker-compose.yml          # Orquestación de servicios
├── .env.example               # Template de variables de entorno
├── README.md                  # Este archivo
├── src/
│   ├── __init__.py
│   ├── config.py             # Configuración centralizada (Pydantic)
│   ├── logger.py             # Logging JSON/texto
│   ├── database.py           # SQLAlchemy setup
│   ├── models.py             # Modelos ORM (Agent, AgentLog)
│   ├── monitoring.py         # OpenTelemetry + Jaeger
│   ├── utils.py              # Utilidades helpers
│   └── hello.py              # Ejemplo de herramienta MCP
└── tests/                     # Tests unitarios
```

## 🔧 Configuración

### Variables de Entorno Principales

```env
# Aplicación
ENVIRONMENT=development        # development, staging, production
DEBUG=False
LOG_LEVEL=INFO                # DEBUG, INFO, WARNING, ERROR

# FastAPI
API_HOST=0.0.0.0
API_PORT=8000

# Base de Datos
DATABASE_URL=mysql://root:root@db:3306/agent_db

# OpenTelemetry
JAEGER_ENABLED=True
JAEGER_HOST=jaeger
JAEGER_PORT=4317

# FastMCP
MCP_ENABLED=True
MCP_SERVER_NAME=Agente-Scaffold
```

Ver `.env.example` para la lista completa.

## 📡 API Endpoints

### Health & Info

```bash
# Health check
curl http://localhost:8000/health

# Info de la API
curl http://localhost:8000/

# Verificar conexión a BD
curl http://localhost:8000/db-check
```

### Documentación Interactiva

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔍 Monitoreo y Observabilidad

### Jaeger Dashboard

Accede a http://localhost:16686 para ver:
- Traces de requests
- Queries de base de datos
- Latencias y errores
- Dependencias entre servicios

### Logs

Los logs se emiten en formato JSON (configurable):

```json
{
  "timestamp": "2026-03-10T15:30:00.000Z",
  "level": "INFO",
  "logger": "py-agent-scaffold",
  "message": "OpenTelemetry conectado a http://jaeger:4317",
  "module": "monitoring"
}
```

Para cambiar a formato texto, edita `.env`:
```env
LOG_FORMAT=text
```

## 🛠️ Desarrollo

### Instalar Dependencias de Desarrollo

```bash
uv sync --all-extras
```

Esto incluye: pytest, black, ruff, mypy, etc.

### Ejecutar Tests

```bash
pytest tests/ -v --cov=src
```

### Formateo y Linting

```bash
# Formatear código
black src/ main.py

# Validar con ruff
ruff check src/ main.py --fix

# Type checking
mypy src/ main.py
```

## 🏗️ Crear tu Primer Agente

### 1. Definir un Modelo

Edita `src/models.py` y agrega tu modelo:

```python
class MyAgent(BaseModel):
    __tablename__ = "my_agents"
    
    name = Column(String(255), unique=True, nullable=False)
    capability = Column(String(255), nullable=False)
```

### 2. Crear Endpoints

Edita `main.py` y agrega tus rutas:

```python
from src.models import MyAgent
from src.database import SessionLocal

@app.post("/agents", tags=["Agents"])
def create_agent(name: str, capability: str):
    """Crea un nuevo agente"""
    db = SessionLocal()
    agent = MyAgent(name=name, capability=capability)
    db.add(agent)
    db.commit()
    return agent
```

### 3. Añadir Herramientas MCP

```python
if mcp:
    @mcp.tool()
    def my_agent_tool(input: str) -> str:
        """Una herramienta que tu LLM puede usar"""
        return f"Procesado: {input}"
```

## 🐳 Comandos Docker Útiles

```bash
# Ver logs en tiempo real
docker-compose logs -f

# Logs de un servicio específico
docker-compose logs -f app
docker-compose logs -f db

# Detener servicios
docker-compose down

# Detener y limpiar volúmenes
docker-compose down -v

# Reconstruir imagen
docker-compose build --no-cache app

# Ejecutar comando en el contenedor
docker-compose exec app bash
docker-compose exec db mysql -uroot -proot agent_db

# Ver estado
docker-compose ps
```

## 📊 Arquitectura

```
┌─────────────┐
│   FastAPI   │
│    App      │
└────────┬────┘
         │
    ┌────┴──────┬──────────┬────────┐
    │            │          │        │
┌───▼────┐  ┌───▼───┐  ┌──▼───┐  ┌─▼────┐
│ MySQL  │  │Jaeger │  │FastMCP│ │ AWS  │
│   DB   │  │Tracing│  │ LLM  │ │Local │
└────────┘  └───────┘  └──────┘  └──────┘
```

## 🔐 Seguridad

- ✅ Usuario no-root en Docker
- ✅ Validación con Pydantic
- ✅ Pool de conexiones SQL
- ✅ Variables de entorno para secretos
- ✅ OTEL span sampling para producción

### Para Producción

```bash
# Cambiar a imagen distroless
# Habilitar HTTPS
# Usar variables secretas (AWS Secrets Manager, Vault)
# Configurar CORS apropiadamente
# Usar base de datos externa (AWS RDS)
# Configurar alertas en Jaeger
```

## 🚀 Deploy

### En AWS ECS

```bash
# 1. Build y push a ECR
docker build -t py-agent-scaffold .
docker tag py-agent-scaffold:latest <account>.dkr.ecr.<region>.amazonaws.com/py-agent-scaffold:latest
docker push <account>.dkr.ecr.<region>.amazonaws.com/py-agent-scaffold:latest

# 2. Crear tarea ECS con las variables de entorno correctas
# 3. Ejecutar como servicio con load balancer
```

### En Kubernetes

```bash
# Usar el Dockerfile como está
# Crear ConfigMap para .env
# Crear Secret para credenciales sensibles
# Deployar con Helm o kubectl
```

## 📚 Recursos Útiles

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [FastMCP](https://github.com/starlite-api/fastmcp)
- [SQLAlchemy](https://docs.sqlalchemy.org/)
- [OpenTelemetry](https://opentelemetry.io/)
- [Jaeger](https://www.jaegertracing.io/)
- [Pydantic Settings](https://docs.pydantic.dev/latest/api/pydantic_settings/)

## 📝 License

MIT

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/amazing`)
3. Commit cambios (`git commit -m 'Add amazing feature'`)
4. Push a la rama (`git push origin feature/amazing`)
5. Abre un Pull Request

## 📞 Soporte

Si encuentras problemas:

1. Revisa los logs: `docker-compose logs`
2. Verifica `.env`: compara con `.env.example`
3. Jaeger dashboard: http://localhost:16686
4. MySQL: `docker-compose exec db mysql -uroot -proot agent_db`

---

**Hecho con ❤️ para agentes IA inteligentes**
# Rebuild Contributors
