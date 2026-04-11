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
