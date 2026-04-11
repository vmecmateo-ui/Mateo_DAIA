# 🚀 Quick Start - Asesor de Automóviles Mejorado

## ⚡ Comenzar en 3 minutos

### Opción 1: Ejecutar Todo Automáticamente (Recomendado)

```bash
cd /workspaces/Mateo_DAIA
./start-app.sh
```

Luego abre en tu navegador:
- **Chat Inteligente**: http://localhost:8001/chat.html
- **Dashboard Original**: http://localhost:8001/index.html

### Opción 2: Ejecución Manual

**Terminal 1 - Backend API:**
```bash
python3 api.py
```

**Terminal 2 - Frontend Estático:**
```bash
python3 -m http.server 8001
```

**Navegador:**
- Abre http://localhost:8001/chat.html

---

## 🎯 Características Nuevas

✨ **Chat en Tiempo Real**
- Conversación natural con IA (requiere Gemini API Key)
- Historial de sesión
- Recomendaciones automáticas

🎨 **Interfaz Mejorada**
- Chat interactivo con sidebar
- Información técnica en vivo
- Modal con detalles de vehículos
- Sugerencias rápidas

⚡ **API REST Completa**
- `/api/chat` - Chat con Gemini
- `/api/vehicles` - Listar vehículos
- `/api/vehicle-detail/<name>` - Detalles completos
- `/api/recommendations` - Obtener recomendaciones
- `/health` - Verificar estado

---

## 🔑 Habilitar Gemini AI (Opcional)

Para que el chat funcione con Gemini:

1. **Obtén API Key**: https://ai.google.dev/
2. **Crea `.env`**:
   ```bash
   cp .env.example .env
   ```
3. **Edita `.env`** e ingresa tu clave:
   ```env
   GEMINI_API_KEY=AIzaSyD9QT8kEy...
   ```
4. **Reinicia el servidor**:
   ```bash
   python3 api.py
   ```

👉 Ver detalles completos en [GEMINI_SETUP.md](GEMINI_SETUP.md)

---

## 🧪 Probar API sin Gemini

El API funciona perfectamente sin Gemini para recomendaciones:

```bash
# Listar vehículos
curl http://localhost:5000/api/vehicles

# Obtener recomendaciones
curl -X POST http://localhost:5000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "test",
    "preferences": {"presupuesto": "medio", "tipo_uso": "familia"}
  }'

# Ver detalles
curl http://localhost:5000/api/vehicle-detail/Tesla%20Model%203
```

O ejecuta el test automático:
```bash
./test-api.sh
```

---

## 📚 Estructura de Archivos

```
Mateo_DAIA/
├── 🤖 Backend
│   ├── api.py                  # Servidor Flask + Gemini
│   ├── recommendations.py      # Motor de recomendaciones
│   └── vehicles_db.py         # Base de datos
│
├── 💬 Frontend Chat
│   ├── chat.html              # Interfaz mejorada
│   ├── chat-styles.css        # Estilos modernos
│   └── chat-app.js           # Lógica del chat
│
├── 📱 Frontend Original
│   ├── index.html             # Dashboard
│   ├── app.js                 # Lógica original
│   └── styles.css             # Estilos
│
├── ⚙️ Configuración
│   ├── .env.example           # Variables de entorno
│   ├── vercel.json            # Deploy en Vercel
│   ├── requirements.txt        # CLI deps
│   └── requirements-web.txt   # Backend deps
│
└── 📖 Documentación
    ├── CHAT_README.md         # Guía completa
    ├── GEMINI_SETUP.md        # Config Gemini
    ├── QUICKSTART.md          # Este archivo
    └── README.md              # Original
```

---

## 🌐 Versiones Disponibles

### Versión CLI (Clásica)
```bash
python3 chatbot.py
```

### Versión Web - Dashboard
```
http://localhost:8001/index.html
```

### Versión Web - Chat Inteligente ⭐ NUEVO
```
http://localhost:8001/chat.html
```

### Versión Producción (Vercel)
```
https://mateo-daia-car-advisor.vercel.app
```

---

## 🚀 Desplegar a Producción

### Vercel (Frontend)
```bash
npx vercel --prod
```

### Heroku (Backend)
```bash
git push heroku main
```

### Railway
```bash
railway up
```

---

## 🆘 Problemas Comunes

### "Puerto 5000 en uso"
```bash
# Usar otro puerto
PORT=3000 python3 api.py
```

### "CORS Error"
- CORS está habilitado en api.py
- Verifica que los puertos sean correctos

### "Chat no responde"
- Verifica que GEMINI_API_KEY esté configurada
- Sin clave, el chat mostrará error amable

### "Frontend no carga"
```bash
# Reinicia el servidor estático
python3 -m http.server 8001
```

---

## 📊 Datos Disponibles

- **45+ vehículos** en 7 categorías
- **Precios de $18,000 a $120,000**
- **7 características de búsqueda**
- **Información técnica completa**

---

## 💡 Tips

1. **Copia este documento** para referencia rápida
2. **Bookmark los URLs** del frontend
3. **Lee GEMINI_SETUP.md** para habilitar IA completa
4. **Ejecuta test-api.sh** para verificar todo
5. **Verifica CHAT_README.md** para ejemplos detallados

---

## ✨ Ejemplo de Uso

1. Abre http://localhost:8001/chat.html
2. Escribe: "Tengo $30,000 para un auto familiar"
3. IA responde y muestra recomendaciones
4. Clickea en una recomendación para detalles
5. ¡Listo! 🎉

---

**¿Necesitas ayuda?** 
Lee [CHAT_README.md](CHAT_README.md) para la guía completa.

**¿Problemas con Gemini?**
Consulta [GEMINI_SETUP.md](GEMINI_SETUP.md).

---

_Última actualización: Abril 2026_
