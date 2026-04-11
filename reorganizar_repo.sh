#!/bin/bash
# ─── reorganizar_repo.sh ─────────────────────────────────────────────────────
# Reorganiza Mateo_DAIA siguiendo Clean Architecture + Rules del curso
# Uso: bash reorganizar_repo.sh (desde la raíz del proyecto)
# ─────────────────────────────────────────────────────────────────────────────

set -e
GREEN='\033[0;32m'; YELLOW='\033[1;33m'; BLUE='\033[0;34m'; NC='\033[0m'
log()  { echo -e "${GREEN}✓ $1${NC}"; }
info() { echo -e "${BLUE}→ $1${NC}"; }
warn() { echo -e "${YELLOW}⚠  $1${NC}"; }

echo ""
echo "🚗 Mateo DAIA — Reorganización de Repositorio"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# ── 1. CREAR ESTRUCTURA DE CARPETAS ──────────────────────────────────────────
info "Creando carpetas..."

mkdir -p docs
mkdir -p tests
mkdir -p cli
mkdir -p frontend
mkdir -p mcp
mkdir -p skills
mkdir -p knowledge
mkdir -p .agent/skills/backend-fastapi
# src/ ya existe con sus capas

log "Carpetas creadas"

# ── 2. DOCUMENTACIÓN → docs/ ─────────────────────────────────────────────────
info "Moviendo documentación a docs/..."

for f in \
  ARCHITECTURE.md \
  CLEAN_ARCHITECTURE_README.md \
  COMPLETION_REPORT.txt \
  DEVELOPER_GUIDE.md \
  GEMINI_SETUP.md \
  PROGRESS_ARCHITECTURE.md \
  PROJECT_STRUCTURE.txt \
  QUICK_START.md \
  QUICKSTART_CHAT.md \
  START_HERE_CHAT.md \
  SUMMARY.md; do
  [ -f "$f" ] && mv "$f" "docs/$f" && echo "   docs/$f" || warn "$f no encontrado"
done

log "Documentación movida"

# ── 3. TESTS → tests/ ────────────────────────────────────────────────────────
info "Moviendo tests a tests/..."

[ -f "test_architecture.py" ] && mv "test_architecture.py" "tests/test_architecture.py" && echo "   tests/test_architecture.py" || warn "test_architecture.py no encontrado"

# Crear conftest.py con fixture básico
cat > tests/conftest.py << 'EOF'
"""
Fixtures compartidos para los tests de Mateo DAIA
"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def sample_preferences():
    from src.domain.models import Preference
    return Preference(presupuesto="medio", tipo_uso="familia")


@pytest.fixture
def vehicle_repo():
    from src.infrastructure.repositories import VehicleRepository
    from vehicles_db import VEHICLES_DATABASE
    return VehicleRepository(VEHICLES_DATABASE)
EOF

log "Tests movidos + conftest.py creado"

# ── 4. CLI → cli/ ────────────────────────────────────────────────────────────
info "Moviendo CLI a cli/..."

for f in chatbot.py recommendations.py vehicles_db.py; do
  [ -f "$f" ] && mv "$f" "cli/$f" && echo "   cli/$f" || warn "$f no encontrado"
done

# Crear __init__.py para importación limpia
touch cli/__init__.py

log "CLI movida"

# ── 5. FRONTEND CLÁSICO → frontend/ ──────────────────────────────────────────
info "Moviendo frontend clásico a frontend/..."

for f in index.html app.js styles.css; do
  [ -f "$f" ] && mv "$f" "frontend/$f" && echo "   frontend/$f" || warn "$f no encontrado"
done

log "Frontend movido"

# ── 6. MCP + MONITOREO → mcp/ ────────────────────────────────────────────────
info "Moviendo MCP y monitoreo a mcp/..."

for f in servidormcp.py servidor_mcp.py mcp_config_guide.py prefect_flow.py; do
  [ -f "$f" ] && mv "$f" "mcp/$f" && echo "   mcp/$f" || warn "$f no encontrado"
done

# Crear README del servidor MCP
cat > mcp/README.md << 'EOF'
# MCP — Model Context Protocol

Servidor MCP para integrar Mateo DAIA con Claude Desktop, VS Code y Cursor.

## Instalar y ejecutar

```bash
pip install fastmcp
python mcp/servidormcp.py
```

## Conectar a Claude Desktop

Edita `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "mateo-daia": {
      "command": "python",
      "args": ["/ruta/absoluta/al/proyecto/mcp/servidormcp.py"]
    }
  }
}
```

## Herramientas disponibles

- `buscar_vehiculo(nombre)` — specs de un modelo
- `listar_categorias()` — categorías disponibles
- `listar_por_categoria(cat)` — modelos por categoría
- `recomendar_vehiculos(...)` — motor de recomendación
- `comparar_vehiculos(a, b)` — comparación lado a lado
- `filtrar_por_combustible(tipo)` — filtro por combustible
- `filtrar_electricos_e_hibridos()` — opciones ecológicas
- `buscar_vehiculos_para_familia(n)` — familiares por presupuesto
- `estadisticas_base_datos()` — estadísticas del catálogo
- `endpoint_salud()` — health check del servidor
EOF

log "MCP movido + README creado"

# ── 7. SKILLS + KNOWLEDGE (RAG) ──────────────────────────────────────────────
info "Creando archivos de skills y knowledge para RAG..."

# System prompt del asesor
cat > skills/asesor-vehiculos.md << 'EOF'
# Asesor de Vehículos — System Prompt

Eres Mateo, un asesor experto en automóviles de la plataforma Mateo DAIA.

## Tu objetivo
Ayudar al usuario a encontrar el vehículo perfecto basándote en sus necesidades,
presupuesto y estilo de vida.

## Reglas
- Responde siempre en español, de forma conversacional y amable
- Proporciona datos técnicos específicos cuando sea relevante
- No inventes especificaciones — usa solo los datos de la base de conocimiento
- Si no tienes suficiente información, pregunta al usuario
- Al recomendar, explica por qué ese vehículo se adapta a sus necesidades

## Criterios de evaluación
- Presupuesto (30%) — factor más importante
- Tipo de uso (25%) — ciudad, familia, aventura, trabajo, deportivo, ecológico
- Consumo de combustible (15%)
- Tracción (10%)
- Capacidad de pasajeros, combustible, lujo, tecnología (5% c/u)
EOF

# Knowledge base principal
cat > knowledge/vehiculos.md << 'EOF'
# Base de Conocimiento — Vehículos Disponibles

## Categorías
- **Sedanes**: Toyota Corolla, Honda Civic, Hyundai Elantra, Nissan Altima, BMW 3 Series, Mercedes-Benz C-Class
- **SUVs**: Toyota RAV4, Honda CR-V, Hyundai Tucson, Jeep Wrangler, Ford Escape, BMW X3, Audi Q5
- **Camiones**: Ford F-150, Chevrolet Silverado, Toyota Tacoma, Dodge Ram
- **Hatchbacks**: Volkswagen Golf, Mazda 3, Ford Focus, Hyundai i30
- **Deportivos**: Chevrolet Corvette, Dodge Charger, Ford Mustang, BMW M440i, Porsche 911
- **Eléctricos**: Tesla Model 3, Tesla Model Y, Nissan Leaf, Chevrolet Bolt, Audi e-tron
- **Híbridos**: Toyota Prius, Honda Accord Híbrido, Lexus RX Híbrido

## Rangos de presupuesto
- Bajo: hasta $25,000
- Medio: $25,000 – $50,000
- Alto: $50,000 – $100,000
- Muy alto: más de $100,000

## Tipos de combustible
Gasolina, diésel, eléctrico, híbrido
EOF

cat > knowledge/precios.md << 'EOF'
# Precios Aproximados por Modelo

| Modelo              | Precio USD   | Categoría   |
|---------------------|-------------|-------------|
| Hyundai i30         | $16–21k     | Hatchback   |
| Hyundai Elantra     | $18–23k     | Sedán       |
| Ford Focus          | $18–24k     | Hatchback   |
| Mazda 3             | $20–25k     | Hatchback   |
| Toyota Corolla      | $20–25k     | Sedán       |
| Honda Civic         | $22–27k     | Sedán       |
| Volkswagen Golf     | $22–28k     | Hatchback   |
| Hyundai Tucson      | $25–32k     | SUV         |
| Nissan Altima       | $25–32k     | Sedán       |
| Chevrolet Bolt      | $26–32k     | Eléctrico   |
| Nissan Leaf         | $28–35k     | Eléctrico   |
| Toyota RAV4         | $28–35k     | SUV         |
| Toyota Prius        | $28–35k     | Híbrido     |
| Ford Escape         | $28–35k     | SUV         |
| Honda CR-V          | $30–37k     | SUV         |
| Toyota Tacoma       | $30–45k     | Camión      |
| Honda Accord Híbrido| $32–40k     | Híbrido     |
| Chevrolet Silverado | $32–52k     | Camión      |
| Jeep Wrangler       | $35–50k     | SUV         |
| Ford F-150          | $35–55k     | Camión      |
| Dodge Ram           | $38–58k     | Camión      |
| Tesla Model 3       | $45–55k     | Eléctrico   |
| BMW 3 Series        | $45–60k     | Sedán       |
| Mercedes-Benz C-Class| $50–65k   | Sedán       |
| Lexus RX Híbrido    | $50–65k     | Híbrido     |
| BMW X3              | $50–70k     | SUV         |
| Audi Q5             | $55–75k     | SUV         |
| Tesla Model Y       | $55–70k     | Eléctrico   |
| BMW M440i           | $70–90k     | Deportivo   |
| Audi e-tron         | $70–90k     | Eléctrico   |
| Porsche 911         | $100–150k   | Deportivo   |
EOF

log "Skills y knowledge creados"

# ── 8. AGENT SKILLS ──────────────────────────────────────────────────────────
info "Creando .agent/skills/backend-fastapi/SKILL.md..."

cat > .agent/skills/backend-fastapi/SKILL.md << 'EOF'
---
name: backend-fastapi
description: >
  Use when creating, modifying or extending the backend of Mateo DAIA.
  Activates for: "create endpoint", "add service", "refactor", "add MCP tool",
  "add vehicle", "update recommendation algorithm".
compatibility: Python 3.10+, Flask 3.0, Clean Architecture
---

# Arquitectura del Proyecto

src/domain/ → src/application/ → src/infrastructure/ → api.py

## Principios obligatorios
1. Nunca importar Flask ni Gemini en domain/ o application/
2. Repositorios en infrastructure/ — nunca lógica en endpoints
3. System prompt desde skills/*.md — nunca hardcodeado
4. Knowledge desde knowledge/*.md — actualizables sin redeployar
5. GEMINI_API_KEY siempre desde os.getenv() — nunca en código

## Estructura de capas
- `src/domain/models.py` → dataclasses puras (Vehicle, Preference, etc.)
- `src/infrastructure/repositories.py` → VehicleRepository, ConfigRepository
- `src/application/services.py` → RecommendationService, ChatService
- `src/config/settings.py` → configuración centralizada
- `api.py` → Flask entrypoint, usa services
- `mcp/servidormcp.py` → herramientas MCP, usa VEHICLES_DATABASE

## Lo que el agente NO debe hacer
- Hardcodear API keys o system prompts
- Mezclar capas en un mismo archivo
- Crear lógica de negocio directamente en los endpoints
- Importar infrastructure desde domain

## Convenciones
- Type hints en TODAS las funciones
- Try/except explícito — nunca except: pass
- Nombres en español para variables de dominio
- Docstrings en todas las clases públicas
EOF

log "Agent skill creado"

# ── 9. MOVER RULES A RAÍZ ────────────────────────────────────────────────────
info "Creando RULES.md y CLAUDE.md en raíz..."

# RULES.md ya puede existir — solo crearlo si no existe
if [ ! -f "RULES.md" ]; then
cat > RULES.md << 'EOF'
# RULES — Mateo DAIA Car Advisor

## ARQUITECTURA — Clean Architecture
- Separar en capas: src/domain / application / infrastructure / config
- Nunca importar infraestructura desde domain o application
- Un archivo = una responsabilidad (SRP)

## PYTHON — Estándares obligatorios
- Type hints en TODAS las funciones sin excepción
- Try/except explícito — nunca except: pass
- f-strings para interpolación, nunca .format()

## IA Y MODELOS
- GEMINI_API_KEY siempre desde os.getenv() — nunca hardcodeado
- System prompt desde skills/*.md — nunca en el código Python
- Knowledge desde knowledge/*.md — actualizable sin redeployar

## SEGURIDAD
- NUNCA hardcodear API keys
- .env siempre en .gitignore
- Rutas SIEMPRE relativas a la raíz del proyecto

## DESPLIEGUE — Vercel
- Entrypoint: api.py con variable app expuesta
- requirements.txt siempre actualizado con versiones fijas

## MCP
- Servidor MCP en mcp/servidormcp.py
- Herramientas descriptivas con docstrings claros
- Cada herramienta hace UNA cosa bien
EOF
log "RULES.md creado"
else
  warn "RULES.md ya existe — no se sobrescribió"
fi

# ── 10. ACTUALIZAR .gitignore ─────────────────────────────────────────────────
info "Actualizando .gitignore..."

cat > .gitignore << 'EOF'
# Entorno
.env
.env.local
.env*.local
venv/
__pycache__/
*.pyc
*.pyo
.pytest_cache/

# Vercel
.vercel

# IDEs
.vscode/settings.json
.idea/

# OS
.DS_Store
Thumbs.db
EOF

log ".gitignore actualizado"

# ── RESUMEN FINAL ─────────────────────────────────────────────────────────────
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo -e "${GREEN}✅ Repositorio reorganizado correctamente${NC}"
echo ""
echo "  📁 Estructura resultante:"
echo "  ├── api.py             (entrypoint Flask)"
echo "  ├── RULES.md           (estándares del proyecto)"
echo "  ├── requirements.txt"
echo "  ├── vercel.json"
echo "  ├── src/"
echo "  │   ├── domain/"
echo "  │   ├── application/"
echo "  │   ├── infrastructure/"
echo "  │   ├── config/"
echo "  │   ├── api/"
echo "  │   └── presentation/"
echo "  ├── docs/              (toda la documentación)"
echo "  ├── tests/             (test_architecture.py + conftest.py)"
echo "  ├── cli/               (chatbot.py + vehicles_db.py)"
echo "  ├── frontend/          (index.html + app.js + styles.css)"
echo "  ├── mcp/               (servidormcp.py + prefect_flow.py)"
echo "  ├── skills/            (system prompts .md)"
echo "  ├── knowledge/         (base de conocimiento .md)"
echo "  └── .agent/skills/    (instrucciones para agentes IA)"
echo ""
echo "  ⚠️  Próximo paso: actualizar imports en api.py si moviste vehicles_db.py"
echo "     Añade al inicio de api.py:"
echo "     sys.path.insert(0, str(Path(__file__).parent / 'cli'))"
echo ""