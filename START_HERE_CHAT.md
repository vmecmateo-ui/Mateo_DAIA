👋 **¡Bienvenido! Aquí está tu Asesor de Automóviles Mejorado**

## 🎯 Lo Nuevo

Hemos completado una versión **completamente mejorada** con:
- ✨ Chat inteligente en tiempo real con Gemini AI
- 🎨 Interfaz didáctica moderna (dark mode)
- ⚡ Backend API REST completamente funcional
- 📊 Información técnica sobre 45+ vehículos
- 🚀 Listo para producción

---

## ⚡ INICIO RÁPIDO (30 segundos)

### Opción 1️⃣: Automática (Recomendada)
```bash
./start-app.sh
```
Luego abre: **http://localhost:8001/chat.html**

### Opción 2️⃣: Manual
```bash
# Terminal 1
python3 api.py

# Terminal 2  
python3 -m http.server 8001
```
Luego abre: **http://localhost:8001/chat.html**

---

## 📚 Documentación

Lee estos archivos en este orden:

1. **[QUICKSTART_CHAT.md](QUICKSTART_CHAT.md)** ⭐ EMPIEZA AQUÍ
   - Guía rápida (5 minutos)
   - Ejemplos de uso
   - URLs disponibles

2. **[CHAT_README.md](CHAT_README.md)**
   - Guía completa y detallada
   - Arquitectura del sistema
   - Todas las características

3. **[GEMINI_SETUP.md](GEMINI_SETUP.md)**
   - Cómo habilitar Gemini AI
   - Obtener API Key gratuita
   - Configuración paso a paso

4. **[DEPLOYMENT_SUMMARY.md](DEPLOYMENT_SUMMARY.md)**
   - Resumen técnico
   - Estadísticas del proyecto
   - API endpoints

---

## 🔗 URLs Importantes

| Nombre | URL |
|--------|-----|
| **Chat Inteligente** | http://localhost:8001/chat.html |
| Dashboard Original | http://localhost:8001/index.html |
| Backend API | http://localhost:5000 |
| Vercel (Producción) | https://mateo-daia-car-advisor.vercel.app |
| Gemini Setup | https://ai.google.dev/ |

---

## 📁 Archivos Clave

```
NUEVOS:
├── api.py                 # Backend Flask
├── chat.html              # Interfaz chat
├── chat-styles.css        # Estilos
├── chat-app.js           # Lógica
├── start-app.sh          # Script arranque
└── GEMINI_SETUP.md       # Configuración

DOCUMENTOS:
├── QUICKSTART_CHAT.md    ← EMPIEZA AQUÍ
├── CHAT_README.md
├── GEMINI_SETUP.md
└── DEPLOYMENT_SUMMARY.md

ORIGINALES: (intactos)
├── chatbot.py
├── index.html
└── app.js
```

---

## 🚀 Próximo Paso (Opcional)

Para activar **Gemini AI Chat**:

1. Ve a: https://ai.google.dev/
2. Obtén tu API Key (gratuita)
3. Crea archivo `.env` en la raíz:
   ```env
   GEMINI_API_KEY=tu_clave_aqui
   ```
4. Reinicia el servidor

👉 Ver detalles en [GEMINI_SETUP.md](GEMINI_SETUP.md)

---

## 💡 Tips

- 🌐 No necesitas Gemini para probar - funciona sin IA también
- 🔄 Los archivos de la versión CLI original siguen disponibles
- 📱 Totalmente responsivo en móvil
- ⚙️ API lista para integrar en otros proyectos
- 🎨 Dark mode automático

---

## 🆘 Ayuda Rápida

**¿Qué ver primero?**
→ Lee [QUICKSTART_CHAT.md](QUICKSTART_CHAT.md)

**¿Cómo funciona?**
→ Abre [CHAT_README.md](CHAT_README.md)

**¿Cómo activar IA?**
→ Consulta [GEMINI_SETUP.md](GEMINI_SETUP.md)

**¿Detalles técnicos?**
→ Revisa [DEPLOYMENT_SUMMARY.md](DEPLOYMENT_SUMMARY.md)

---

## ✅ Estado

- ✅ Backend funcionando
- ✅ Frontend listo
- ✅ API probada
- ✅ Documentación completa
- ⏳ Gemini: opcional (requiere API Key)

---

**¡Listo para comenzar! 🚗**

*Ejecuta `./start-app.sh` ahora mismo*
