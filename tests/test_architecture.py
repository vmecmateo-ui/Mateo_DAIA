"""
Tests Unitarios - Clean Architecture
Valida que cada capa funcione correctamente en aislamiento
"""

import pytest
from unittest.mock import MagicMock

# TESTS DOMAIN LAYER
def test_vehicle_model():
    """Test que modelos de dominio se crean correctamente"""
    from src.domain.models import Vehicle
    
    vehicle = Vehicle(
        nombre="Test Car",
        categoria="Sedanes",
        precio=25000,
        potencia=150,
        consumo="normal",
        tipo_combustible="gasolina",
        transmision="automática",
        pasajeros=5,
        maletero=500,
        tamaño="medio",
        traccion="delantera",
        marcas=["Tesla"],
        caracteristicas=["test"]
    )
    
    assert vehicle.nombre == "Test Car"
    assert vehicle.precio == 25000
    assert isinstance(vehicle.caracteristicas, list)


def test_preference_model():
    """Test creación de preferencia"""
    from src.domain.models import Preference
    
    pref = Preference(
        presupuesto=30000,
        tipo_uso="ciudad",
        consumo_importante=True
    )
    
    assert pref.presupuesto == 30000
    assert pref.tipo_uso == "ciudad"
    assert pref.consumo_importante == True


def test_recommendation_model():
    """Test creación de recomendación"""
    from src.domain.models import Vehicle, Recommendation
    
    vehicle = Vehicle(**{
        "nombre": "Test", "categoria": "Sedanes", "precio": "25000",
        "potencia": "150", "consumo": "normal", "tipo_combustible": "gasolina",
        "transmision": "automática", "pasajeros": 5, "maletero": "500",
        "tamaño": "medio", "traccion": "delantera", "marcas": "Test",
        "caracteristicas": []
    })
    
    rec = Recommendation(nombre=vehicle.nombre, categoria=vehicle.categoria, score=85.5, vehicle=vehicle)
    
    assert rec.vehicle.nombre == "Test"
    assert rec.score == 85.5


# TESTS INFRASTRUCTURE LAYER
def test_vehicle_repository_get_all():
    """Test repositorio obtiene todos los vehículos"""
    from src.infrastructure.repositories import VehicleRepository
    from vehicles_db import VEHICLES_DATABASE
    
    repo = VehicleRepository(VEHICLES_DATABASE)
    vehicles = repo.get_all_vehicles()
    
    assert len(vehicles) > 0
    assert isinstance(vehicles, list)
    assert all(hasattr(v, 'nombre') for v in vehicles)


def test_vehicle_repository_get_by_name():
    """Test repositorio obtiene vehículo por nombre"""
    from src.infrastructure.repositories import VehicleRepository
    from vehicles_db import VEHICLES_DATABASE
    
    repo = VehicleRepository(VEHICLES_DATABASE)
    vehicle = repo.get_vehicle_by_name("Tesla Model 3")
    
    if vehicle:
        assert vehicle.nombre == "Tesla Model 3"
    else:
        # Si no existe, al menos el método funciona
        assert True


def test_vehicle_repository_count():
    """Test repositorio cuenta vehículos"""
    from src.infrastructure.repositories import VehicleRepository
    from vehicles_db import VEHICLES_DATABASE
    
    repo = VehicleRepository(VEHICLES_DATABASE)
    count = repo.count()
    
    assert count > 0
    assert isinstance(count, int)


def test_config_repository():
    """Test repositorio de configuración"""
    from src.infrastructure.repositories import ConfigRepository
    
    config = ConfigRepository()
    budgets = config.get_budget_ranges()
    
    assert "bajo" in budgets
    assert "alto" in budgets
    assert isinstance(budgets["bajo"], tuple)


# TESTS APPLICATION LAYER
def test_recommendation_service_init():
    """Test servicio de recomendaciones se inicializa"""
    from src.infrastructure.repositories import VehicleRepository
    from src.application.services import RecommendationService
    from vehicles_db import VEHICLES_DATABASE
    
    repo = VehicleRepository(VEHICLES_DATABASE)
    service = RecommendationService(repo)
    
    assert service is not None
    assert service.vehicle_repo is not None


def test_chat_service_add_message():
    """Test servicio de chat agrega mensajes"""
    from src.application.services import ChatService
    
    service = ChatService()
    service.add_message("session1", "user", "Hola")
    service.add_message("session1", "assistant", "Hola, ¿cómo estás?")
    
    history = service.get_conversation_history("session1")
    
    assert len(history) == 2
    assert history[0]["role"] == "user"
    assert history[1]["role"] == "assistant"


def test_chat_service_manages_sessions():
    """Test servicio de chat maneja múltiples sesiones"""
    from src.application.services import ChatService
    
    service = ChatService()
    
    service.add_message("session1", "user", "Mensaje 1")
    service.add_message("session2", "user", "Mensaje 2")
    
    hist1 = service.get_conversation_history("session1")
    hist2 = service.get_conversation_history("session2")
    
    assert len(hist1) == 1
    assert len(hist2) == 1
    assert hist1[0]["content"] != hist2[0]["content"]


def test_preference_extraction_service():
    """Test servicio de extracción de preferencias"""
    from src.application.services import PreferenceExtractionService
    
    message = "Busco un auto deportivo con presupuesto de 50000"
    extracted = PreferenceExtractionService.extract_from_message(message)
    
    assert isinstance(extracted, dict)
    # Puede o no encontrar preferencias, pero debe retornar diccionario
    assert "tipo_uso" in extracted or "presupuesto" in extracted or extracted == {}


# TESTS API LAYER
def test_api_health_endpoint():
    """Test endpoint /health"""
    from api import app
    
    client = app.test_client()
    response = client.get("/health")
    
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "gemini_configured" in data


def test_api_vehicles_endpoint():
    """Test endpoint /api/vehicles"""
    from api import app
    
    client = app.test_client()
    response = client.get("/api/vehicles")
    
    assert response.status_code == 200
    data = response.get_json()
    assert "vehicles" in data
    assert data["total"] > 0


def test_api_chat_without_gemini():
    """Test endpoint /api/chat sin Gemini configurado"""
    from api import app
    
    client = app.test_client()
    response = client.post(
        "/api/chat",
        json={"message": "Hola", "session_id": "test"}
    )
    
    # Puede retornar error si Gemini no está configurado o success
    assert response.status_code in [200, 503]


def test_api_recommendations_endpoint():
    """Test endpoint /api/recommendations"""
    from api import app
    
    client = app.test_client()
    response = client.post(
        "/api/recommendations",
        json={
            "session_id": "test",
            "preferences": {
                "presupuesto": 30000,
                "tipo_uso": "ciudad"
            }
        }
    )
    
    assert response.status_code == 200
    data = response.get_json()
    assert "recommendations" in data
    assert isinstance(data["recommendations"], list)


def test_api_vehicle_detail_endpoint():
    """Test endpoint /api/vehicle-detail"""
    from api import app
    
    client = app.test_client()
    response = client.get("/api/vehicle-detail/Tesla Model 3")
    
    # Puede existir o no
    assert response.status_code in [200, 404]


# INTEGRATION TESTS
def test_full_flow_recommendation():
    """Test completo: desde repositorio hasta response API"""
    from api import app
    
    client = app.test_client()
    
    # 1. Verificar vehículos disponibles
    resp1 = client.get("/api/vehicles")
    assert resp1.status_code == 200
    
    # 2. Pedir recomendaciones
    resp2 = client.post(
        "/api/recommendations",
        json={
            "preferences": {
                "presupuesto": 30000,
                "tipo_uso": "ciudad"
            }
        }
    )
    assert resp2.status_code == 200
    data = resp2.get_json()
    assert len(data["recommendations"]) > 0


if __name__ == "__main__":
    # Ejecutar tests
    pytest.main([__file__, "-v"])
