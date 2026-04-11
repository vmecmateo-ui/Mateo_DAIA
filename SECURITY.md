# Guía de Seguridad - Cifrado de API Keys

## 🔐 Problema

Las API keys en archivos `.env` están en **texto plano** y expuestas si:
- Alguien accede al repositorio
- El archivo se expone accidentalmente
- Se haya cometido el `.env` al repositorio

## ✅ Solución

Usamos `cryptography` para cifrar variables sensibles.

## Pasos para cifrar API keys

### 1. **Instalar dependencias**

```bash
pip install cryptography
```

### 2. **Crear archivo .env.encrypted**

```bash
python src/config/encryptor.py encrypt
```

Esto:
- Lee `.env`
- Genera una clave `
.env.key` (solo tu máquina)
- Crea `.env.encrypted` con valores cifrados

### 3. **Proteger .env.key**

Asegúrate de que está en `.gitignore`:

```bash
# .gitignore
.env
.env.key  # ← NUNCA COMMITTEAR
.env.local
```

### 4. **Uso en desarrollo**

```python
from src.config.encryptor import load_encrypted_env

# Descifra y carga todas las variables
load_encrypted_env()

# Ahora puedes acceder a:
import os
api_key = os.getenv("GEMINI_API_KEY")  # Ya descifrada
```

### 5. **Uso en Vercel (Producción)**

**No cifres en Vercel**, usa variables de entorno secretas:

1. Ve a https://vercel.com/settings/env-vars
2. Agrega `GEMINI_API_KEY` (valor descifrado)
3. Vercel automáticamente carga las variables

## Estructura de archivos

```
.
├── .env                 ← Nunca committear (privado, texto plano)
├── .env.example         ← Compartir (sin valores reales)
├── .env.encrypted       ← Committear (valores cifrados) ✅
├── .env.key             ← Nunca committear (clave privada) 🔒
└── src/config/
    ├── encryptor.py     ← Script de cifrado
    └── settings.py      ← Carga env, automáticamente descifra
```

## Ejemplo de uso en settings.py

```python
from pathlib import Path

# Automáticamente descifra si existe .env.encrypted
if Path(".env.encrypted").exists():
    from src.config.encryptor import load_encrypted_env
    load_encrypted_env()

# Ahora funciona
API_KEY = os.getenv("GEMINI_API_KEY")
```

## Flujo de desarrollo

1. **Desarrollo local**:
   ```bash
   # Crear .env.encrypted
   python src/config/encryptor.py encrypt
   
   # Versionar
   git add .env.encrypted
   git add src/config/encryptor.py
   
   # NO committear
   git config core.excludesfile .gitignore
   # .gitignore contiene: .env, .env.key
   ```

2. **Compartir credenciales con el equipo**:
   - Envía `.env.key` por canal seguro (Slack, email cifrado)
   - Coloca en `.env.key` en la carpeta raíz
   - Ejecuta: `python src/config/settings.py`

3. **Producción (Vercel)**:
   - NO uses `.env.encrypted`
   - USA variables secretas en Vercel dashboard
   - Las variables se inyectan automáticamente

## Seguridad

| Ambiente | Método | Seguridad |
|----------|--------|-----------|
| Local | `.env.encrypted` + `.env.key` | 🟢 Alta (clave local) |
| Git | `.env.encrypted` en repo | 🟡 Media (cifrada) |
| Vercel | Variables secretas | 🟢 Alta (sellos de Vercel) |
| GitHub Secrets | Para CI/CD | 🟢 Alta (GitHub) |

## ⚠️ IMPORTANTE

- **NUNCA** commitear `.env` con valores reales
- **NUNCA** commitear `.env.key`
- **SIEMPRE** agregar a `.gitignore`:
  ```
  .env
  .env.key
  .env.local
  *.enc
  ```

## Regenerar claves

Si `.env.key` se expone:

```bash
# 1. Eliminar
rm .env.key

# 2. Regenerar
python src/config/encryptor.py encrypt

# 3. Cambiar todas las keys en Gemini, OpenAI, etc.
```
