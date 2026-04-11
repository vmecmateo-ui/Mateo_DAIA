# Clean Architecture - Mateo DAIA

## 📋 Descripción General

El proyecto implementa **Clean Architecture** (Arquitectura Limpia) de Robert C. Martin, separando el código en capas independientes con responsabilidades bien definidas.

## 🏗️ Estructura de Capas

```
src/
├── domain/              # Entidades de negocio (núcleo)
│   ├── __init__.py
│   └── models.py        # Vehicle, Preference, Recommendation, ChatMessage, ChatSession
│
├── infrastructure/      # Acceso a datos y configuración
│   ├── __init__.py
│   └── repositories.py  # VehicleRepository, ConfigRepository
│
├── application/         # Lógica de negocio y casos de uso
│   ├── __init__.py
│   └── services.py      # RecommendationService, ChatService, PreferenceExtractionService
│
├── api/                 # Controladores REST
│   ├── __init__.py
│   └── routes.py        # Endpoints (Blueprint en futuro)
│
├── presentation/        # UI (Frontend assets)
│   ├── __init__.py
│   └── static/
│       ├── css/
│       └── js/
│
└── config/             # Configuración centralizada
    ├── __init__.py
    └── settings.py     # Variables de entorno y constantes
```

## 🔄 Dependencias y Flujo

```
Usuarios → API (api.py) → Services (application/)
                          ↓
                      Repositories (infrastructure/)
                          ↓
                      Modelos (domain/)
```

**Regla de Flujo:** 
- Las capas externas dependen de las internas
- Las capas internas NO dependen de capas externas
- Las dependencias siempre apuntan hacia adentro (hacia el domain)

## 📦 Capas Explicadas

### 1. **Domain** (Núcleo del Negocio)
**Ubicación:** `src/domain/models.py`

Contiene las **entidades puras** del negocio sin conocer frameworks:

```python
@dataclass
class Vehicle:
    nombre: str
    categoria: str
    precio: int
    # ... más atributos

@dataclass
class Preference:
    presupuesto: Optional[int] = None
    tipo_uso: Optional[str] = None
    # ... más preferencias
```

**Características:**
- Solo Python puro (dataclasses, no ORM)
- Sin importaciones de Flask, DB drivers, etc.
- Reusable en cualquier contexto (CLI, API, mobile, etc.)

### 2. **Infrastructure** (Datos y Configuración)
**Ubicación:** `src/infrastructure/repositories.py`

Abstrae acceso a datos usando **Repository Pattern**:

```python
class VehicleRepository:
    def get_all_vehicles(self) -> List[Vehicle]
    def get_vehicle_by_name(name: str) -> Vehicle
    def count(self) -> int
```

**Ventajas:**
- Desacopla la fuente de datos (base de datos, JSON, APIs, etc.)
- Fácil de testear (se puede mockear)
- Futura migración a BD real es transparente

### 3. **Application** (Lógica de Negocio)
**Ubicación:** `src/application/services.py`

Contiene los **casos de uso** orquestando repositorios y modelos:

```python
class RecommendationService:
    def get_recommendations(preference: Preference) -> List[Recommendation]
    # Algoritmo que calcula scores ponderados

class ChatService:
    def add_message(session_id: str, role: str, content: str)
    def get_conversation_history(session_id: str) -> List[ChatMessage]

class PreferenceExtractionService:
    @staticmethod
    def extract_from_message(message: str) -> dict
    # NLP básico para extraer preferencias
```

**Regla Importante:**
- Las services NO conocen de Flask, HTTP, ni BD específica
- Solo orquestan repositorios y modelos
- Altamente testeables

### 4. **API** (REST Endpoints)
**Ubicación:** `api.py` (punto de entrada principal)

**Responsabilidades:**
- Recibir solicitudes HTTP
- Parsear JSON
- Llamar a services aplicables
- Retornar respuestas formateadas

```python
@app.route("/api/recommendations", methods=["POST"])
def recommendations():
    # 1. Parsear entrada
    # 2. Crear modelo de dominio
    # 3. Llamar service
    # 4. Formatear respuesta
```

**Endpoints Implementados:**
- `POST /api/chat` - Chat con Gemini
- `POST /api/recommendations` - Obtener recomendaciones
- `GET /api/vehicles` - Listar vehículos
- `GET /api/vehicle-detail/<name>` - Detalles vehículo
- `POST /api/clear-session/<id>` - Limpiar sesión
- `GET /health` - Health check

### 5. **Config** (Configuración Centralizada)
**Ubicación:** `src/config/settings.py`

**Contiene:**
- Variables de entorno
- Constantes del negocio
- Ponderaciones de algoritmos
- Rangos de presupuesto
- Categorías de vehículos

## 🧪 Testabilidad

Cada capa es fácil de testear en aislamiento:

```python
# Test de Service sin BD real
def test_recommendation_service():
    mock_repo = MagicMock(spec=VehicleRepository)
    mock_repo.get_all_vehicles.return_value = [test_vehicles]
    
    service = RecommendationService(mock_repo)
    result = service.get_recommendations(test_preference)
    assert len(result) > 0
```

## 🔌 Extensibilidad

**Cambiar fuente de datos:**
```python
# Hoy: en memoria
vehicle_repo = VehicleRepository(VEHICLES_DATABASE)

# Mañana: reemplazar con PostgreSQL
vehicle_repo = PostgreSQLVehicleRepository(connection_string)
# Los services siguen igual ✓
```

**Cambiar motor de recomendación:**
```python
# Hoy: algoritmo ponderado
service = RecommendationService(repo)

# Mañana: Machine Learning
service = MLRecommendationService(repo, model)
# Los endpoints siguen igual ✓
```

## 📊 Flujo de una Solicitud

```
Cliente envía:
POST /api/recommendations
{
  "preferences": {
    "presupuesto": 30000,
    "tipo_uso": "ciudad"
  }
}
        ↓
API (api.py) parsea JSON
        ↓
Crea Preference (domain/models.py)
        ↓
Llama RecommendationService.get_recommendations()
        ↓
Service usa VehicleRepository.get_all_vehicles()
        ↓
Repository retorna List[Vehicle]
        ↓
Service calcula scores usando algoritmo ponderado
        ↓
Retorna List[Recommendation]
        ↓
API formatea JSON y retorna al cliente
```

## 🎯 Beneficios Alcanzados

✅ **Mantenibilidad:** Código organizado y fácil de entender
✅ **Testabilidad:** Cada capa se puede testear aislada
✅ **Escalabilidad:** Fácil agregar nuevas características
✅ **Flexibilidad:** Cambiar implementaciones sin afectar lógica
✅ **Preparado para desarrollo:** Base sólida para crecimiento

## 📝 Próximas Mejoras (Roadmap)

- [ ] Crear tests unitarios para cada servicio
- [ ] Implementar logging centralizado
- [ ] Agregar cache en repositories
- [ ] Migrar a base de datos (PostgreSQL)
- [ ] Crear DTOs (Data Transfer Objects) para validación
- [ ] Implementar patrón Factory para servicios
- [ ] Agregar GraphQL como alternativa a REST

## 🚀 Cómo Ejecutar

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar API
python api.py

# El servidor corre en http://localhost:5000
```

## 📚 Referencias

- [Robert C. Martin - Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Arquitectura en Capas](https://en.wikipedia.org/wiki/Layered_architecture)
- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html)
