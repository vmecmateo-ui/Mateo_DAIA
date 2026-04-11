---
name: backend-fastapi
description: >
  Use when creating, modifying or extending the backend of Mateo DAIA.
  Activates for: "create endpoint", "add service", "refactor", "add MCP tool",
  "add vehicle", "update recommendation algorithm".
compatibility: Python 3.10+, Flask 3.0, Clean Architecture
---

# Arquitectura del Proyecto

src/domain/ → src/application/ → src/infrastructure/ → api.py

## Principios obligatorios
1. Nunca importar Flask ni Gemini en domain/ o application/
2. Repositorios en infrastructure/ — nunca lógica en endpoints
3. System prompt desde skills/*.md — nunca hardcodeado
4. Knowledge desde knowledge/*.md — actualizables sin redeployar
5. GEMINI_API_KEY siempre desde os.getenv() — nunca en código

## Estructura de capas
- `src/domain/models.py` → dataclasses puras (Vehicle, Preference, etc.)
- `src/infrastructure/repositories.py` → VehicleRepository, ConfigRepository
- `src/application/services.py` → RecommendationService, ChatService
- `src/config/settings.py` → configuración centralizada
- `api.py` → Flask entrypoint, usa services
- `mcp/servidormcp.py` → herramientas MCP, usa VEHICLES_DATABASE

## Lo que el agente NO debe hacer
- Hardcodear API keys o system prompts
- Mezclar capas en un mismo archivo
- Crear lógica de negocio directamente en los endpoints
- Importar infrastructure desde domain

## Convenciones
- Type hints en TODAS las funciones
- Try/except explícito — nunca except: pass
- Nombres en español para variables de dominio
- Docstrings en todas las clases públicas
