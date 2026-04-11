# 🚀 QUICK START - Mateo DAIA v2.0

## En 3 Pasos

### 1️⃣ Instalar
```bash
pip install -r requirements.txt
```

### 2️⃣ Ejecutar
```bash
python api.py
```

### 3️⃣ Acceder
- **Web UI:** http://localhost:5000/chat
- **Health:** http://localhost:5000/health
- **API Docs:** http://localhost:5000/

---

## Endpoints Principales

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/health` | GET | State del servidor |
| `/api/vehicles` | GET | Listar autos (34 total) |
| `/api/recommendations` | POST | Recomendaciones por preferencias |
| `/api/chat` | POST | Chat con Gemini (requiere API Key) |
| `/api/vehicle-detail/<name>` | GET | Detalles de un auto |

---

## Ejemplo: Obtener Recomendaciones

```bash
curl -X POST http://localhost:5000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "preferences": {
      "presupuesto": 30000,
      "tipo_uso": "ciudad"
    }
  }'
```

**Respuesta:**
```json
{
  "recommendations": [
    {
      "nombre": "Tesla Model 3",
      "score": 92.5,
      "categoria": "Eléctricos",
      "precio": 45000,
      "potencia": 283,
      "consumo": "eficiente"
    }
  ],
  "total": 1
}
```

---

## Pruebas

```bash
# Ejecutar 17 tests
pytest test_architecture.py -v

# Con cobertura
pytest test_architecture.py --cov=src --cov-report=html
```

---

## Configuración Avanzada

### Habilitar Gemini AI
```bash
# 1. Obtén API Key en https://ai.google.dev/
# 2. Crea .env
echo "GEMINI_API_KEY=tu_key_aqui" > .env

# 3. Reinicia servidor
python api.py
```

Ahora `/api/chat` funcionará con IA.

---

## Documentación Completa

- **Para arquitectos:** Lee `ARCHITECTURE.md`
- **Para desarrolladores:** Lee `DEVELOPER_GUIDE.md`
- **Para usuarios:** Lee `CLEAN_ARCHITECTURE_README.md`
- **Para resumen:** Lee `SUMMARY.md`

---

## Stack Técnico

- **Backend:** Flask 3.0.0
- **IA:** Google Gemini
- **Arquitectura:** Clean Architecture (5 capas)
- **BD:** En memoria (34 vehículos)
- **Frontend:** HTML5 + CSS3 + JavaScript

---

## Estructura de Capas

```
API (Flask) 
  ↓
Services (Lógica)
  ↓
Repositories (Datos)
  ↓
Models (Dominio)
```

Cada capa **independiente y testeable**.

---

## Próximas Mejoras

- [ ] PostgreSQL integrado
- [ ] Autenticación JWT
- [ ] Redis para caché
- [ ] Frontend en React
- [ ] Monitoreo en producción

---

**¡Listo para usar!** 🎉
