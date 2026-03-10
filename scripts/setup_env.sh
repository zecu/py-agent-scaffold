#!/usr/bin/env bash
# scripts/setup_env.sh
# Script para setup del entorno local

set -e

echo "🔧 Setup del Entorno Local"
echo "============================"
echo ""

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$PROJECT_DIR/.env"
ENV_EXAMPLE="$PROJECT_DIR/.env.example"

# Verificar si .env existe
if [ -f "$ENV_FILE" ]; then
    echo "✅ .env ya existe"
    echo ""
    echo "Variables configuradas:"
    grep -v "^#" "$ENV_FILE" | grep "=" | head -10
    echo "... (y más)"
    echo ""
    read -p "¿Quieres regenerar .env? (s/N): " regenerate
    if [ "$regenerate" != "s" ] && [ "$regenerate" != "S" ]; then
        echo "✅ Setup completado (usando .env existente)"
        exit 0
    fi
fi

# Copiar template
if [ ! -f "$ENV_EXAMPLE" ]; then
    echo "❌ No se encontró .env.example"
    exit 1
fi

echo "📝 Creando .env desde template..."
cp "$ENV_EXAMPLE" "$ENV_FILE"

# Configurar valores para desarrollo local
echo ""
echo "⚙️  Configurando para desarrollo local..."
echo ""

# Preguntar sobre JWT
read -p "¿Habilitar JWT en desarrollo? (s/N): " enable_jwt
if [ "$enable_jwt" = "s" ] || [ "$enable_jwt" = "S" ]; then
    sed -i.bak 's/JWT_ENABLED=.*/JWT_ENABLED=True/' "$ENV_FILE"
    echo "✅ JWT habilitado"
else
    sed -i.bak 's/JWT_ENABLED=.*/JWT_ENABLED=False/' "$ENV_FILE"
    echo "✅ JWT deshabilitado (acceso libre)"
fi

# Preguntar sobre BD
echo ""
echo "Base de datos:"
echo "  1) SQLite (recomendado para desarrollo)"
echo "  2) MySQL (requiere servidor)"
read -p "Selecciona opción (1/2) [1]: " db_option

if [ "$db_option" = "2" ]; then
    read -p "Ingresa host MySQL [localhost]: " db_host
    db_host=${db_host:-localhost}
    read -p "Ingresa usuario MySQL [root]: " db_user
    db_user=${db_user:-root}
    read -sp "Ingresa contraseña MySQL: " db_pass
    echo ""
    read -p "Ingresa nombre de BD [agent_db]: " db_name
    db_name=${db_name:-agent_db}
    
    db_url="mysql+pymysql://$db_user:$db_pass@$db_host:3306/$db_name"
    sed -i.bak "s|DATABASE_URL=.*|DATABASE_URL=$db_url|" "$ENV_FILE"
    echo "✅ MySQL configurado"
else
    sed -i.bak 's|DATABASE_URL=.*|DATABASE_URL=sqlite:///./agent.db|' "$ENV_FILE"
    echo "✅ SQLite configurado"
fi

# Preguntar sobre LOG_LEVEL
echo ""
read -p "Nivel de logging [INFO] (DEBUG/INFO/WARNING/ERROR): " log_level
log_level=${log_level:-INFO}
sed -i.bak "s/LOG_LEVEL=.*/LOG_LEVEL=$log_level/" "$ENV_FILE"

# Preguntar sobre LOG_FORMAT
echo ""
read -p "Formato de logs [json] (json/text): " log_format
log_format=${log_format:-json}
sed -i.bak "s/LOG_FORMAT=.*/LOG_FORMAT=$log_format/" "$ENV_FILE"

# Limpiar archivos de backup
rm -f "$ENV_FILE.bak"

echo ""
echo "✅ .env creado correctamente!"
echo ""
echo "📋 Resumen de configuración:"
echo "  JWT_ENABLED: $(grep JWT_ENABLED "$ENV_FILE" | cut -d= -f2)"
echo "  DATABASE_URL: $(grep DATABASE_URL "$ENV_FILE" | cut -d= -f2 | cut -c1-50)..."
echo "  LOG_LEVEL: $(grep LOG_LEVEL "$ENV_FILE" | cut -d= -f2 | grep -v JWT)"
echo "  LOG_FORMAT: $(grep 'LOG_FORMAT=' "$ENV_FILE" | cut -d= -f2)"
echo ""
echo "🎉 Próximos pasos:"
echo "  1. uv sync          (instalar dependencias)"
echo "  2. chmod +x scripts/alembic_helper.sh"
echo "  3. ./scripts/alembic_helper.sh upgrade"
echo "  4. uvicorn main:app --reload"
echo ""
echo "✅ Setup completado!"
