"""
API Layer - Endpoints REST
Usa los servicios de la application layer
"""

import os
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

from src.infrastructure.repositories import VehicleRepository
from src.application.services import RecommendationService, ChatService, PreferenceExtractionService
from src.domain.models import Preference
from vehicles_db import VEHICLES_DATABASE

# Inicializar Flask
app = Flask(__name__)
CORS(app)

# Configurar Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-pro")
else:
    model = None

# Inicializar repositorios y servicios
vehicle_repo = VehicleRepository(VEHICLES_DATABASE)
recommendation_service = RecommendationService(vehicle_repo)
chat_service = ChatService()

# Sistema prompt para Gemini
SYSTEM_CONTEXT = """Eres un asesor experto en automóviles. Tu objetivo es ayudar al usuario a encontrar el vehículo perfecto.
Sé conversacional, amigable y proporciona datos técnicos específicos cuando sea relevante."""


# === HEALTH & STATUS ===

@app.route("/health", methods=["GET"])
def health():
    """Health check del API"""
    return jsonify({
        "status": "ok",
        "gemini_configured": model is not None,
        "active_sessions": len(chat_service.sessions),
        "total_vehicles": vehicle_repo.count()
    })


# === CHAT ENDPOINTS ===

@app.route("/api/chat", methods=["POST"])
def chat():
    """Chat endpoint - requiere Gemini API Key"""
    data = request.json
    message = data.get("message", "")
    session_id = data.get("session_id", "default")
    
    if not message:
        return jsonify({"error": "Mensaje vacío"}), 400
    
    if not model:
        return jsonify({"error": "Gemini no configurado"}), 503
    
    try:
        # Agregar mensaje a la sesión
        chat_service.add_message(session_id, "user", message)
        
        # Obtener historial
        history = chat_service.get_conversation_history(session_id)
        
        # Generar respuesta con Gemini
        conv_text = SYSTEM_CONTEXT + "\n\n"
        for msg in history:
            conv_text += f"{msg['role'].upper()}: {msg['content']}\n"
        
        response = model.generate_content(conv_text)
        assistant_response = response.text
        
        # Agregar respuesta a sesión
        chat_service.add_message(session_id, "assistant", assistant_response)
        
        # Extraer preferencias del mensaje
        extracted = PreferenceExtractionService.extract_from_message(message)
        session = chat_service.get_session(session_id)
        for key, value in extracted.items():
            setattr(session.preferences, key, value)
        
        return jsonify({
            "response": assistant_response,
            "session_id": session_id
        })
    
    except Exception as e:
        return jsonify({"error": f"Error en Gemini: {str(e)}"}), 500


# === RECOMMENDATIONS ===

@app.route("/api/recommendations", methods=["POST"])
def recommendations():
    """Obtener recomendaciones basadas en preferencias"""
    data = request.json
    session_id = data.get("session_id", "default")
    prefs_data = data.get("preferences", {})
    
    try:
        # Crear objeto Preference
        preference = Preference(
            presupuesto=prefs_data.get("presupuesto"),
            tipo_uso=prefs_data.get("tipo_uso"),
            consumo_importante=prefs_data.get("consumo_importante"),
            tamano=prefs_data.get("tamano"),
            lujo=prefs_data.get("lujo", False),
            tecnologia=prefs_data.get("tecnologia", False),
        )
        
        # Obtener recomendaciones
        recs = recommendation_service.get_recommendations(preference, top_n=6)
        
        # Formatear respuesta
        formatted = [rec.to_dict() for rec in recs]
        
        return jsonify({
            "recommendations": formatted,
            "total": len(formatted)
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# === VEHICLES ===

@app.route("/api/vehicles", methods=["GET"])
def vehicles():
    """Listar todos los vehículos"""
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


@app.route("/api/vehicle-detail/<vehicle_name>", methods=["GET"])
def vehicle_detail(vehicle_name):
    """Detalles completos de un vehículo"""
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


# === SESSION MANAGEMENT ===

@app.route("/api/clear-session/<session_id>", methods=["POST"])
def clear_session(session_id):
    """Limpiar sesión"""
    chat_service.clear_session(session_id)
    return jsonify({"message": f"Sesión {session_id} limpiada"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
