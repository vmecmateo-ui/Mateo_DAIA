# Clean Architecture Structure - Mateo DAIA

## Estructura de carpetas

```
Mateo_DAIA/
├── src/                          # Código principal de la aplicación
│   ├── domain/                   # Capa de Dominio
│   │   ├── __init__.py
│   │   └── models.py             # Entidades del dominio
│   │
│   ├── application/              # Capa de Aplicación
│   │   ├── __init__.py
│   │   └── services.py           # Casos de uso y servicios
│   │
│   ├── infrastructure/           # Capa de Infraestructura
│   │   ├── __init__.py
│   │   ├── repositories.py       # Repositorios (persistencia)
│   │   ├── vehicles_db.py        # Base de datos de vehículos
│   │   └── servidormcp.py        # Servidor MCP
│   │
│   ├── presentation/             # Capa de Presentación
│   │   ├── __init__.py
│   │   ├── api/                  # APIs REST
│   │   │   ├── __init__.py
│   │   │   └── routes.py         # Rutas de la API
│   │   │
│   │   └── static/               # Archivos estáticos (frontend)
│   │       ├── html/
│   │       │   ├── chat.html      # Chat principal
│   │       │   └── index.html     # Página inicio
│   │       ├── js/
│   │       │   ├── chat-app.js    # Lógica del chat
│   │       │   └── app.js         # JS aplicación
│   │       └── css/
│   │           ├── chat-styles.css
│   │           └── styles.css
│   │
│   ├── workflows/                # Orquestación (Prefect)
│   │   ├── __init__.py
│   │   └── prefect_flow.py        # Flujos de monitoreo
│   │
│   ├── config/                   # Configuración
│   │   ├── __init__.py
│   │   └── settings.py           # Variables de entorno
│   │
│   └── __init__.py
│
├── api.py                        # Punto de entrada principal (desarrollo)
├── api/
│   └── index.py                  # Punto de entrada Vercel
├── vercel.json                   # Configuración Vercel
├── requirements.txt              # Dependencias Python
├── .env.example                  # Variables de ejemplo
└── start-app.sh                  # Script de inicio
```

## Capas de Clean Architecture

### 1. **Domain Layer** (`src/domain/`)
- Define entidades del negocio
- Reglas de negocio puras
- **Sin dependencias externas**

Arhivos:
- `models.py`: Vehicle, Preference, Recommendation, ChatSession

### 2. **Application Layer** (`src/application/`)
- Lógica de casos de uso
- Orquestación entre capas
- **Depende de Domain**

Archivos:
- `services.py`: RecommendationService, ChatService, PreferenceExtractionService

### 3. **Infrastructure Layer** (`src/infrastructure/`)
- Acceso a datos (repositories)
- Conexiones externas
- Base de datos
- **Depende de Domain y Application**

Archivos:
- `repositories.py`: VehicleRepository, ConfigRepository
- `vehicles_db.py`: Base de datos de vehículos
- `servidormcp.py`: Servidor MCP

### 4. **Presentation Layer** (`src/presentation/`)
- Interfaz de usuario (frontend)
- APIs REST (rutas HTTP)
- **Depende de Application**

Carpetas:
- `api/`: Controladores y rutas
- `static/`: Archivos HTML, CSS, JS del frontend

### 5. **Workflows** (`src/workflows/`)
- Orchestración con Prefect Cloud
- Flujos de monitoreo
- **Depende de Application**

Archivos:
- `prefect_flow.py`: Monitoreo de Vercel

## Puntos de Entrada

- **Desarrollo Local**: `python3 api.py`
- **Vercel Production**: `api/index.py`
- **Workflows**: `python3 src/workflows/prefect_flow.py`

## Importaciones

```python
# Correcto
from src.domain.models import Vehicle, Preference
from src.application.services import RecommendationService
from src.infrastructure.repositories import VehicleRepository

# No recomendado (circular dependency)
# De domain importar infrastructure ❌
# De infrastructure importar presentation ❌
```

## Ventajas de esta estructura

✅ **Independencia**: Cada capa es independiente  
✅ **Testeable**: Fácil de testear capas aisladas  
✅ **Mantenible**: Cambios localizados en una capa  
✅ **Escalable**: Fácil agregar nuevas capas  
✅ **Flexible**: Cambiar implementaciones sin afectar lógica de negocio
