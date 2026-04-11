"""
Domain Layer - Entidades y Modelos
Define las estructuras de datos del dominio
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Vehicle:
    """Modelo de vehículo"""
    nombre: str
    categoria: str
    precio: str
    potencia: str
    consumo: str
    tipo_combustible: str
    pasajeros: int
    caracteristicas: List[str]
    tamaño: str
    maletero: str
    traccion: str
    marcas: str
    transmision: str
    
    # Flags de compatibilidad
    ciudad: bool = False
    familia: bool = False
    aventura: bool = False
    trabajo: bool = False
    deportivo: bool = False
    ecologico: bool = False
    lujo: bool = False
    tecnologia: bool = False


@dataclass
class Preference:
    """Preferencias del usuario"""
    presupuesto: Optional[str] = None
    tipo_uso: Optional[str] = None
    consumo_importante: Optional[str] = None
    tamano: Optional[str] = None
    lujo: bool = False
    tecnologia: bool = False
    traccion: Optional[str] = None
    pasajeros: Optional[int] = None
    combustible: Optional[str] = None


@dataclass
class Recommendation:
    """Recomendación de vehículo"""
    nombre: str
    categoria: str
    score: float
    vehicle: Vehicle
    
    def to_dict(self):
        """Convierte a diccionario para serialización"""
        return {
            "nombre": self.nombre,
            "categoria": self.categoria,
            "score": round(self.score, 1),
            "precio": self.vehicle.precio,
            "potencia": self.vehicle.potencia,
            "consumo": self.vehicle.consumo,
            "pasajeros": self.vehicle.pasajeros,
            "caracteristicas": self.vehicle.caracteristicas
        }


@dataclass
class ChatMessage:
    """Mensaje de chat"""
    role: str  # "user" o "assistant"
    content: str


@dataclass
class ChatSession:
    """Sesión de chat"""
    session_id: str
    messages: List[ChatMessage]
    preferences: Preference
    
    def add_message(self, role: str, content: str):
        """Agrega un mensaje a la sesión"""
        self.messages.append(ChatMessage(role=role, content=content))
