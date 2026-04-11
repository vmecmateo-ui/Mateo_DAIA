#!/bin/bash

# Script para iniciar la aplicación completa
# Uso: ./start-app.sh

echo "🚗 Asesor de Automóviles - Startup Script"
echo "========================================"

# Colores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Detectar entorno
PORT=${PORT:-5000}
FRONTEND_PORT=${FRONTEND_PORT:-8001}

echo -e "${YELLOW}Verificando dependencias...${NC}"
pip install -q flask flask-cors python-dotenv google-generativeai 2>/dev/null

echo -e "${GREEN}✓ Dependencias instaladas${NC}"

# Verificar si .env existe
if [ ! -f .env ]; then
    echo -e "${YELLOW}ℹ️  .env no encontrado. Copiando desde .env.example${NC}"
    if [ -f .env.example ]; then
        cp .env.example .env
        echo -e "${YELLOW}⚠️  Editá .env y agregá tu GEMINI_API_KEY${NC}"
    fi
fi

# Iniciar backend en background
echo -e "${YELLOW}Iniciando servidor Flask en puerto $PORT...${NC}"
python3 api.py &
BACKEND_PID=$!

# Dar tiempo para que el servidor arranque
sleep 2

# Verificar si el servidor está corriendo
if curl -s http://localhost:$PORT/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Backend corriendo en http://localhost:$PORT${NC}"
else
    echo -e "${RED}✗ Error al iniciar backend${NC}"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

# Iniciar servidor estático para el frontend
echo -e "${YELLOW}Iniciando servidor frontend en puerto $FRONTEND_PORT...${NC}"
cd src/presentation/static && python3 -m http.server $FRONTEND_PORT > /dev/null 2>&1 &
FRONTEND_PID=$!
cd - > /dev/null

sleep 1

if curl -s http://localhost:$FRONTEND_PORT > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Frontend disponible en http://localhost:$FRONTEND_PORT/html/chat.html${NC}"
else
    echo -e "${RED}✗ Error al iniciar frontend${NC}"
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 1
fi

echo ""
echo -e "${GREEN}========================================"
echo "✓ Aplicación iniciada correctamente"
echo "========================================"
echo ""
echo -e "📱 Frontend (Chat):    ${YELLOW}http://localhost:$FRONTEND_PORT/html/chat.html${NC}"
echo -e "📱 Frontend (Inicio):  ${YELLOW}http://localhost:$FRONTEND_PORT/html/index.html${NC}"
echo -e "⚙️  Backend API:        ${YELLOW}http://localhost:$PORT${NC}"
echo ""
echo "Abre tu navegador en la URL del chat para comenzar!"
echo ""
echo "Para detener la aplicación, presiona Ctrl+C"
echo ""

# Función para limpiar procesos al salir
cleanup() {
    echo ""
    echo -e "${YELLOW}Deteniendo aplicación...${NC}"
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo -e "${GREEN}✓ Aplicación detenida${NC}"
    exit 0
}

trap cleanup SIGINT SIGTERM

# Mantener los procesos corriendo
wait
