# ⚙️ Configuración de Google Gemini

## Paso 1: Obtener API Key

1. **Abre Google AI Studio**
   - Ve a https://ai.google.dev/
   - Haz clic en **"Get API Key"** (arriba a la derecha)

2. **Crea una nueva clave**
   - Haz clic en **"Create API key in new project"**
   - O selecciona un proyecto existente
   - Se generará una clave automáticamente

3. **Copia tu API Key**
   - Haz clic en el botón de copiar junto a la clave
   - La clave tendrá este formato: `AIza...`

## Paso 2: Configurar el archivo .env

### Opción A: Usando archivo .env

```bash
# Navega al directorio del proyecto
cd /workspaces/Mateo_DAIA

# Copia el archivo de ejemplo
cp .env.example .env

# Edita el archivo .env (usa tu editor favorito)
# Reemplaza:
#   GEMINI_API_KEY=tu_clave_aqui
# Con tu clave real, por ejemplo:
#   GEMINI_API_KEY=AIzaSyD9QT8kEy...
```

### Opción B: Variable de entorno del sistema

```bash
export GEMINI_API_KEY="AIzaSyD9QT8kEy..."
python3 api.py
```

### Opción C: Crear .env localmente en dev

Crea `.env` en la raíz del proyecto:

```env
GEMINI_API_KEY=AIzaSyD9QT8kEy...
PORT=5000
FLASK_ENV=development
```

## Paso 3: Verificar que funciona

```bash
# 1. Inicia el servidor
python3 api.py

# 2. En otra terminal, prueba el endpoint
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hola, busco un auto familiar con presupuesto de $30,000",
    "session_id": "test"
  }'
```

Si la respuesta incluye un texto de la IA, ¡funciona! 🎉

## ❓ Preguntas Frecuentes

### P: ¿Cuál es el límite de uso?
R: Gemini ofrece **60 solicitudes por minuto** en el plan gratuito. Perfecto para desarrollo y pruebas.

### P: ¿Es seguro compartir mi API Key?
R: **NO**, mantén tu API Key privada. No la compartas en:
- Repositorios públicos de Git
- Código del cliente
- Issues o foros públicos

Revoca tu clave si se expone accidentalmente.

### P: ¿Qué pasa si no tengo API Key?
R: El chat funcionará en modo limitado. El backend retornará un error amable pidiendo que configures la clave.

### P: ¿Cómo cambio mi API Key later?
R: Simplemente edita `.env` o la variable de entorno y reinicia el servidor.

### P: ¿Debo pagar por Gemini?
R: No, Google ofrece un **plan gratuito generoso**. Solo pagarías si exceeds los límites.

## 🚀 Iniciando la aplicación completa

Una vez que tengas tu API Key configurada:

```bash
# Opción 1: Script automático
./start-app.sh

# Opción 2: Manual
# Terminal 1 - Backend
python3 api.py

# Terminal 2 - Frontend
python3 -m http.server 8001

# Luego abre: http://localhost:8001/chat.html
```

## 📊 Monitorear uso de API

En Google AI Studio puedes ver:
- Requests realizados
- Uso de tokens
- Límites restantes

Visita: https://ai.google.dev/ → Dashboard

---

**¡Listo! Ahora puedes usar el chat inteligente con Gemini. 🤖**
