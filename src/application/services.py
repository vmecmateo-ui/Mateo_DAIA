"""
Application Layer - Servicios y Casos de Uso
Implementa la lógica de negocio
"""

from typing import List
from src.domain.models import Vehicle, Preference, Recommendation, ChatSession, ChatMessage
from src.infrastructure.repositories import VehicleRepository, ConfigRepository


class RecommendationService:
    """Servicio de recomendaciones"""
    
    def __init__(self, vehicle_repository: VehicleRepository):
        self.repo = vehicle_repository
    
    def calculate_score(self, vehicle: Vehicle, preference: Preference) -> float:
        """Calcula score de compatibilidad entre 0-100"""
        score = 0
        max_score = 0
        
        # Presupuesto (30%)
        if preference.presupuesto:
            max_score += 30
            precio_min, precio_max = ConfigRepository.get_budget_range(preference.presupuesto)
            try:
                precio_vehicle = int(vehicle.precio.split("-")[0].replace("k", "").strip())
                if precio_min <= precio_vehicle <= precio_max:
                    score += 30
                else:
                    if precio_vehicle > precio_max:
                        score += max(0, 30 - ((precio_vehicle - precio_max) / 1000))
                    else:
                        score += max(0, 30 - ((precio_min - precio_vehicle) / 1000))
            except:
                pass
        
        # Tipo de uso (25%)
        if preference.tipo_uso:
            max_score += 25
            use_attr = preference.tipo_uso
            if hasattr(vehicle, use_attr) and getattr(vehicle, use_attr):
                score += 25
            else:
                score += 15
        
        # Consumo (15%)
        if preference.consumo_importante:
            max_score += 15
            consumo_prefijo = ConfigRepository.get_consumo_priority(vehicle.consumo)
            consumo_pref = ConfigRepository.get_consumo_priority(preference.consumo_importante)
            if consumo_prefijo >= consumo_pref:
                score += 15
            else:
                score += max(0, 15 * (consumo_prefijo / consumo_pref)) if consumo_pref > 0 else 0
        
        # Tracción (10%)
        if preference.traccion:
            max_score += 10
            if vehicle.traccion and preference.traccion in vehicle.traccion:
                score += 10
        
        # Pasajeros (5%)
        if preference.pasajeros:
            max_score += 5
            if vehicle.pasajeros >= preference.pasajeros:
                score += 5
        
        # Combustible (5%)
        if preference.combustible:
            max_score += 5
            if preference.combustible in vehicle.tipo_combustible.lower():
                score += 5
        
        # Lujo (5%)
        if preference.lujo:
            max_score += 5
            if vehicle.lujo:
                score += 5
        
        # Tecnología (5%)
        if preference.tecnologia:
            max_score += 5
            if vehicle.tecnologia:
                score += 5
        
        if max_score > 0:
            return (score / max_score) * 100
        return 0
    
    def get_recommendations(self, preferences: Preference, top_n: int = 6) -> List[Recommendation]:
        """Obtiene recomendaciones ordenadas por score"""
        vehicles = self.repo.get_all_vehicles()
        recommendations = []
        
        for vehicle in vehicles:
            score = self.calculate_score(vehicle, preferences)
            if score > 0:
                recommendations.append(
                    Recommendation(
                        nombre=vehicle.nombre,
                        categoria=vehicle.categoria,
                        score=score,
                        vehicle=vehicle
                    )
                )
        
        recommendations.sort(key=lambda x: x.score, reverse=True)
        return recommendations[:top_n]


class ChatService:
    """Servicio de chat"""
    
    def __init__(self):
        self.sessions = {}
    
    def create_session(self, session_id: str) -> ChatSession:
        """Crea una nueva sesión de chat"""
        session = ChatSession(
            session_id=session_id,
            messages=[],
            preferences=Preference()
        )
        self.sessions[session_id] = session
        return session
    
    def get_session(self, session_id: str) -> ChatSession:
        """Obtiene una sesión existente o crea una nueva"""
        if session_id not in self.sessions:
            return self.create_session(session_id)
        return self.sessions[session_id]
    
    def add_message(self, session_id: str, role: str, content: str) -> None:
        """Agrega un mensaje a la sesión"""
        session = self.get_session(session_id)
        session.add_message(role, content)
    
    def clear_session(self, session_id: str) -> None:
        """Limpia una sesión"""
        if session_id in self.sessions:
            del self.sessions[session_id]
    
    def get_conversation_history(self, session_id: str, limit: int = 20) -> List[dict]:
        """Obtiene el historial de conversación"""
        session = self.get_session(session_id)
        messages = session.messages[-limit:]
        return [{
            "role": msg.role,
            "content": msg.content
        } for msg in messages]


class PreferenceExtractionService:
    """Servicio para extraer preferencias del chat"""
    
    @staticmethod
    def extract_from_message(message: str) -> dict:
        """Extrae preferencias de un mensaje natural"""
        lower_msg = message.lower()
        preferences = {}
        
        # Detectar presupuesto
        if "$" in message:
            import re
            match = re.search(r'\$\s*(\d+)', message)
            if match:
                amount = int(match.group(1)) * 1000
                if amount < 25000:
                    preferences["presupuesto"] = "bajo"
                elif amount < 50000:
                    preferences["presupuesto"] = "medio"
                elif amount < 100000:
                    preferences["presupuesto"] = "alto"
                else:
                    preferences["presupuesto"] = "muy_alto"
        
        # Detectar tipo de uso
        if "familia" in lower_msg:
            preferences["tipo_uso"] = "familia"
        elif "ciudad" in lower_msg:
            preferences["tipo_uso"] = "ciudad"
        elif "aventura" in lower_msg or "viaje" in lower_msg:
            preferences["tipo_uso"] = "aventura"
        elif "trabajo" in lower_msg or "carga" in lower_msg:
            preferences["tipo_uso"] = "trabajo"
        elif "deportivo" in lower_msg:
            preferences["tipo_uso"] = "deportivo"
        elif "ecologico" in lower_msg or "electrico" in lower_msg:
            preferences["tipo_uso"] = "ecologico"
        
        # Detectar características
        if "lujo" in lower_msg or "premium" in lower_msg:
            preferences["lujo"] = True
        if "tecnologia" in lower_msg:
            preferences["tecnologia"] = True
        
        return preferences
