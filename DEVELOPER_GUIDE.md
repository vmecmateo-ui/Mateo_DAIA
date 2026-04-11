# 🗺️ Clean Architecture - Guía de Referencia Rápida

## Cheat Sheet para Desarrolladores

### 1️⃣ Agregar un Nuevo Modelo

**Dónde:** `src/domain/models.py`

```python
from dataclasses import dataclass
from typing import Optional, List

@dataclass
class MiNuevaEntidad:
    """Descripción breve"""
    atributo1: str
    atributo2: int
    atributo3: Optional[List[str]] = None
```

**Características:**
- Sin métodos complejos (solo dataclass)
- Usar type hints
- Sin dependencias externas

---

### 2️⃣ Agregar Acceso a Datos (Repository)

**Dónde:** `src/infrastructure/repositories.py`

```python
class MiNuevaRepository:
    """Repository para acceder a MiNuevaEntidad"""
    
    def __init__(self, data_source):
        self.data = data_source
    
    def get_all(self) -> List[MiNuevaEntidad]:
        """Retorna todas las entidades"""
        resultado = []
        for item in self.data:
            resultado.append(MiNuevaEntidad(**item))
        return resultado
    
    def find_by_id(self, id: int) -> Optional[MiNuevaEntidad]:
        """Busca por ID"""
        for item in self.data:
            if item.get('id') == id:
                return MiNuevaEntidad(**item)
        return None
```

**Reglas:**
- UNA responsabilidad: acceso a datos
- Métodos retornan modelos de dominio
- Sin lógica de negocio

---

### 3️⃣ Agregar Servicio (Lógica de Negocio)

**Dónde:** `src/application/services.py`

```python
class MiNuevaService:
    """Servicio con la lógica de uso de MiNuevaEntidad"""
    
    def __init__(self, mi_repo: MiNuevaRepository):
        self.repo = mi_repo
    
    def proceso_complejo(self, param1: str) -> MiNuevaEntidad:
        """Lógica de negocio que orquesta repositorios"""
        
        # 1. Obtener datos via repository
        todas = self.repo.get_all()
        
        # 2. Aplicar reglas de negocio
        resultado = filter(lambda x: x.atributo2 > 100, todas)
        
        # 3. Retornar modelo de dominio
        return list(resultado)[0] if resultado else None
```

**Reglas:**
- Recibe repositories como parámetro
- Retorna modelos de dominio
- NO conoce de Flask, HTTP, o BD específica
- Código reutilizable en CLI, tests, etc.

---

### 4️⃣ Agregar Endpoint API

**Dónde:** `api.py`

```python
from src.application.services import MiNuevaService

# En el main:
mi_service = MiNuevaService(mi_repo)

# Endpoint:
@app.route("/api/mi-nueva-ruta", methods=["POST"])
def mi_nuevo_endpoint():
    """
    Endpoint REST
    
    POST /api/mi-nueva-ruta
    {
        "param1": "valor"
    }
    """
    data = request.json or {}
    param1 = data.get("param1", "")
    
    if not param1:
        return jsonify({"error": "param1 requerido"}), 400
    
    try:
        # Llamar servicio
        resultado = mi_service.proceso_complejo(param1)
        
        return jsonify({
            "status": "success",
            "data": {
                "atributo1": resultado.atributo1,
                "atributo2": resultado.atributo2
            }
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
```

**Patrones:**
- Parsear JSON
- Validar entrada
- Llamar servicio
- Formatar respuesta
- Manejo de errores

---

### 5️⃣ Agregar Test

**Dónde:** `test_architecture.py`

```python
def test_mi_nuevo_feature():
    """Test unitario de mi nueva feature"""
    from src.infrastructure.repositories import MiNuevaRepository
    from src.application.services import MiNuevaService
    
    # 1. Setup (crear fixtures)
    mock_data = [
        {"id": 1, "atributo1": "A", "atributo2": 150},
        {"id": 2, "atributo1": "B", "atributo2": 50}
    ]
    repo = MiNuevaRepository(mock_data)
    service = MiNuevaService(repo)
    
    # 2. Ejecutar
    resultado = service.proceso_complejo("param")
    
    # 3. Validar
    assert resultado is not None
    assert resultado.atributo2 == 150


def test_mi_nuevo_endpoint():
    """Test de API endpoint"""
    from api import app
    
    client = app.test_client()
    response = client.post(
        "/api/mi-nueva-ruta",
        json={"param1": "test"}
    )
    
    assert response.status_code == 200
    assert response.get_json()["status"] == "success"
```

---

## 🔄 Flujo de Datos: Ejemplo Completo

### Solicitud: Obtener recomendaciones personalizadas

```
┌─────────────────────────────────────────────────────┐
│ CLIENTE (Frontend)                                  │
│ POST /api/recommendations                           │
│ {"preferences": {"presupuesto": 30000, ...}}        │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│ API (api.py)                                        │
│ - Recibe JSON                                       │
│ - Valida: presupuesto existe y es número           │
│ - Crea: Preference (modelo de dominio)             │
│ - Llama: recommendation_service.get_recommendations│
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│ SERVICE (src/application/services.py)              │
│ RecommendationService.get_recommendations():       │
│ - Valida preferencia                               │
│ - Llama: vehicle_repo.get_all_vehicles()          │
│ - Aplica algoritmo ponderado                       │
│ - Retorna: List[Recommendation] ordenado           │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│ REPOSITORY (src/infrastructure/repositories.py)    │
│ VehicleRepository.get_all_vehicles():             │
│ - Lee: vehicles_db.py (ahora podría ser BD)       │
│ - Crea: List[Vehicle] con modelos de dominio     │
│ - Retorna: List[Vehicle]                         │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│ DOMAIN (src/domain/models.py)                      │
│ - Vehicle (34 instancias)                          │
│ - Preference (1 instancia con filtros)            │
│ - Recommendation (6 instancias con scores)       │
└──────────────────────────────────────────────────────┘
                     │ (retorna)
┌────────────────────▼────────────────────────────────┐
│ SERVICIO (calcula scores)                          │
│ Aplicar ponderaciones:                            │
│ - Presupuesto: 30% match                          │
│ - Tipo uso: 25% match                             │
│ - Consumo: 15% match                              │
│ - Tracción: 10% match                             │
│ - (5 factores más)                                │
│ Score final para cada auto                        │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│ API (respuesta)                                     │
│ Formatea como JSON:                                │
│ {                                                  │
│   "recommendations": [                            │
│     {"nombre": "Tesla Model 3", "score": 92.5,   │
│      "precio": 45000, ...},                       │
│     {"nombre": "Corolla", "score": 88.0, ...}    │
│   ],                                              │
│   "total": 6                                       │
│ }                                                  │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│ CLIENTE (Frontend)                                  │
│ Recibe JSON → Muestra recomendaciones ordenadas   │
└─────────────────────────────────────────────────────┘
```

---

## 📚 Dónde Buscar Cada Cosa

| Necesito... | Busco en... | Ejemplo |
|------------|-----------|---------|
| Definir modelo | `src/domain/models.py` | `class Vehicle` |
| Acceder datos | `src/infrastructure/repositories.py` | `VehicleRepository` |
| Lógica negocio | `src/application/services.py` | `RecommendationService` |
| Exponible como API | `api.py` | `@app.route("/api/...")` |
| Configuración | `src/config/settings.py` | `RECOMMENDATION_WEIGHTS` |
| Testar código | `test_architecture.py` | `def test_...()` |
| Base datos | `vehicles_db.py` | `VEHICLES_DATABASE` |

---

## 🔌 Inyección de Dependencias

### Patrón Usado

```python
# ❌ MAL - Dependencia fuerte (acoplamiento)
class RecommendationService:
    def __init__(self):
        self.repo = VehicleRepository()  # Hard dependency!

# ✅ BIEN - Inyección de dependencia
class RecommendationService:
    def __init__(self, vehicle_repo: VehicleRepository):
        self.vehicle_repo = vehicle_repo  # Flexible!
```

### Ventajas

1. **Testeable:** Pasar mock en tests
2. **Flexible:** Cambiar implementación fácil
3. **Desacoplado:** Service no crea sus dependencias

### Ejemplo en Tests

```python
from unittest.mock import MagicMock

# 1. Crear mock
mock_repo = MagicMock(spec=VehicleRepository)
mock_repo.get_all_vehicles.return_value = [test_vehicle]

# 2. Inyectar
service = RecommendationService(mock_repo)

# 3. Testear
result = service.get_recommendations(preference)
assert len(result) > 0

# ✅ El service funcionó SIN base de datos real!
```

---

## 🎯 Reglas de Oro

### ✅ Hacer

- ✅ Models en `domain/` (python puro)
- ✅ Repositories en `infrastructure/` (data access)
- ✅ Services en `application/` (lógica)
- ✅ Endpoints en `api.py` (REST)
- ✅ Tests para cada capa
- ✅ Type hints en todo el código
- ✅ Docstrings en clases públicas

### ❌ NO Hacer

- ❌ Importar Flask en servicios
- ❌ Lógica directa en endpoints
- ❌ Base de datos en services
- ❌ Modelos acoplados a ORM
- ❌ Funciones globales sin contexto
- ❌ Cambios sin tests
- ❌ Código muerto sin comentarios

---

## 🚀 Comandos Útiles

```bash
# Ejecutar servidor
python api.py

# Ejecutar tests
pytest test_architecture.py -v

# Tests con cobertura
pytest test_architecture.py --cov=src

# Validar tipos (si tienes mypy)
mypy src/

# Linter
pylint src/

# Safe imports check
python -c "from src.domain import *; from src.application import *"
```

---

## 📞 Debugging

### Problema: "ModuleNotFoundError: No module named 'src'"

**Solución:**
```python
# En el archivo que falla, agregar:
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
```

### Problema: "Circular import"

**Solución:**
1. Revisar imports en `__init__.py`
2. Usar imports locales en funciones (no al top)
3. Reestructurar código para evitar ciclos

### Problema: Test falla aleatoriamente

**Checklist:**
- [ ] Usar mocks para dependencias externas
- [ ] No compartir estado entre tests
- [ ] Limpiar sesiones/cache de tests
- [ ] Usar fixtures independientes

---

## 🔮 Ejemplos Avanzados

### Ejemplo 1: Agregar Logging

```python
# En services.py
import logging

logger = logging.getLogger(__name__)

class RecommendationService:
    def get_recommendations(self, preference):
        logger.info(f"Buscando recomendaciones para {preference}")
        try:
            recs = self._calculate_recommendations(preference)
            logger.info(f"Encontrados {len(recs)} resultados")
            return recs
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            raise
```

### Ejemplo 2: Agregar Caché

```python
from functools import wraps

def cache_vehicles(func):
    """Decorador para cachear vehículos"""
    _cache = {}
    
    @wraps(func)
    def wrapper(self):
        if 'all_vehicles' not in _cache:
            _cache['all_vehicles'] = func(self)
        return _cache['all_vehicles']
    
    return wrapper

class VehicleRepository:
    @cache_vehicles
    def get_all_vehicles(self):
        # Esto solo se ejecuta una vez
        return [Vehicle(**v) for v in self.data]
```

### Ejemplo 3: DTOs para Validación

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class PreferenceDTO:
    """DTO con validación para la API"""
    presupuesto: Optional[int] = None
    tipo_uso: Optional[str] = None
    
    def validate(self):
        if self.presupuesto and self.presupuesto < 0:
            raise ValueError("Presupuesto debe ser positivo")
        if self.tipo_uso and self.tipo_uso not in ["ciudad", "ruta", ...]:
            raise ValueError("Tipo de uso inválido")
        return True
```

---

**Última actualización:** 2024  
**Versión:** 2.0  
**Mantenida por:** Clean Architecture Team
