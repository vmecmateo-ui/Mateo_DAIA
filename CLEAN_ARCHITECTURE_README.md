# 🚗 Mateo DAIA - Car Advisor (Clean Architecture v2.0)

> Sistema inteligente de recomendación de automóviles con IA generativa (Gemini) implementado con Clean Architecture

## 🎯 Características

✅ **Chat en Tiempo Real** - Conversación natural con Gemini AI  
✅ **Recomendaciones Inteligentes** - Algoritmo ponderado de compatibilidad  
✅ **45+ Vehículos** - Base de datos amplia (Sedanes, SUVs, Deportivos, etc.)  
✅ **Clean Architecture** - Capas independientes y testables  
✅ **API REST** - 6 endpoints optimizados  
✅ **Interfaz Didáctica** - UI moderna con dark mode  
✅ **Deployment Ready** - Compatible con Vercel  

## 🏗️ Arquitectura

```
┌─────────────────────────────────────────────┐
│ PRESENTATION (Frontend)                     │
│ chat.html + chat-styles.css + chat-app.js   │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│ API (REST Endpoints) - api.py               │
│ /api/chat, /api/recommendations, etc.       │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│ APPLICATION (Services)                      │
│ RecommendationService, ChatService, etc.    │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│ INFRASTRUCTURE (Data Access)                │
│ VehicleRepository, ConfigRepository         │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│ DOMAIN (Pure Business Logic)                │
│ Vehicle, Preference, Recommendation, etc.   │
└─────────────────────────────────────────────┘
```

## 📁 Estructura de Carpetas

```
Mateo_DAIA/
├── api.py                          # Punto de entrada principal (Flask)
├── chat.html                       # Frontend (será movido a src/presentation)
├── chat-styles.css                 # Estilos
├── chat-app.js                     # Lógica frontend
├── vehicles_db.py                  # Base de datos de vehículos
├── requirements.txt                # Dependencias Python
│
├── src/                            # Nueva arquitectura limpia
│   ├── __init__.py
│   │
│   ├── domain/                     # Capa de Dominio
│   │   ├── __init__.py
│   │   └── models.py              # Vehicle, Preference, Recommendation, etc.
│   │
│   ├── infrastructure/             # Capa de Infraestructura
│   │   ├── __init__.py
│   │   └── repositories.py        # VehicleRepository, ConfigRepository
│   │
│   ├── application/                # Capa de Aplicación
│   │   ├── __init__.py
│   │   └── services.py            # RecommendationService, ChatService
│   │
│   ├── api/                        # Capa de API
│   │   ├── __init__.py
│   │   └── routes.py              # Definiciones de endpoints (futuro)
│   │
│   ├── presentation/               # Capa de Presentación
│   │   ├── __init__.py
│   │   └── static/                # Assets (CSS, JS)
│   │
│   └── config/                     # Configuración
│       ├── __init__.py
│       └── settings.py            # Variables de entorno y constantes
│
├── ARCHITECTURE.md                 # Documentación de arquitectura limpia
├── test_architecture.py            # Test suite para validar capas
└── README.md                       # Este archivo
```

## 🚀 Instalación y Ejecución

### 1️⃣ Clonar y Preparar Entorno

```bash
cd /workspaces/Mateo_DAIA

# Crear entorno virtual (recomendado)
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2️⃣ Configurar Gemini (Opcional)

Para usar el chat con IA, obtén una API Key de Google Gemini:

```bash
# Crear archivo .env
echo "GEMINI_API_KEY=tu_apikey_aqui" > .env
```

Sin esta variable, el chat retornará error 503, pero el resto del API funcionará.

### 3️⃣ Ejecutar el Servidor

```bash
# Desarrollo
python api.py

# Producción (con Gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 api:app
```

El servidor estará en: **http://localhost:5000**

### 4️⃣ Acceder a la Interfaz

- **Chat:** http://localhost:5000/chat
- **Health:** http://localhost:5000/health
- **API Docs:** http://localhost:5000/

## 📡 Endpoints API

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/health` | Health check del servidor |
| GET | `/api/vehicles` | Listar todos los vehículos |
| GET | `/api/vehicle-detail/<name>` | Detalles de un vehículo específico |
| POST | `/api/recommendations` | Obtener recomendaciones basadas en preferencias |
| POST | `/api/chat` | Chat en tiempo real con Gemini |
| POST | `/api/clear-session/<id>` | Limpiar sesión de chat |

### Ejemplo: Obtener Recomendaciones

```bash
curl -X POST http://localhost:5000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "preferences": {
      "presupuesto": 30000,
      "tipo_uso": "ciudad",
      "consumo_importante": true
    }
  }'
```

**Respuesta:**
```json
{
  "recommendations": [
    {
      "nombre": "Tesla Model 3",
      "categoria": "Eléctricos",
      "score": 92.5,
      "precio": 45000,
      "potencia": 283,
      "consumo": "eficiente",
      "pasajeros": 5,
      "caracteristicas": ["Eléctrico", "Autopilot"]
    }
  ],
  "total": 1
}
```

### Ejemplo: Chat con Gemini

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Quiero un auto deportivo",
    "session_id": "user123"
  }'
```

## 🧪 Ejecutar Tests

```bash
# Instalar pytest
pip install pytest

# Ejecutar tests
pytest test_architecture.py -v

# Con cobertura
pip install pytest-cov
pytest test_architecture.py --cov=src
```

## 🔄 Flujo de una Solicitud

```
1. Cliente envía: POST /api/recommendations {preferences}
   ↓
2. api.py parsea JSON y válida entrada
   ↓
3. Crea objeto Preference (domain/models.py)
   ↓
4. Llama RecommendationService.get_recommendations()
   ↓
5. Service usa VehicleRepository.get_all_vehicles()
   ↓
6. Repository retorna List[Vehicle] desde vehicles_db.py
   ↓
7. Service aplica algoritmo ponderado (30% presupuesto, 25% uso, etc.)
   ↓
8. Retorna List[Recommendation] ordenadas por score
   ↓
9. api.py formatea JSON
   ↓
10. Cliente recibe recomendaciones ordenadas
```

## 🎓 Clean Architecture Principles

La implementación sigue estos principios:

1. **Independencia de Frameworks** - El core de negocio no depende de Flask
2. **Testeabilidad** - Cada capa se puede testear aislada
3. **Independencia de BD** - Cambiar de BD es trivial (VehicleRepository abstrae esto)
4. **Cambio de UI** - Puede haber CLI, API, GraphQL sin cambiar lógica
5. **Independencia de agentes externos** - Gemini es inyectable

**Lectura:** [ARCHITECTURE.md](ARCHITECTURE.md) - Explicación detallada

## 🌐 Deployment en Vercel

El proyecto está configurado para Vercel:

```bash
git push origin main
# Vercel detecta y deploya automáticamente
# URL: https://mateo-daia-car-advisor.vercel.app
```

`vercel.json` ya está configurado para que Flask funcione en Vercel.

## 📊 Algoritmo de Recomendación

Pondera 8 factores:

```python
{
    "presupuesto": 0.30,      # 30% - Factor crítico
    "tipo_uso": 0.25,         # 25% - Uso previsto
    "consumo": 0.15,          # 15% - Eficiencia
    "traccion": 0.10,         # 10% - Sistema de tracción
    "pasajeros": 0.05,        # 5%  - Capacidad
    "combustible": 0.05,      # 5%  - Tipo combustible
    "lujo": 0.05,             # 5%  - Características de lujo
    "tecnologia": 0.05        # 5%  - Tecnología avanzada
}
```

## 🛠️ Tech Stack

- **Backend:** Flask 3.0.0 + Flask-CORS 4.0.0
- **IA:** Google Generative AI (Gemini)
- **Frontend:** HTML5 + CSS3 + JavaScript (vanilla)
- **Database:** En memoria (vehicles_db.py)
- **Architecture:** Clean Architecture (Domain-Driven Design)
- **Deployment:** Vercel

## 📋 Dependencias

Ver [requirements.txt](requirements.txt):

```
Flask==3.0.0
Flask-CORS==4.0.0
google-generativeai==0.3.0
python-dotenv==1.0.0
Gunicorn==21.2.0
```

## 🤝 Contribución

Para agregar nuevas funcionalidades:

1. **Lógica de negocio** → `src/application/services.py`
2. **Modelos** → `src/domain/models.py`
3. **Datos** → `src/infrastructure/repositories.py`
4. **Endpoints** → `api.py`
5. **Tests** → `test_architecture.py`

## 📝 Próximas Mejoras

- [ ] Cambiar base de datos en memoria a PostgreSQL
- [ ] Agregar autenticación de usuarios
- [ ] Implementar caché distribuida (Redis)
- [ ] Crear dashboard de analytics
- [ ] Expandir a 200+ vehículos
- [ ] Agregar filtros avanzados
- [ ] Múltiples idiomas (i18n)

## 📞 Soporte

- 📧 Email: [Tu email]
- 🐛 Issues: GitHub Issues
- 💬 Chat: [Tu contacto]

## 📄 Licencia

Este proyecto está bajo la licencia MIT.

---

**Versión:** 2.0 (Clean Architecture)  
**Última actualización:** 2024  
**Status:** ✅ Production Ready
