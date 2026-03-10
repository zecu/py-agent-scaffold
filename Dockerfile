# Etapa 1: Constructor (usamos la imagen oficial de uv)
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder

# Evitar que uv escriba archivos bytecode (.pyc)
ENV UV_COMPILE_BYTECODE=1
# Usar el modo de enlace por copia (más seguro en Docker)
ENV UV_LINK_MODE=copy

WORKDIR /app

# Instalamos las dependencias primero (para aprovechar la caché de Docker)
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project

# Etapa 2: Imagen Final (Runtime)
FROM python:3.12-slim-bookworm

WORKDIR /app

# Instalar dependencias del sistema necesarias
RUN apt-get update && apt-get install -y --no-install-recommends \
    default-mysql-client \
    && rm -rf /var/lib/apt/lists/*

# Copiamos el entorno virtual que creó uv en la etapa anterior
COPY --from=builder /app/.venv /app/.venv

# Copiamos tu código fuente
COPY . /app/

# Aseguramos que usamos el Python del entorno virtual
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Creamos usuario no-root por seguridad
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Exponemos el puerto de FastAPI
EXPOSE 8000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health', timeout=5)" || exit 1

# Comando para arrancar la aplicación
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
