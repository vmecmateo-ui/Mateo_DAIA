"""
Backend API - Clean Architecture
Punto de entrada principal que usa las capas de arquitectura limpia
"""

import os
import sys
import json
from pathlib import Path

# Agregar el directorio raiz al path para importaciones
sys.path.insert(0, str(Path(__file__).parent))

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import google.generativeai as genai

# IMPORTAR desde la arquitectura limpia
from src.infrastructure.repositories import VehicleRepository, ConfigRepository
from src.infrastructure.vehicles_db import VEHICLES_DATABASE
from src.application.services import (
    RecommendationService,
    ChatService,
    PreferenceExtractionService
)
from src.config import GEMINI_API_KEY, SYSTEM_PROMPT

# ========================
# INICIALIZACIÓN
# ========================

app = Flask(__name__)
CORS(app)

# Configurar Gemini
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-pro")
else:
    model = None

# Inicializar capas
vehicle_repo = VehicleRepository(VEHICLES_DATABASE)
config_repo = ConfigRepository()
recommendation_service = RecommendationService(vehicle_repo)
chat_service = ChatService()


def find_vehicle_by_name_in_message(message: str):
    lower_text = message.lower()
    for vehicle in vehicle_repo.get_all_vehicles():
        if vehicle.nombre.lower() in lower_text:
            return vehicle
    return None


def build_vehicle_summary(vehicle):
    use_tags = [
        tag for tag in ["ciudad", "familia", "aventura", "trabajo", "deportivo", "ecologico"]
        if getattr(vehicle, tag, False)
    ]
    uses_text = ", ".join(use_tags) if use_tags else "uso múltiple"
    return (
        f"El {vehicle.nombre} es un {vehicle.categoria} diseñado para {uses_text}. "
        f"Tiene {vehicle.potencia} de potencia, consume {vehicle.consumo}, "
        f"funciona con {vehicle.tipo_combustible}, puede llevar hasta {vehicle.pasajeros} pasajeros "
        f"y ofrece tracción {vehicle.traccion}. Su precio aproximado es {vehicle.precio}."
    )


def build_recommendation_summary(recommendations):
    if not recommendations:
        return "No tengo suficientes datos aún para recomendar un vehículo específico."
    top = recommendations[:3]
    lines = [
        f"{idx + 1}. {rec.vehicle.nombre} ({rec.vehicle.categoria}) - {round(rec.score, 1)}% compatibilidad"
        for idx, rec in enumerate(top)
    ]
    return "Te recomiendo estos vehículos según lo que has contado:\n" + "\n".join(lines)


def generate_fallback_response(user_message: str, session):
    lower = user_message.lower()
    vehicle = find_vehicle_by_name_in_message(user_message)
    
    if vehicle:
        if any(keyword in lower for keyword in ["precio", "costo", "valor", "cuesta"]):
            return f"El {vehicle.nombre} tiene un precio aproximado de {vehicle.precio}."
        if any(keyword in lower for keyword in ["característica", "especificación", "especs", "detalles"]):
            return build_vehicle_summary(vehicle)
        if any(keyword in lower for keyword in ["recomienda", "mejor", "sugerir", "sugerencia"]):
            recs = recommendation_service.get_recommendations(session.preferences, top_n=3)
            return build_recommendation_summary(recs)
        return build_vehicle_summary(vehicle)
    
    if any(keyword in lower for keyword in ["recomienda", "qué auto", "qué vehículo", "me recomiendas", "sugerencia", "sugiere"]):
        if any([session.preferences.presupuesto, session.preferences.tipo_uso, session.preferences.tamano, session.preferences.lujo, session.preferences.tecnologia]):
            recs = recommendation_service.get_recommendations(session.preferences, top_n=3)
            return build_recommendation_summary(recs)
        return (
            "Para recomendarte un auto ideal necesito conocer tu presupuesto, "
            "tu uso principal (ciudad, familia, aventura, trabajo, deportivo) y si prefieres algo ecológico o de lujo."
        )

    if any(keyword in lower for keyword in ["familia", "ciudad", "aventura", "deportivo", "ecológico", "eléctrico", "lujo", "tecnología"]):
        if any([session.preferences.presupuesto, session.preferences.tipo_uso, session.preferences.tamano]):
            recs = recommendation_service.get_recommendations(session.preferences, top_n=3)
            return build_recommendation_summary(recs)
        return (
            "Entiendo lo que buscas. Cuéntame más: ¿cuál es tu presupuesto, cuántas personas viajan y preferirías un auto ecológico o deportivo?"
        )

    if any([session.preferences.presupuesto, session.preferences.tipo_uso, session.preferences.tamano, session.preferences.lujo, session.preferences.tecnologia]):
        recs = recommendation_service.get_recommendations(session.preferences, top_n=3)
        if recs:
            return build_recommendation_summary(recs)

    return (
        "Soy tu asesor de automóviles. Puedes preguntarme cualquier cosa sobre presupuesto, uso, consumo, tecnología o modelos específicos. "
        "Por ejemplo: 'Recomiéndame un auto para familia con 30k' o '¿Qué auto consume menos en ciudad?'."
    )


# ========================
# HEALTH & STATUS
# ========================

@app.route("/health", methods=["GET"])
def health():
    """Health check del servidor"""
    return jsonify({
        "status": "ok",
        "gemini_configured": model is not None,
        "active_sessions": len(chat_service.sessions),
        "total_vehicles": vehicle_repo.count()
    })


# ========================
# CHAT ENDPOINTS
# ========================

@app.route("/api/chat", methods=["POST"])
def chat():
    """Chat en tiempo real con Gemini (requiere API Key)"""
    data = request.json or {}
    message = data.get("message", "").strip()
    session_id = data.get("session_id", "default")
    
    if not message:
        return jsonify({"error": "Mensaje vacío"}), 400
    
    if not model:
        return jsonify({"error": "Gemini no configurado. Establece GEMINI_API_KEY."}), 503
    
    try:
        # Agregar mensaje de usuario a la sesión y extraer preferencias
        chat_service.add_message(session_id, "user", message)
        session = chat_service.get_session(session_id)
        extracted = PreferenceExtractionService.extract_from_message(message)
        for key, value in extracted.items():
            if value is not None:
                setattr(session.preferences, key, value)
        
        # Generar respuesta por IA o con fallback local
        assistant_response = None
        if model:
            try:
                history = chat_service.get_conversation_history(session_id)
                conversation_text = SYSTEM_PROMPT + "\n\n"
                for msg in history[-20:]:
                    conversation_text += f"{msg['role'].upper()}: {msg['content']}\n"
                response = model.generate_content(conversation_text)
                assistant_response = response.text
            except Exception as model_error:
                print(f"[WARN] Gemini API failed, usando fallback local: {model_error}")
                assistant_response = generate_fallback_response(message, session)
        else:
            assistant_response = generate_fallback_response(message, session)
        
        # Agregar respuesta de asistente al historial
        chat_service.add_message(session_id, "assistant", assistant_response)
        
        # Generar recomendaciones si hay preferencias definidas
        recommendations = []
        if any([
            session.preferences.presupuesto,
            session.preferences.tipo_uso,
            session.preferences.consumo_importante,
            session.preferences.tamano,
            session.preferences.lujo,
            session.preferences.tecnologia,
            session.preferences.traccion,
            session.preferences.pasajeros,
            session.preferences.combustible
        ]):
            recommendations = [rec.to_dict() for rec in recommendation_service.get_recommendations(session.preferences, top_n=5)]
        
        return jsonify({
            "response": assistant_response,
            "session_id": session_id,
            "recommendations": recommendations
        })
    except Exception as e:
        return jsonify({"error": f"Error: {str(e)}"}), 500


# ========================
# RECOMMENDATIONS
# ========================

@app.route("/api/recommendations", methods=["POST"])
def recommendations():
    """Obtener recomendaciones basadas en preferencias"""
    data = request.json or {}
    session_id = data.get("session_id", "default")
    prefs_data = data.get("preferences", {})
    
    try:
        from src.domain.models import Preference
        
        # Crear objeto Preference
        pref = Preference(
            presupuesto=prefs_data.get("presupuesto"),
            tipo_uso=prefs_data.get("tipo_uso"),
            consumo_importante=prefs_data.get("consumo_importante"),
            tamano=prefs_data.get("tamano"),
            lujo=prefs_data.get("lujo", False),
            tecnologia=prefs_data.get("tecnologia", False),
        )
        
        # Obtener recomendaciones
        recs = recommendation_service.get_recommendations(pref, top_n=6)
        
        # Formatear respuesta
        formatted = []
        for rec in recs:
            formatted.append({
                "nombre": rec.vehicle.nombre,
                "categoria": rec.vehicle.categoria,
                "score": round(rec.score, 1),
                "precio": rec.vehicle.precio,
                "potencia": rec.vehicle.potencia,
                "consumo": rec.vehicle.consumo,
                "pasajeros": rec.vehicle.pasajeros,
                "caracteristicas": rec.vehicle.caracteristicas
            })
        
        return jsonify({
            "recommendations": formatted,
            "total": len(formatted)
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ========================
# VEHICLES
# ========================

@app.route("/api/vehicles", methods=["GET"])
def vehicles():
    """Listar todos los vehículos"""
    try:
        all_vehicles = vehicle_repo.get_all_vehicles()
        
        vehicles_data = [{
            "nombre": v.nombre,
            "categoria": v.categoria,
            "precio": v.precio,
            "potencia": v.potencia,
            "consumo": v.consumo,
            "tipo_combustible": v.tipo_combustible,
            "pasajeros": v.pasajeros,
            "marcas": v.marcas,
            "caracteristicas": v.caracteristicas
        } for v in all_vehicles]
        
        return jsonify({
            "vehicles": vehicles_data,
            "total": len(vehicles_data)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/vehicle-detail/<vehicle_name>", methods=["GET"])
def vehicle_detail(vehicle_name):
    """Detalles completos de un vehículo"""
    try:
        vehicle = vehicle_repo.get_vehicle_by_name(vehicle_name)
        
        if not vehicle:
            return jsonify({"error": f"Vehículo no encontrado: {vehicle_name}"}), 404
        
        return jsonify({
            "nombre": vehicle.nombre,
            "categoria": vehicle.categoria,
            "precio": vehicle.precio,
            "potencia": vehicle.potencia,
            "consumo": vehicle.consumo,
            "tipo_combustible": vehicle.tipo_combustible,
            "transmision": vehicle.transmision,
            "pasajeros": vehicle.pasajeros,
            "maletero": vehicle.maletero,
            "tamaño": vehicle.tamaño,
            "traccion": vehicle.traccion,
            "marcas": vehicle.marcas,
            "caracteristicas": vehicle.caracteristicas
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ========================
# SESSION MANAGEMENT
# ========================

@app.route("/api/clear-session/<session_id>", methods=["POST"])
def clear_session(session_id):
    """Limpiar sesión"""
    try:
        chat_service.clear_session(session_id)
        return jsonify({"message": f"Sesión {session_id} limpiada"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ========================
# STATIC FILES (para desarrollo local)
# ========================

@app.route("/chat", methods=["GET"])
def serve_chat():
    """Servir chat.html en desarrollo local"""
    try:
        return send_from_directory(".", "chat.html")
    except:
        return jsonify({"error": "chat.html no encontrado"}), 404


@app.route("/", methods=["GET"])
def serve_root():
    """Raíz del servidor"""
    return jsonify({
        "service": "Mateo DAIA Car Advisor API",
        "version": "2.0 (Clean Architecture)",
        "endpoints": {
            "health": "/health",
            "chat": "/api/chat",
            "recommendations": "/api/recommendations",
            "vehicles": "/api/vehicles",
            "vehicle_detail": "/api/vehicle-detail/<name>",
            "chat_ui": "/chat"
        }
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    app.run(debug=debug, host="0.0.0.0", port=port)
