"""
Configuration Module - Centraliza todas las configuraciones del sistema
"""

import os
from typing import Dict, List
from pathlib import Path

# === LOAD ENCRYPTED ENV IF EXISTS ===
# En producción (Vercel), las variables están en env secretas
# En desarrollo, cargamos desde .env o .env.encrypted
env_encrypted = Path(".env.encrypted")
if env_encrypted.exists():
    try:
        from src.config.encryptor import load_encrypted_env
        load_encrypted_env()
    except Exception as e:
        print(f"⚠️  No se pudo cargar .env.encrypted: {e}")

# === ENVIRONMENT ===
DEBUG_MODE = os.getenv("DEBUG", "True").lower() == "true"
PORT = int(os.getenv("PORT", 5000))
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# === BUSINESS LOGIC CONSTANTS ===

# Ponderaciones del algoritmo de recomendación (suman 100%)
RECOMMENDATION_WEIGHTS = {
    "presupuesto": 0.30,
    "tipo_uso": 0.25,
    "consumo": 0.15,
    "traccion": 0.10,
    "pasajeros": 0.05,
    "combustible": 0.05,
    "lujo": 0.05,
    "tecnologia": 0.05
}

# Presupuestos válidos
BUDGET_RANGES = {
    "muy_bajo": (0, 15000),
    "bajo": (15000, 25000),
    "medio": (25000, 40000),
    "alto": (40000, 60000),
    "muy_alto": (60000, float('inf'))
}

# Tipos de uso
USAGE_TYPES = [
    "ciudad",
    "autopista",
    "carretera",
    "todoterreno",
    "deportivo"
]

# Consumo combustible
CONSUMPTION_LEVELS = [
    "eficiente",
    "moderado",
    "normal",
    "elevado"
]

# Tipos de combustible
FUEL_TYPES = [
    "gasolina",
    "diesel",
    "hibrido",
    "electrico"
]

# Tamaños de vehículos
VEHICLE_SIZES = [
    "compacto",
    "pequeño",
    "medio",
    "grande",
    "suv"
]

# Sistemas de tracción
TRACTION_SYSTEMS = [
    "traccion_delantera",
    "traccion_trasera",
    "traccion_total"
]

# === GEMINI AI ===
GEMINI_MODEL = "gemini-pro"
SYSTEM_PROMPT = """Eres un asesor experto en automóviles. Tu objetivo es ayudar al usuario a encontrar el vehículo perfecto.
Sé conversacional, amigable y proporciona datos técnicos específicos cuando sea relevante.
Si el usuario pregunta por vehículos, proporciona recomendaciones útiles basadas en sus necesidades.
Si necesitas más información sobre sus preferencias, formula preguntas claras y concisas."""

# === CHAT CONFIG ===
MAX_CONVERSATION_LENGTH = 50  # máximo de mensajes en una sesión
SESSION_TIMEOUT_HOURS = 24

# === API RESPONSE CONFIG ===
DEFAULT_RECOMMENDATIONS_COUNT = 6
MAX_RECOMMENDATIONS_COUNT = 10

# === CATEGORIES ===
VEHICLE_CATEGORIES = [
    "Sedanes",
    "SUVs",
    "Compactos",
    "Deportivos",
    "Vans",
    "Pickups",
    "Lujosos"
]

# === DATABASE CONFIG ===
# Configuración del repositorio
REPOSITORY_CONFIG = {
    "cache_enabled": True,
    "cache_ttl_seconds": 3600
}


def get_config() -> Dict:
    """Retorna configuración completa como diccionario"""
    return {
        "debug": DEBUG_MODE,
        "port": PORT,
        "gemini_configured": bool(GEMINI_API_KEY),
        "weights": RECOMMENDATION_WEIGHTS,
        "budget_ranges": BUDGET_RANGES,
        "fuel_types": FUEL_TYPES,
        "vehicle_sizes": VEHICLE_SIZES,
        "categories": VEHICLE_CATEGORIES
    }
