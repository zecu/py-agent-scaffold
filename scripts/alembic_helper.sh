#!/usr/bin/env bash
# scripts/alembic_helper.sh
# Helper script para gestionar migraciones con Alembic

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

echo "🔧 Alembic Migration Helper"
echo "================================"

# Función para mostrar uso
show_usage() {
    echo "Uso: ./scripts/alembic_helper.sh [comando]"
    echo ""
    echo "Comandos disponibles:"
    echo "  init              Inicializar Alembic (ya hecho)"
    echo "  create [msg]      Crear nueva migración autogenerada"
    echo "  upgrade           Aplicar todas las migraciones pendientes"
    echo "  downgrade [rev]   Revertir a una revisión específica"
    echo "  history           Ver historial de migraciones"
    echo "  current           Ver revisión actual de la BD"
    echo "  new [msg]         Crear migración manual (vacía)"
    echo "  status            Ver estado de las migraciones"
    echo ""
    echo "Ejemplos:"
    echo "  ./scripts/alembic_helper.sh create add_user_table"
    echo "  ./scripts/alembic_helper.sh upgrade"
    echo "  ./scripts/alembic_helper.sh downgrade -1"
    echo "  ./scripts/alembic_helper.sh downgrade 001_initial"
}

if [ $# -eq 0 ]; then
    show_usage
    exit 1
fi

COMMAND=$1
shift

cd "$PROJECT_DIR"

case $COMMAND in
    init)
        echo "✅ Alembic ya está inicializado"
        echo "   Directorios creados:"
        echo "   - alembic/"
        echo "   - alembic/versions/"
        echo "   - alembic.ini"
        ;;
    
    create)
        if [ -z "$1" ]; then
            echo "❌ Proporciona un mensaje para la migración"
            echo "   Uso: $0 create 'nombre de la migración'"
            exit 1
        fi
        echo "📝 Creando migración: $1"
        alembic revision --autogenerate -m "$1"
        echo "✅ Migración creada en alembic/versions/"
        ;;
    
    new)
        if [ -z "$1" ]; then
            echo "❌ Proporciona un mensaje para la migración"
            echo "   Uso: $0 new 'nombre de la migración'"
            exit 1
        fi
        echo "📝 Creando migración vacía: $1"
        alembic revision -m "$1"
        echo "✅ Migración vacía creada en alembic/versions/"
        echo "⚠️  Edita el archivo para agregar upgrade() y downgrade()"
        ;;
    
    upgrade)
        echo "🔄 Aplicando migraciones..."
        REVISION=${1:-head}
        alembic upgrade "$REVISION"
        echo "✅ Migraciones aplicadas correctamente"
        ;;
    
    downgrade)
        if [ -z "$1" ]; then
            echo "❌ Especifica la revisión:"
            echo "   Uso: $0 downgrade -1"
            echo "   Uso: $0 downgrade 001_initial"
            exit 1
        fi
        echo "⏮️  Revirtiendo a: $1"
        alembic downgrade "$1"
        echo "✅ Reversión completada"
        ;;
    
    history)
        echo "📜 Historial de migraciones:"
        alembic history --verbose
        ;;
    
    current)
        echo "🎯 Revisión actual de la BD:"
        alembic current
        ;;
    
    status)
        echo "📊 Estado de Alembic:"
        echo ""
        echo "Revisión actual:"
        alembic current || echo "  (No hay migraciones aplicadas)"
        echo ""
        echo "Historial:"
        alembic history --oneline | head -10
        ;;
    
    *)
        echo "❌ Comando desconocido: $COMMAND"
        echo ""
        show_usage
        exit 1
        ;;
esac
