.PHONY: help install dev run docker-up docker-down docker-logs test format lint clean

help:
	@echo "╔════════════════════════════════════════════════════════════╗"
	@echo "║   Python Agent Scaffold - Comandos Disponibles            ║"
	@echo "╚════════════════════════════════════════════════════════════╝"
	@echo ""
	@echo "🚀 DOCKER:"
	@echo "  make docker-up       - Inicia todos los servicios (Docker Compose)"
	@echo "  make docker-down     - Detiene todos los servicios"
	@echo "  make docker-logs     - Ver logs en tiempo real"
	@echo "  make docker-clean    - Detiene y limpia volúmenes"
	@echo "  make docker-build    - Rebuild de la imagen"
	@echo ""
	@echo "💻 DESARROLLO LOCAL:"
	@echo "  make install         - Instala dependencias con uv"
	@echo "  make dev             - Inicia app en modo desarrollo"
	@echo "  make run             - Inicia app en producción"
	@echo ""
	@echo "🧪 TESTING & CALIDAD:"
	@echo "  make test            - Ejecuta tests"
	@echo "  make test-cov        - Tests con coverage"
	@echo "  make format          - Formatea código (black)"
	@echo "  make lint            - Linting (ruff)"
	@echo "  make type-check      - Type checking (mypy)"
	@echo "  make quality         - Corre todo: format + lint + type-check"
	@echo ""
	@echo "🗄️  BASE DE DATOS:"
	@echo "  make db-init         - Inicializa la BD"
	@echo "  make db-migrate      - Ejecuta migraciones (si usas Alembic)"
	@echo "  make db-shell        - Abre shell de MySQL"
	@echo ""
	@echo "🧹 MANTENIMIENTO:"
	@echo "  make clean           - Limpia archivos temporales"
	@echo "  make setup           - Setup automático completo"
	@echo ""

# ===== DOCKER =====
docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f app

docker-clean:
	docker-compose down -v

docker-build:
	docker-compose build --no-cache app

docker-ps:
	docker-compose ps

docker-restart:
	docker-compose restart

# ===== DESARROLLO =====
install:
	uv sync

dev:
	python main.py

run:
	uvicorn main:app --host 0.0.0.0 --port 8000

setup:
	bash scripts/setup.sh

# ===== TESTING =====
test:
	pytest tests/ -v

test-cov:
	pytest tests/ -v --cov=src --cov-report=html

test-watch:
	pytest-watch tests/

# ===== CÓDIGO =====
format:
	black src/ main.py scripts/

lint:
	ruff check src/ main.py scripts/ --fix

type-check:
	mypy src/ main.py

quality: format lint type-check
	@echo "✅ Verificaciones completadas"

# ===== BASE DE DATOS =====
db-init:
	python scripts/init_db.py

db-shell:
	docker-compose exec db mysql -uroot -proot agent_db

db-reset:
	docker-compose exec db mysql -uroot -proot agent_db -e "DROP DATABASE agent_db; CREATE DATABASE agent_db;"

# ===== LIMPIEZA =====
clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	find . -type d -name '.pytest_cache' -delete
	find . -type d -name '.mypy_cache' -delete
	find . -type d -name 'htmlcov' -delete
	rm -f .coverage
	rm -f .ruff_cache

clean-all: clean
	rm -rf .venv
	docker-compose down -v

# ===== INFORMACIÓN =====
info:
	@echo "🔍 Información del Proyecto:"
	@echo ""
	@echo "Python:" 
	@python --version
	@echo "Docker:"
	@docker --version
	@echo "Docker Compose:"
	@docker-compose --version
	@echo ""
	@echo "Servicios:"
	@docker-compose ps
