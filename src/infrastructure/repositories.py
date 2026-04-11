"""
Infrastructure Layer - Acceso a Datos
Implementa el repositorio de vehículos
"""

from typing import List, Dict, Optional
from src.domain.models import Vehicle


class VehicleRepository:
    """Repositorio que accede a la base de datos de vehículos"""
    
    def __init__(self, data: Dict):
        """Inicializa el repositorio con datos"""
        self.data = data
    
    def get_all_vehicles(self) -> List[Vehicle]:
        """Obtiene todos los vehículos como objetos Vehicle"""
        vehicles = []
        
        for categoria, vehiculos in self.data.items():
            for nombre, datos in vehiculos.items():
                vehicle = Vehicle(
                    nombre=nombre,
                    categoria=categoria,
                    precio=datos["precio"],
                    potencia=datos["potencia"],
                    consumo=datos["consumo"],
                    tipo_combustible=datos["tipo_combustible"],
                    pasajeros=datos["pasajeros"],
                    caracteristicas=datos["caracteristicas"],
                    tamaño=datos.get("tamaño", "desconocido"),
                    maletero=datos.get("maletero", "desconocido"),
                    traccion=datos.get("traccion", "delantera"),
                    marcas=datos.get("marcas", ""),
                    transmision=datos.get("transmision", "automatica"),
                    ciudad=datos.get("ciudad", False),
                    familia=datos.get("familia", False),
                    aventura=datos.get("aventura", False),
                    trabajo=datos.get("trabajo", False),
                    deportivo=datos.get("deportivo", False),
                    ecologico=datos.get("ecologico", False),
                    lujo=datos.get("lujo", False),
                    tecnologia=datos.get("tecnologia", False),
                )
                vehicles.append(vehicle)
        
        return vehicles
    
    def get_vehicle_by_name(self, name: str) -> Optional[Vehicle]:
        """Busca un vehículo por nombre"""
        for categoria, vehiculos in self.data.items():
            if name in vehiculos:
                datos = vehiculos[name]
                return Vehicle(
                    nombre=name,
                    categoria=categoria,
                    precio=datos["precio"],
                    potencia=datos["potencia"],
                    consumo=datos["consumo"],
                    tipo_combustible=datos["tipo_combustible"],
                    pasajeros=datos["pasajeros"],
                    caracteristicas=datos["caracteristicas"],
                    tamaño=datos.get("tamaño", "desconocido"),
                    maletero=datos.get("maletero", "desconocido"),
                    traccion=datos.get("traccion", "delantera"),
                    marcas=datos.get("marcas", ""),
                    transmision=datos.get("transmision", "automatica"),
                    ciudad=datos.get("ciudad", False),
                    familia=datos.get("familia", False),
                    aventura=datos.get("aventura", False),
                    trabajo=datos.get("trabajo", False),
                    deportivo=datos.get("deportivo", False),
                    ecologico=datos.get("ecologico", False),
                    lujo=datos.get("lujo", False),
                    tecnologia=datos.get("tecnologia", False),
                )
        return None
    
    def get_vehicles_by_category(self, category: str) -> List[Vehicle]:
        """Obtiene vehículos por categoría"""
        vehicles = []
        
        if category not in self.data:
            return vehicles
        
        for nombre, datos in self.data[category].items():
            vehicle = Vehicle(
                nombre=nombre,
                categoria=category,
                precio=datos["precio"],
                potencia=datos["potencia"],
                consumo=datos["consumo"],
                tipo_combustible=datos["tipo_combustible"],
                pasajeros=datos["pasajeros"],
                caracteristicas=datos["caracteristicas"],
                tamaño=datos.get("tamaño", "desconocido"),
                maletero=datos.get("maletero", "desconocido"),
                traccion=datos.get("traccion", "delantera"),
                marcas=datos.get("marcas", ""),
                transmision=datos.get("transmision", "automatica"),
                ciudad=datos.get("ciudad", False),
                familia=datos.get("familia", False),
                aventura=datos.get("aventura", False),
                trabajo=datos.get("trabajo", False),
                deportivo=datos.get("deportivo", False),
                ecologico=datos.get("ecologico", False),
                lujo=datos.get("lujo", False),
                tecnologia=datos.get("tecnologia", False),
            )
            vehicles.append(vehicle)
        
        return vehicles
    
    def count(self) -> int:
        """Cuenta el total de vehículos"""
        total = 0
        for categoria, vehiculos in self.data.items():
            total += len(vehiculos)
        return total


class ConfigRepository:
    """Repositorio de configuración"""
    
    BUDGET_RANGES = {
        "bajo": (0, 25000),
        "medio": (25000, 50000),
        "alto": (50000, 100000),
        "muy_alto": (100000, float('inf'))
    }
    
    CONSUMO_PRIORIDAD = {
        "muy_bajo": 5,
        "bajo": 4,
        "medio": 3,
        "medio-alto": 2,
        "alto": 1
    }
    
    @classmethod
    def get_budget_range(cls, budget: str) -> tuple:
        """Obtiene el rango de presupuesto"""
        return cls.BUDGET_RANGES.get(budget, (0, 0))
    
    @classmethod
    def get_consumo_priority(cls, consumo: str) -> int:
        """Obtiene la prioridad de consumo"""
        return cls.CONSUMO_PRIORIDAD.get(consumo, 0)
