#!/usr/bin/env bash

# QUICKSTART.sh - Inicio rápido en una línea
# Ejecutar: bash quickstart.sh

set -e

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║   🚀 Python Agent Scaffold - Quick Start                  ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Función para imprimir con color
print_step() {
    echo "📍 $1"
}

print_success() {
    echo "✅ $1"
}

print_info() {
    echo "ℹ️  $1"
}

# Detectar OS
if [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macOS"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="Linux"
else
    OS="Windows"
fi

print_info "Sistema detectado: $OS"
echo ""

# Step 1: Verificar Docker
print_step "Verificando Docker..."
if ! command -v docker &> /dev/null; then
    echo "❌ Docker no está instalado"
    echo "   Descarga desde: https://www.docker.com/products/docker-desktop"
    exit 1
fi
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose no está instalado"
    exit 1
fi
print_success "Docker está instalado"

# Step 2: Crear .env
print_step "Configurando variables de entorno..."
if [ ! -f .env ]; then
    cp .env.example .env
    print_success ".env creado"
else
    print_info ".env ya existe"
fi

# Step 3: Iniciar servicios
print_step "Iniciando servicios con Docker..."
docker-compose down -v 2>/dev/null || true
docker-compose up -d
print_success "Servicios iniciados"

# Step 4: Esperar a que esté listo
print_step "Esperando a que los servicios estén listos (esto puede tomar 10-15 segundos)..."
for i in {1..30}; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        print_success "API está lista! ✅"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "❌ Timeout esperando API"
        docker-compose logs
        exit 1
    fi
    echo -n "."
    sleep 1
done

echo ""
print_success "¡Todo está listo! 🎉"
echo ""

# Mostrar URLs
echo "╔════════════════════════════════════════════════════════════╗"
echo "║             URLs Disponibles                              ║"
echo "╠════════════════════════════════════════════════════════════╣"
echo "║  🌐 API:           http://localhost:8000                  ║"
echo "║  📚 Swagger:       http://localhost:8000/docs             ║"
echo "║  📖 ReDoc:         http://localhost:8000/redoc            ║"
echo "║  🔍 Jaeger:        http://localhost:16686                 ║"
echo "║  🗄️  MySQL:        localhost:3306 (user: root, pass: root)║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Health check
print_step "Verificando servicios..."
echo ""

# Check API
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ API Health Check"
    curl -s http://localhost:8000/health | python -m json.tool | sed 's/^/   /'
else
    echo "❌ API no responde"
fi

echo ""

# Check DB
if curl -s http://localhost:8000/db-check > /dev/null 2>&1; then
    echo "✅ Database Check"
    curl -s http://localhost:8000/db-check | python -m json.tool | sed 's/^/   /'
else
    echo "❌ Database no responde"
fi

echo ""

# Próximos pasos
echo "╔════════════════════════════════════════════════════════════╗"
echo "║             Próximos Pasos                                ║"
echo "╠════════════════════════════════════════════════════════════╣"
echo "║  1. Abre http://localhost:8000/docs en tu navegador       ║"
echo "║  2. Prueba los endpoints                                  ║"
echo "║  3. Ve a http://localhost:16686 para ver los traces       ║"
echo "║  4. Lee GETTING_STARTED.md para más detalles              ║"
echo "║  5. Edita src/models.py para crear tu primer modelo       ║"
echo "║  6. Ejecuta: make test                                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Comandos útiles
echo "Comandos Útiles:"
echo "  docker-compose logs -f app       # Ver logs en vivo"
echo "  docker-compose down              # Detener servicios"
echo "  docker-compose down -v           # Detener y limpiar"
echo "  make help                        # Ver comandos disponibles"
echo ""

print_success "¡Listo! El scaffold está funcionando. 🚀"
