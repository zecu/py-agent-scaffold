#!/bin/bash

# SETUP.sh - Script de configuración automática
# Ejecutar: bash scripts/setup.sh

set -e

echo "================================================"
echo "🚀 Python Agent Scaffold - Setup Automático"
echo "================================================"
echo ""

# Detectar SO
if [[ "$OSTYPE" == "darwin"* ]]; then
    SHELL_RC="$HOME/.zprofile"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    SHELL_RC="$HOME/.bashrc"
else
    SHELL_RC="$HOME/.bashrc"
fi

# 1. Verificar uv
echo "1️⃣  Verificando requisitos..."
if ! command -v uv &> /dev/null; then
    echo "❌ uv no está instalado"
    echo "   Instala desde: https://docs.astral.sh/uv/getting-started/installation/"
    exit 1
fi
echo "   ✅ uv encontrado: $(uv --version)"

# 2. Crear .env
echo ""
echo "2️⃣  Configurando variables de entorno..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "   ✅ .env creado desde .env.example"
else
    echo "   ℹ️  .env ya existe"
fi

# 3. Crear entorno virtual
echo ""
echo "3️⃣  Creando entorno virtual..."
if [ ! -d .venv ]; then
    uv venv
    echo "   ✅ Entorno virtual creado"
else
    echo "   ℹ️  Entorno virtual ya existe"
fi

# 4. Activar entorno
echo ""
echo "4️⃣  Instalando dependencias..."
source .venv/bin/activate
uv sync
echo "   ✅ Dependencias instaladas"

# 5. Información final
echo ""
echo "================================================"
echo "✅ Setup completado exitosamente!"
echo "================================================"
echo ""
echo "Próximos pasos:"
echo ""
echo "📍 OPCIÓN A - Con Docker (Recomendado):"
echo "   docker-compose up -d"
echo "   docker-compose logs -f app"
echo ""
echo "📍 OPCIÓN B - En local (sin Docker):"
echo "   1. Asegúrate de tener MySQL en port 3306"
echo "      docker run -d -p 3306:3306 -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=agent_db mysql:8.4"
echo ""
echo "   2. Modifica .env:"
echo "      DATABASE_URL=mysql://root:root@localhost:3306/agent_db"
echo "      JAEGER_HOST=localhost"
echo ""
echo "   3. Ejecuta la app:"
echo "      python main.py"
echo ""
echo "4️⃣  Accede a:"
echo "   🌐 API:      http://localhost:8000"
echo "   📚 Docs:     http://localhost:8000/docs"
echo "   🔍 Jaeger:   http://localhost:16686"
echo ""
